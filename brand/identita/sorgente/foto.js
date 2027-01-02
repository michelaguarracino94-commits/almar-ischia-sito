// node foto.js pagina.html uscita.png [larghezza] [altezza] [scala] — fotografa una pagina
const {chromium}=require('playwright');(async()=>{const [,,i,o,w=1920,h=1080,s=1,tr]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:+w,height:+h},deviceScaleFactor:+s});
await p.goto('file://'+require('path').resolve(i));await p.waitForTimeout(600);await p.screenshot({path:o,fullPage:!tr,omitBackground:!!tr});await b.close()})()
