const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:+process.argv[5]||1280,height:900}});
pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.route('http://swk.local/**',r=>{let u=new URL(r.request().url()).pathname;const f=path.join('/home/user/suiteswithkeith',decodeURIComponent(u));fs.existsSync(f)?r.fulfill({path:f}):r.fulfill({status:404,body:''})});
await pg.route(/^https?:\/\/(?!swk\.local)/,r=>r.abort());
await pg.goto('http://swk.local/'+process.argv[2]);await pg.addStyleTag({content:'.reveal{opacity:1!important;transform:none!important}'});
const el=pg.locator(process.argv[3]).first();await el.scrollIntoViewIfNeeded();await pg.evaluate(()=>document.querySelectorAll('img').forEach(i=>i.loading='eager'));await pg.waitForTimeout(2000);
await el.screenshot({path:process.argv[4]});await b.close()})();
