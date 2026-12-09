const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1280,height:900}});
pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.route('http://swk.local/**',r=>{let u=new URL(r.request().url()).pathname;if(u.endsWith('/'))u+='index.html';const f=path.join('/home/user/suiteswithkeith',decodeURIComponent(u));fs.existsSync(f)?r.fulfill({path:f}):r.fulfill({status:404,body:''})});
await pg.route(/^https?:\/\/(?!swk\.local)/,r=>r.abort());
await pg.goto('http://swk.local/'+process.argv[2]);await pg.addStyleTag({content:'.reveal{opacity:1!important;transform:none!important}'});
await pg.evaluate(async()=>{document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager');for(let y=0;y<document.body.scrollHeight;y+=800){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,60))}window.scrollTo(0,0)});await pg.waitForTimeout(1200);
await pg.screenshot({path:process.argv[3],fullPage:true});await b.close()})();
