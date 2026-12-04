const assert=require('node:assert/strict'),path=require('node:path'),os=require('node:os');
const {chromium}=require(path.join(os.homedir(),'.cache/kc-shots/node_modules/playwright'));
const base=process.env.LOCATOR_TEST_URL||'http://127.0.0.1:8793/kidney-care/';
(async()=>{const b=await chromium.launch();try{const c=await b.newContext({viewport:{width:390,height:844},hasTouch:true}),p=await c.newPage();
 await p.route('**/*',r=>new URL(r.request().url()).hostname===new URL(base).hostname?r.continue():r.abort());
 // Exercise the real map and controls with a lightweight basemap independent of tile-server availability.
 await p.route('https://tiles.renalcarematters.com/styles/**',r=>r.fulfill({contentType:'application/json',body:JSON.stringify({version:8,sources:{},layers:[{id:'background',type:'background',paint:{'background-color':'#dce8e5'}}]})}));
 await p.goto(base+'?show=hd',{waitUntil:'domcontentloaded'});await p.locator('#lc-app.lc-ready').waitFor();
 if(await p.locator('#lc-centers.atl-open').count())await p.getByRole('button',{name:'Close centers',exact:true}).click();
 const tilt=p.getByRole('button',{name:'Show tilted view',exact:true});await tilt.waitFor();await p.waitForFunction(()=>!document.querySelector('#lc-tilt').disabled);
 assert.equal(await tilt.locator('svg circle').count(),1);await tilt.click();await p.waitForFunction(()=>Math.abs(window.RCMLocator.map().getPitch()-45)<1);assert.equal(await p.locator('#lc-tilt').getAttribute('aria-pressed'),'true');assert.equal(await p.locator('#lc-tilt svg ellipse').count(),1);
 await p.getByRole('button',{name:'Show top view',exact:true}).click();await p.waitForFunction(()=>window.RCMLocator.map().getPitch()<1);
 await p.getByRole('button',{name:'Expand map',exact:true}).click();
 const session=await c.newCDPSession(p);const points=y=>[{id:1,x:150,y,radiusX:6,radiusY:6,force:1},{id:2,x:210,y,radiusX:6,radiusY:6,force:1}];
 await session.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:points(500)});
 for(const y of [490,475,460,445]){await session.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:points(y)});await p.waitForTimeout(40)}
 await session.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});
 await p.waitForFunction(()=>window.RCMLocator.map().getPitch()>5);assert(await p.locator('#lc-app').evaluate(e=>e.classList.contains('lc-touch-fullscreen')));
 assert.equal(await p.locator('#lc-tilt').getAttribute('aria-label'),'Show top view');assert.equal(await p.locator('#lc-tilt svg ellipse').count(),1);
 await p.getByRole('button',{name:'Show top view',exact:true}).click();await p.waitForFunction(()=>window.RCMLocator.map().getPitch()<1);
 await p.locator('#lc-needs-open').click();await p.locator('.lc-tilt-help>summary').click();assert.equal(await p.locator('.lc-tilt-fingers').evaluate(e=>getComputedStyle(e).animationName),'lc-two-finger-tilt');
 await p.emulateMedia({reducedMotion:'reduce'});assert.equal(await p.locator('.lc-tilt-fingers').evaluate(e=>getComputedStyle(e).animationName),'none');
 await p.screenshot({path:'/tmp/kcf-tilt-help.png'});await c.close();console.log('PASS Top/Tilted buttons, real two-finger pitch, stable expanded map, gesture help and reduced motion');
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});
