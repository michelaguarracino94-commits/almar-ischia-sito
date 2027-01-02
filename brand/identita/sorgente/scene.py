"""Rendering degli oggetti. Uso: python3 scene.py <scena> <cartella grafiche> <uscita.png> [campioni] [scala %]"""
import bpy,sys,os,math,random,json
from mathutils import Vector,Euler,noise
SC,TX,OUT=sys.argv[1:4]; SAM=int(sys.argv[4]) if len(sys.argv)>4 else 40; PCT=int(sys.argv[5]) if len(sys.argv)>5 else 50
Q=os.path.dirname(os.path.abspath(__file__)); FM=Q+'/../font/Marcellus-400.ttf'
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; D=bpy.data
def lin(h): 
    c=[int(h[i:i+2],16)/255 for i in (1,3,5)]; return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]+[1]
def mat(n,col='#ffffff',rough=.6,metal=0,tex=None,bump=None,coat=0,sheen=0,mix=None):
    m=D.materials.new(n); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=next(x for x in N if x.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=lin(col); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.06; b.inputs['Sheen Weight'].default_value=sheen
    if tex:
        t=N.new('ShaderNodeTexImage'); t.image=D.images.load(f'{TX}/{tex}.png',check_existing=True); t.interpolation='Cubic'; L.new(t.outputs['Color'],b.inputs['Base Color'])
    if bump:   # (scala, forza, tipo)
        co=N.new('ShaderNodeTexCoord'); s,f,k=bump
        if k=='tela':
            a=N.new('ShaderNodeTexWave'); a.inputs['Scale'].default_value=s; a.bands_direction='X'; c=N.new('ShaderNodeTexWave'); c.inputs['Scale'].default_value=s; c.bands_direction='Y'
            L.new(co.outputs['UV'],a.inputs['Vector']); L.new(co.outputs['UV'],c.inputs['Vector']); q=N.new('ShaderNodeMath'); q.operation='ADD'; L.new(a.outputs['Fac'],q.inputs[0]); L.new(c.outputs['Fac'],q.inputs[1]); h=q.outputs[0]
        else:
            a=N.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=s; a.inputs['Detail'].default_value=8; a.inputs['Roughness'].default_value=.62; L.new(co.outputs['Object'],a.inputs['Vector']); h=a.outputs[0]
        u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=f; u.inputs['Distance'].default_value=.004 if k!='muro' else .02; L.new(h,u.inputs['Height']); L.new(u.outputs[0],b.inputs['Normal'])
    return m
def mesh(n,V,Fc,uv=None,ms=(),idx=None,sm=False):
    me=D.meshes.new(n); me.from_pydata(V,[],Fc); 
    if uv:
        l=me.uv_layers.new(name='UVMap').data
        for p in me.polygons:
            for k,li in enumerate(p.loop_indices): l[li].uv=uv[p.index][k]
    for m in ms: me.materials.append(m)
    for p in me.polygons:
        p.use_smooth=sm
        if idx: p.material_index=idx[p.index]
    o=D.objects.new(n,me); sc.collection.objects.link(o); return o
def put(o,loc=(0,0,0),rot=(0,0,0)): o.location=loc; o.rotation_euler=Euler([math.radians(a) for a in rot]); return o
def foglio(n,w,h,t,top,side=None,bot=None,bend=0,seg=24):
    """cartoncino w×h con grafica sopra; bend = quanto si alzano gli angoli"""
    side=side or mat(n+'s','#f3f2ee',.8); V=[];F=[];uv=[];ix=[]
    for lay,z0 in ((0,t),(1,0)):
        for j in range(seg+1):
            for i in range(seg+1):
                x,y=i/seg-.5,j/seg-.5; z=z0+bend*((abs(x)*2)**3*(.6+.4*y*2)+ (max(0,y)*2)**3*.5); V.append((x*w,y*h,z))
    k=seg+1; B=k*k
    for j in range(seg):
        for i in range(seg):
            a=j*k+i; F.append((a,a+1,a+k+1,a+k)); uv.append([(i/seg,j/seg),((i+1)/seg,j/seg),((i+1)/seg,(j+1)/seg),(i/seg,(j+1)/seg)]); ix.append(0)
            F.append((B+a,B+a+k,B+a+k+1,B+a+1)); uv.append([(0,0)]*4); ix.append(1)
    for i in range(seg):
        for a,b in ((i,i+1),((i+1)*k-0-1+k*0,0),):
            pass
    edge=[i for i in range(k)]+[j*k+seg for j in range(1,k)]+[seg*k+i for i in range(seg-1,-1,-1)]+[j*k for j in range(seg-1,0,-1)]
    for q in range(len(edge)):
        a,b=edge[q],edge[(q+1)%len(edge)]; F.append((a,B+a,B+b,b)); uv.append([(0,0)]*4); ix.append(1)
    return mesh(n,V,F,uv,[top,side],ix)
def disco(n,r,t,top,side,seg=128,bev=.0):
    V=[];F=[];uv=[];ix=[]; c=lambda a,R,z:(R*math.cos(a),R*math.sin(a),z); A=[2*math.pi*i/seg for i in range(seg)]
    V=[c(a,r-bev,t) for a in A]+[c(a,r,t-bev) for a in A]+[c(a,r,0) for a in A]
    F.append(tuple(range(seg))); uv.append([(.5+.5*math.cos(a),.5+.5*math.sin(a)) for a in A]); ix.append(0)
    for l in range(2):
        for i in range(seg): j=(i+1)%seg; F.append((l*seg+i,(l+1)*seg+i,(l+1)*seg+j,l*seg+j)); uv.append([(0,0)]*4); ix.append(1)
    F.append(tuple(range(3*seg-1,2*seg-1,-1))); uv.append([(0,0)]*seg); ix.append(1)
    return mesh(n,V,F,uv,[top,side],ix)
def tornio(n,prof,m,seg=160,uvr=None):
    """solido di rotazione: prof=[(r,z)...]; uv dall'alto se uvr (raggio grafica), altrimenti cilindrico"""
    V=[(r*math.cos(2*math.pi*i/seg),r*math.sin(2*math.pi*i/seg),z) for r,z in prof for i in range(seg)]; F=[];uv=[]
    Z=[z for _,z in prof]; z0,z1=min(Z),max(Z)
    for l in range(len(prof)-1):
        for i in range(seg):
            j=(i+1)%seg; q=(l*seg+i,l*seg+j,(l+1)*seg+j,(l+1)*seg+i); F.append(q)
            uv.append([(.5+V[a][0]/uvr/2,.5+V[a][1]/uvr/2) for a in q] if uvr else [(u/seg,(z-z0)/((z1-z0) or 1)) for u,z in ((i,prof[l][1]),(i+1,prof[l][1]),(i+1,prof[l+1][1]),(i,prof[l+1][1]))])
    return mesh(n,V,F,uv,[m],None,True)
def scatola(n,sx,sy,sz,m,bev=.004):
    v=[(x*sx/2,y*sy/2,z*sz) for z in (0,1) for x,y in ((-1,-1),(1,-1),(1,1),(-1,1))]
    f=[(4,5,6,7),(3,2,1,0),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]; U=[(0,0),(1,0),(1,1),(0,1)]
    ms=m if isinstance(m,list) else [m]; o=mesh(n,v,f,[U]*6,ms,[0]+[len(ms)-1]*5)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=4
    return o
def tubo(n,pts,r,m,flat=None,cyc=False):
    c=D.curves.new(n,'CURVE'); c.dimensions='3D'; s=c.splines.new('NURBS' if not cyc else 'NURBS'); s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1)
    s.use_endpoint_u=not cyc; s.use_cyclic_u=cyc; s.order_u=4; c.resolution_u=12
    if flat: c.extrude=flat; c.bevel_depth=r
    else: c.bevel_depth=r; c.bevel_resolution=8
    o=D.objects.new(n,c); sc.collection.objects.link(o); c.materials.append(m); return o
def scritta(t,size,ext,m,space=1.5,font=FM):
    c=D.curves.new(t,'FONT'); c.body=t; c.font=D.fonts.load(font,check_existing=True); c.size=size; c.extrude=ext; c.bevel_depth=size*.006; c.bevel_resolution=3; c.space_character=space; c.align_x='CENTER'; c.materials.append(m)
    o=D.objects.new(t,c); sc.collection.objects.link(o); return o
def segno3d(n,dim,ext,m,meta=False):
    """un disegno di Almar come pezzo di metallo"""
    import re
    s=json.load(open(Q+'/segni.json'))['segni'][n]; k=dim/max(s['w'],s['h']); c=D.curves.new(n,'CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=ext; c.bevel_depth=dim*.0016
    for sub in s['d'].split('Z'):
        v=[float(x) for x in re.findall(r'-?\d+\.?\d*',sub)]
        if len(v)<12: continue
        P=[(v[0],v[1])]+[(v[i+2],v[i+3]) for i in range(2,len(v)-3,4)]
        sp=c.splines.new('POLY'); sp.points.add(len(P)-2); sp.use_cyclic_u=True
        for p,(x,y) in zip(sp.points,P[:-1]): p.co=((x-s['w']/2)*k,-(y-s['h']/2)*k,0,1)
    c.materials.append(m); o=D.objects.new(n,c); sc.collection.objects.link(o); return o
def sole(rot,forza=4,ang=.6,col='#fff4e2'):
    l=D.lights.new('sole','SUN'); l.energy=forza; l.angle=math.radians(ang); l.color=lin(col)[:3]; return put(link(l),(0,0,5),rot)  # il primo oggetto 'o' e' il sole
def link(d): o=D.objects.new('o',d); sc.collection.objects.link(o); return o
def area(loc,to,size,e,col='#ffffff'):
    l=D.lights.new('a','AREA'); l.size=size; l.energy=e; l.color=lin(col)[:3]; o=link(l); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def cielo(c,f): 
    w=D.worlds.new('w'); w.use_nodes=True; b=w.node_tree.nodes['Background'] if 'Background' in w.node_tree.nodes else w.node_tree.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=lin(c); b.inputs[1].default_value=f; sc.world=w
def cam(loc,to,lens,W=1920,H=1080,f=None,fd=None):
    c=D.cameras.new('c'); c.lens=lens; o=link(c); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.camera=o
    if f: c.dof.use_dof=True; c.dof.aperture_fstop=f; c.dof.focus_distance=fd or (Vector(to)-Vector(loc)).length
    sc.render.resolution_x=W; sc.render.resolution_y=H
RN=random.Random(4)
def palma(loc,rot,s=1,n=21):
    """foglia di palma fuori campo: serve solo per l'ombra"""
    m=mat('pal','#223322'); V=[];F=[]
    for i in range(n):
        t=i/(n-1); x=t*2.2*s; z=-.35*t*t*s
        for sg in (1,-1):
            l=(.25+.75*math.sin(math.pi*min(1,t*.9+.12)))*.95*s*RN.uniform(.82,1.08); a=math.radians(62-34*t+RN.uniform(-5,5)); w=.02*s*RN.uniform(.8,1.2); ca,sa=math.cos(a),math.sin(a)
            b=len(V); P=[(0,0),(.4,w),(.75,w*.8),(1,0),(.75,-w*.8),(.4,-w)]
            V+=[(x+q*l*ca-k*sa,sg*(q*l*sa+k*ca),z-.25*l*q*q) for q,k in P]; F.append(tuple(b+k for k in range(6)))
    o=mesh('palma',V,F,None,[m]); o.visible_camera=False; return put(o,loc,rot)
def ombra(sun,A,B,t,s):
    """ombra di palma: parte da A e va verso B, sulla superficie illuminata da sun"""
    from mathutils import Matrix
    bpy.context.view_layer.update(); d=(sun.matrix_world.to_3x3()@Vector((0,0,-1))).normalized(); A=Vector(A);B=Vector(B)
    x=(B-A); x=(x-d*x.dot(d)).normalized(); z=-d; y=z.cross(x); o=palma((0,0,0),(0,0,0),s); o.matrix_world=Matrix.Translation(A-d*t)@Matrix((x,y,z)).transposed().to_4x4()
def piano(m,s=6): return mesh('piano',[(-s,-s,0),(s,-s,0),(s,s,0),(-s,s,0)],[(0,1,2,3)],[[(0,0),(1,0),(1,1),(0,1)]],[m])
OT=lambda r=.28: mat('ottone','#B08A4E',r,1)

if SC=='insegna':
    muro=piano(mat('muro','#F1F0EC',.95,bump=(4,.28,'muro')),8); put(muro,(0,0,0),(90,0,0))
    nero=mat('ferro','#1c2530',.45,.6); br=OT()
    d=put(disco('ins',.36,.022,mat('i',tex='insegna',rough=.28,coat=.6),br,bev=.004),(0,-.62,0),(90,0,-58)); 
    d2=put(disco('ret',.36,.022,mat('i',tex='insegna',rough=.28,coat=.6),br,bev=.004),(0,-.62,0),(90,0,122))
    a=math.radians(-58); u=Vector((math.cos(a),math.sin(a),0))
    # braccio perpendicolare al muro: l'insegna e' appesa al braccio
    for o in (d,d2): o.rotation_euler[2]=math.radians(-90 if o is d else 90)
    tubo('b',[(0,.02,.5),(0,-.3,.5),(0,-.7,.5),(0,-1.06,.5)],.011,nero); tubo('b2',[(0,0,.2),(0,-.16,.3),(0,-.34,.5),(0,-.36,.5)],.007,nero)
    for y in (-.5,-.74): tubo('g',[(0,y,.5),(0,y,.44),(0,y,.38),(0,y,.33)],.005,br)
    put(scatola('pi',.06,.14,.02,nero,.004),(0,-.01,.5),(90,0,0)).scale=(1,2.6,1)
    sole((52,-8,-62),5.2,.5); cielo('#a9c4de',.55); area((-3,-3.2,1.2),(0,-.6,0),3,90)
    ombra(next(o for o in sc.objects if o.type=='LIGHT' and o.data.type=='SUN'),(-1.15,0,.85),(-.2,0,-.5),1.6,.62)
    cam((-2.35,-2.55,.05),(.02,-.34,.13),57)
if SC=='poppa':
    m=mat('mog','#5b2412',.22,coat=1); N=m.node_tree.nodes; L=m.node_tree.links; b=next(x for x in N if x.type=='BSDF_PRINCIPLED'); co=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.9,16,16); L.new(co.outputs['Object'],mp.inputs[0])
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=3.2; n.inputs['Detail'].default_value=9; n.inputs['Distortion'].default_value=.7; L.new(mp.outputs[0],n.inputs['Vector']); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[0].color=lin('#2e140b'); r.color_ramp.elements[1].position=.72; r.color_ramp.elements[1].color=lin('#74401f'); L.new(n.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs['Base Color'])
    def curva(x): return -.004*(x/1.6)**2
    for i in range(6):
        V=[];F=[];S_=60; z0=-.72+i*.262; z1=z0+.258
        for k in range(S_+1):
            x=-4.5+9*k/S_; y=-curva(x)
            V+=[(x,y,z0),(x,y-.006,z0+.004),(x,y-.006,z1-.004),(x,y,z1)]
        for k in range(S_):
            for q in range(3): a=k*4+q; F.append((a,a+4,a+5,a+1))
        o=mesh('asse',V,F,None,[m],None,False); o.location=(0,0,0); o.data.transform(__import__('mathutils').Matrix.Translation((i*.37,0,0))); o.location=(-i*.37,0,0)
    put(scatola('fondo',9,.05,1.6,mat('pece','#1a0d08',.5),0),(0,.06,-.75))
    bi=mat('bian','#F4F3EF',.25,coat=.8); put(scatola('fascia',9,.16,.2,bi,.03),(0,0,.86)); 
    o=put(scritta('ALMAR',.42,.012,OT(.2),1.42),(0,-.02,-.09),(90,0,0)); put(scritta('ISCHIA',.125,.008,OT(.2),1.9),(0,-.02,-.34),(90,0,0)); put(segno3d('sole',.3,.008,OT(.2)),(0,-.02,.42),(90,0,0))
    sole((50,-22,0),4.4,.8,'#ffe9cc'); cielo('#9fc0dd',.5); area((-.6,-5.5,2.2),(0,0,.1),5,250,'#fff3e2'); area((3.5,-3,.3),(0,0,0),2,90,'#dcebf7')
    cam((-1.05,-3.35,.3),(.0,0,.06),56)
if SC=='targa':
    muro=piano(mat('muro','#E9E8E3',.95,bump=(6,.7,'muro')),8); put(muro,(0,0,0),(90,0,0)); o=OT(.33)
    b=next(x for x in o.node_tree.nodes if x.type=='BSDF_PRINCIPLED')
    put(scatola('t',.62,.42,.012,o,.004),(0,-.002,0),(90,0,0)); inc=mat('inc','#13233A',.5)
    put(segno3d('sole',.115,.0008,inc),(0,-.0155,.115),(90,0,0)); put(scritta('ALMAR',.098,.0008,inc,1.42),(0,-.0155,-.005),(90,0,0))
    put(scritta('Marina di Forio',.034,.0008,inc,1.12),(0,-.0155,-.105),(90,0,0))
    for x in (-.28,.28):
        for z in (-.18,.18): put(disco('v',.009,.004,OT(.15),OT(.15),32,.001),(x,-.014,z),(90,0,0))
    sl=sole((48,-10,38),3.3,.6,'#ffffff'); cielo('#a9c4de',.5); area((-.5,-2.6,.5),(0,0,0),3.2,34,'#fff6ea'); ombra(sl,(-.75,0,.5),(-.25,0,-.5),.9,.24); cam((.38,-1.55,.02),(0,0,0),62,1200,1080)
if SC in('borse','sacchetto'):
    def borsa(n,w,h,tx,loc,rz,man,mc,lean=0,gonf=.05,seme=1):
        m=mat(n,tex=tx,rough=.92,bump=(140,.35,'tela'),sheen=.25); S_=90; V=[];F=[];uv=[]; random.seed(seme)
        for sd in (-1,1):
            for j in range(S_+1):
                for i in range(S_+1):
                    u,v=i/S_,j/S_; x=(u-.5)*w; z=v*h; e=min(1,(1-abs(2*u-1))*4)**.5
                    p=gonf*e*(.35+.65*(1-v)**.7)*min(1,(v+.02)*9)**.5
                    nz=noise.noise(Vector((x*6+seme*9,z*3.2,sd*3)))*.016+noise.noise(Vector((x*16+z*5,z*7+seme,sd)))*.006
                    pi=.012*math.sin(abs(x)/w*26+z*5)*math.exp(-((v-.97)/.16)**2)
                    V.append((x*(1-.02*math.sin(v*3.1)),sd*(p+e*(nz+pi)+.002),z+.012*math.sin(u*math.pi)*(-1 if v>.9 else 0)*(v-.9)*10))
        k=S_+1; B=k*k
        for j in range(S_):
            for i in range(S_):
                a=j*k+i; q=((i/S_,j/S_),((i+1)/S_,j/S_),((i+1)/S_,(j+1)/S_),(i/S_,(j+1)/S_))
                F.append((a,a+1,a+k+1,a+k)); uv.append(list(q)); F.append((B+a,B+a+k,B+a+k+1,B+a+1)); uv.append([q[0],q[3],q[2],q[1]])
        o=mesh(n,V,F,uv,[m],None,True); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.003
        put(o,loc,(lean,0,rz)); mm=mat(n+'m',mc,.9,bump=(60,.3,'x'))
        for sd in (-1,1):
            y=sd*.012; xx=w*.2
            if man=='su': P=[(-xx,y,h-.09),(-xx,y*1.3,h),(-xx*.97,y,h+.14),(-xx*.6,y*.4,h+.262),(0,0,h+.292),(xx*.6,y*.4,h+.262),(xx*.97,y,h+.14),(xx,y*1.3,h),(xx,y,h-.09)]
            t=tubo('m',P,.0016,mm,.0135); t.parent=o
            t.data.twist_mode='Z_UP'
            for p in t.data.splines[0].points: p.tilt=math.pi/2
        return o
    muro=piano(mat('muro','#EDEDE9',.95,bump=(5,.35,'muro')),8); put(muro,(0,0,0),(90,0,0))
    leg=mat('leg','#7A5236',.45,coat=.2)
    put(scatola('mens',2.3,.09,.02,leg,.006),(0,-.01,.655),(90,0,0))
    for x in (-.57,-.0,.57):
        p=tubo('p',[(x,-.01,.665),(x,-.06,.665),(x,-.1,.668),(x,-.13,.672)],.013,leg); put(disco('k',.02,.012,leg,leg,48,.003),(x,-.125,.672),(90,0,0))
    borsa('b1',.42,.45,'borsa1',(-.57,-.075,-.055),0,'su','#F1F0EC',0,.05,3); borsa('b2',.42,.45,'borsa2',(0,-.075,-.055),0,'su','#13233A',0,.05,8)
    # telo appeso
    V=[];F=[];uv=[];S_=70;w,h=.44,.86
    for j in range(S_+1):
        for i in range(S_+1):
            u,v=i/S_,j/S_; pinch=.12+.88*min(1,(1-v)*1.9)**.75; f=(.035*math.sin(u*21+.8*math.sin(v*4))+.016*math.sin(u*43+v*3))*(.35+.65*min(1,(1-v)*3+.3))
            V.append(((u-.5)*w*pinch*.86,-.085-f,-.235+v*h*1.045-.03*abs(u-.5)))
    for j in range(S_):
        for i in range(S_): a=j*(S_+1)+i; F.append((a,a+1,a+S_+2,a+S_+1)); uv.append([(j/S_,1-i/S_),(j/S_,1-(i+1)/S_),((j+1)/S_,1-(i+1)/S_),((j+1)/S_,1-i/S_)])
    o=mesh('telo',V,F,uv,[mat('telo',tex='telo',rough=.95,bump=(160,.4,'tela'),sheen=.5)],None,True); o.location=(.57,0,0); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.004
    sl=sole((50,-6,30),4.2,.8); cielo('#b4cbe0',.65); ombra(sl,(-.5,0,-.62),(.9,0,-.15),1.5,.36); cam((.14,-3.0,.27),(.0,0,.262),64)
if SC=='stampati':
    piano(mat('piet','#B9C4C8',.75,bump=(9,.22,'x'))); E=lambda n,t,**k: mat(n,tex=t,rough=.72,bump=(260,.05,'x'),**k)
    z=.0006
    put(foglio('benv',.148,.21,.0007,E('a','benvenuto'),bend=.0015),(-.165,.035,0),(0,0,7))
    put(foglio('tav',.11,.21,.0012,E('b','tavola')),(-.012,.045,.0004),(0,0,-4))
    bu=put(foglio('busta',.22,.11,.0012,E('c','busta'),bend=.001),(.19,.075,0),(0,0,-9))
    # lembo aperto della busta
    V=[(-.11,0,0),(.11,0,0),(.02,.072,.004),(-.02,.072,.004)]; la=mesh('lembo',V,[(0,1,2,3)],[[(0,0),(1,0),(.59,.66),(.41,.66)]],[E('d','bustaint')]); la.parent=bu; la.location=(0,.0552,.0008)
    for k in range(4): put(foglio(f'v{k}',.085,.055,.0006,E('e','bv1'),),(.15+k*.0008,-.058+k*.0006,k*.0007),(0,0,8+k*1.1))
    put(foglio('v2',.085,.055,.0006,E('f','bv2')),(.235,-.098,.0005),(0,0,-13))
    sg=mat('sug','#b58a5c',.95,bump=(300,.6,'x'))
    put(disco('s1',.0475,.0035,E('g','sb1'),sg,bev=.0006),(.045,-.118,0),(0,0,12)); put(disco('s3',.0475,.0035,E('h','sb3'),sg,bev=.0006),(-.058,-.13,0),(0,0,-8)); put(disco('s2',.0475,.0035,E('i','sb2'),sg,bev=.0006),(-.005,-.092,.0036),(1.5,0,-14))
    et=put(foglio('et',.052,.097,.0022,mat('et',tex='etichetta',rough=.5,bump=(160,.3,'x')),mat('cu','#6a4329',.7)),(-.165,-.125,0),(0,0,24))
    c=tubo('co',[(-.1835,-.0875,.003),(-.196,-.062,.004),(-.235,-.052,.002),(-.262,-.085,.002),(-.25,-.125,.002),(-.222,-.118,.004),(-.2,-.09,.005),(-.1835,-.0875,.003)],.0011,mat('cor','#F1F0EC',.9))
    sl=sole((38,-30,0),3.5,.9); cielo('#c4d3e2',.6); ombra(sl,(.52,-.02,0),(.1,.42,0),.9,.2); cam((.012,-.19,.98),(.012,-.018,0),55)
if SC=='ceramiche':
    piano(mat('piet','#B9C4C8',.7,bump=(7,.3,'x')))
    def piatto(n,tx,R,loc,rz):
        q=[(0,.0045),(.45,.0045),(.62,.006),(.70,.011),(.78,.0165),(.9,.0215),(.985,.0255),(1,.0247),(.99,.022),(.85,.0165),(.7,.007),(.6,.0005),(.5,0),(0,0)]; q=[(r*R,z*R/.13) for r,z in q]
        m=mat(n,tex=tx,rough=.16,coat=1,bump=(28,.06,'x')); o=tornio(n,q,m,200,R*1.0); s=o.modifiers.new('ss','SUBSURF'); s.levels=1; s.render_levels=1; return put(o,loc,(0,0,rz))
    piatto('p1','piatto1',.137,(-.115,.02,0),4); piatto('p2','piatto2',.105,(.135,.085,0),-10); piatto('p3','piatto3',.078,(.1,-.115,0),0)
    def tazza(loc,rz):
        q=[(.021,0),(.0235,.002),(.026,.01),(.032,.03),(.0365,.052),(.0385,.07)]; ester=mat('tz',tex='tazza',rough=.16,coat=1); o=tornio('tz',q,ester,160); put(o,loc,(0,0,rz)); o.modifiers.new('ss','SUBSURF').render_levels=1
        it=tornio('tzi',[(0,.006),(.02,.006),(.029,.03),(.034,.052),(.0364,.07),(.0375,.0712),(.0385,.07)],mat('tzb','#FAFAF8',.16,coat=1),160); put(it,loc,(0,0,rz))
        caf=tornio('caf',[(0,.05),(.0332,.05)],mat('caf','#2a1408',.08,coat=1),90); put(caf,loc); h=tubo('man',[(.034,0,.058),(.05,0,.062),(.062,0,.05),(.058,0,.032),(.044,0,.022),(.03,0,.022)],.0042,mat('tzb2','#FAFAF8',.16,coat=1)); h.location=loc; h.rotation_euler=(0,0,math.radians(rz))
    tazza((.1,-.115,.0055),-62)
    # tovagliolo di lino sotto il piatto grande
    V=[];F=[];uv=[];S_=80
    for j in range(S_+1):
        for i in range(S_+1): u,v=i/S_,j/S_; V.append(((u-.5)*.2,(v-.5)*.34,.0012+.0028*abs(noise.noise(Vector((u*4,v*5,2))))+.002*abs(math.sin(u*14+v*2))*max(0,1-v*2)))
    for j in range(S_):
        for i in range(S_): a=j*(S_+1)+i; F.append((a,a+1,a+S_+2,a+S_+1)); uv.append([(0,0),(1,0),(1,1),(0,1)])
    put(mesh('tov',V,F,uv,[mat('lino','#3D5A80',.98,bump=(70,.25,'tela'),sheen=.2)],None,True),(-.265,-.03,0),(0,0,12))
    sl=sole((48,-34,0),3.5,.9); cielo('#c4d3e2',.6); ombra(sl,(-.02,-.34,0),(.34,.06,0),.9,.19); cam((.0,-.5,.74),(-.012,-.0,0),52,f=9)
if SC=='tessuti':
    piano(mat('piet','#C9CDCC',.75,bump=(7,.3,'x')))
    # foulard che scende dalla scatola: simulazione di stoffa
    sx,sz=.25,.075; bx=scatola('sc',sx,sx,sz,[mat('s',tex='scatola',rough=.6),mat('sl',tex='scatolalato',rough=.6)],.0015); put(bx,(-.16,.03,0),(0,0,14))
    co=scatola('cop',sx+.006,sx+.006,.03,[mat('s2',tex='scatola',rough=.6),mat('s3','#13233A',.6)],.0015); put(co,(-.16,.03,sz-.024),(0,0,14))
    for o in (bx,co): o.modifiers.new('c','COLLISION'); o.collision.thickness_outer=.003; o.collision.cloth_friction=12
    pl=D.objects['piano']; pl.modifiers.new('c','COLLISION'); pl.collision.thickness_outer=.002; pl.collision.cloth_friction=20
    n=90; w=.5; V=[((i/n-.5)*w,(j/n-.5)*w,.004*noise.noise(Vector((i*.07,j*.07,1)))) for j in range(n+1) for i in range(n+1)]; F=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)]
    uv=[[(i/n,j/n),((i+1)/n,j/n),((i+1)/n,(j+1)/n),(i/n,(j+1)/n)] for j in range(n) for i in range(n)]
    f=mesh('fou',V,F,uv,[mat('fo',tex='foulard',rough=.5,sheen=.5)],None,True); put(f,(.07,-.05,.11),(0,0,-32))
    c=f.modifiers.new('cl','CLOTH'); c.settings.quality=10; c.settings.mass=.12; c.settings.tension_stiffness=18; c.settings.compression_stiffness=18; c.settings.bending_stiffness=1.2; c.collision_settings.use_self_collision=True; c.collision_settings.distance_min=.002; c.collision_settings.self_distance_min=.002
    ss=f.modifiers.new('ss','SUBSURF'); ss.render_levels=2
    q=put(foglio('qua',.14,.2,.014,mat('q',tex='quaderno',rough=.7),mat('pg','#F4F3EF',.9)),(.32,.13,0),(0,0,-11))
    put(tubo('ela',[(0,-.1003,.0148),(0,-.03,.0149),(0,.03,.0149),(0,.1003,.0148)],.0007,mat('el','#13233A',.8),.002),(.37,.1205,0),(0,0,-11))
    sl=sole((46,-32,0),3.5,.9); cielo('#c4d3e2',.6); ombra(sl,(.62,.0,0),(.25,.42,0),.9,.22); cam((.02,-.68,.78),(.035,-.01,.02),49)
    for k in range(1,91): sc.frame_set(k)
sc.render.engine='CYCLES'; sc.cycles.samples=SAM; sc.cycles.use_denoising=True; sc.cycles.denoiser='OPENIMAGEDENOISE'; sc.cycles.device='CPU'; sc.cycles.max_bounces=6
sc.view_settings.view_transform='Khronos PBR Neutral'; sc.view_settings.exposure=float(os.environ.get('ESP','0'))
sc.render.resolution_percentage=PCT; sc.render.filepath=OUT; sc.render.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True)
