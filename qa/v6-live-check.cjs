const fs=require('node:fs'),assert=require('node:assert/strict');
const {chromium}=require('../../.task-tools/node_modules/playwright');
const meta=require('../deployment.json');

(async()=>{
 const browser=await chromium.launch({channel:'msedge',headless:true});
 const results=[];
 try{
  const sites=process.argv.slice(2);
  const verified=await Promise.all((sites.length ? sites : [meta.githubPagesUrl,meta.surgeUrl,meta.vercelUrl]).map(async base=>{
   const page=await browser.newPage({viewport:{width:390,height:844}});
   const passageFrame=page.locator('#scripture-frame');
   async function verifyPassage(section, chapter, firstVerse) {
    const query=new URL(await passageFrame.getAttribute('src'));
    assert.equal(query.hostname,'bible.fhl.net');
    assert.equal(query.searchParams.get('VERSION'),'rcuv');
    assert.equal(query.searchParams.get('sec'),section);
    const frame=await passageFrame.contentFrame();
    const verse=frame.locator('a[name="'+chapter+':'+firstVerse+'"]');
    await verse.waitFor({state:'attached',timeout:30000});
    const provider=page.frames().find(candidate=>candidate.url()===query.href);
    assert(provider,'the embedded reader navigated to the cited passage');
    await provider.waitForFunction(anchor=>{
     const node=document.getElementsByName(anchor)[0];
     const y=node?.getBoundingClientRect().y;
     return y>=-3 && y<=innerHeight;
    },chapter+':'+firstVerse,{timeout:7000}).catch(error=>{
     throw new Error(base+' could not position '+query.hash,{cause:error});
    });
    return frame;
   }
   const response=await page.goto(base+'library.html',{waitUntil:'domcontentloaded'});
   assert.equal(response.status(),200);
   const ref=page.locator('a.scripture-ref[href$="/ROM.9.11.RCUV"]').first();
   await ref.click();
   const remote=await verifyPassage('11',9,11);
   const text=await remote.locator('body').innerText();
   const liveText=/雙胞胎還沒有生下來/.test(text);
   assert(liveText,'the protected frame displays the expected translation');
   assert(!text.includes('絆腳石'),'only the cited verse is included');
   await ref.click();
   assert(await page.locator('#scripture-panel').isHidden());
   await page.goto(base+'index.html',{waitUntil:'domcontentloaded'});
   const cross=page.locator('a.scripture-ref[data-book="1JN"][data-chapter="1"][data-endchapter="2"]').first();
   await cross.click();
   await verifyPassage('5-999',1,5);
   await page.getByRole('button',{name:'第 2 章'}).click();
   const finalChapter=await verifyPassage('1-2',2,1);
   await finalChapter.locator('a[name="2:2"]').waitFor({state:'attached'});
   assert.equal(await finalChapter.locator('a[name="2:3"]').count(),0);
   await page.locator('#scripture-close').click();
   await page.goto(base+'atlas.html',{waitUntil:'domcontentloaded'});
   assert.equal(await page.locator('.lens-card').count(),3);
   await page.locator('.lens-card summary').first().click();
   assert.equal(await page.locator('.lens-card details[open]').count(),1);
   assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),390);
   const result={base,version:'RCUV 2010',reference:'ROM 9:11',crossChapter:'1JN 1:5–2:2',liveText,repeatClickCloses:true,lensCards:3};
   await page.close();
   return result;
  }));
  results.push(...verified);
 }finally{await browser.close()}
 if (!process.argv[2]) fs.writeFileSync('qa/v6-live-report.json',JSON.stringify(results,null,2)+'\n');
 console.log(JSON.stringify(results,null,2));
})().catch(e=>{console.error(e);process.exitCode=1});

