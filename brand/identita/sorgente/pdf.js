// node pdf.js <cartella tavole> <uscita.pdf> — unisce le 17 tavole in un PDF 1920×1080
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const [,,d,o]=process.argv;const b=await chromium.launch();const p=await b.newPage();
const fl=fs.readdirSync(d).filter(f=>/^\d\d\.html$/.test(f)).sort();const h=fl.map(f=>fs.readFileSync(d+'/'+f,'utf8'));
const stile=h[0].match(/<style>.*?<\/style>/s)[0];fs.writeFileSync(d+'/libro.html','<!doctype html><meta charset="utf-8">'+stile+'<style>@page{size:1920px 1080px;margin:0}body>div{break-after:page;break-inside:avoid}body>div:last-child{break-after:auto}</style>'+h.map(x=>x.split('</style>').slice(1).join('</style>')).join('\n'));
await p.goto('file://'+d+'/libro.html');await p.waitForTimeout(1500);await p.pdf({path:o,width:'1920px',height:'1080px',printBackground:true});await b.close()})()
