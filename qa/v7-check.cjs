const fs = require('node:fs');
const assert = require('node:assert/strict');
const {chromium} = require('../../.task-tools/node_modules/playwright');

const pages = ['index.html','atlas.html','background.html','library.html',
  'reader-apostles.html','reader-nicene.html','reader-athanasian.html'];

async function run(base) {
  const live = base.startsWith('https:');
  const browser = await chromium.launch({channel:'msedge',headless:true});
  const results = [];
  try {
    for (const width of live ? [390,1440] : [320,375,430,768,1024,1440,1920]) {
      const page = await browser.newPage({viewport:{width,height:width<500?740:850},isMobile:width<500,
        hasTouch:width<500,reducedMotion:'reduce'});
      const errors=[];
      page.on('pageerror',error=>errors.push(error.message));
      const fit = () => page.evaluate(() => document.documentElement.scrollWidth <= document.documentElement.clientWidth+1);
      for (const path of pages) {
        const response = await page.goto(base+path,{waitUntil:'domcontentloaded'});
        assert(response.ok(),path);
        assert(await fit(),path+' '+width);
        assert.equal(await page.locator('.corner-nav-toggle').count(),1);
        const maps = page.locator('[data-reading-map]');
        for (const map of await maps.all()) {
          const views = map.locator('[data-gt-view]');
          assert.equal(await views.count(),5);
          for (let i=0;i<5;i++) {
            await views.nth(i).evaluate(el=>el.click());
            assert.equal(await views.nth(i).getAttribute('aria-pressed'),'true');
            assert(await fit());
          }
        }
      }
      await page.goto(base+'index.html',{waitUntil:'domcontentloaded'});
      assert.equal(await page.locator('[data-reading-map]').count(),4);
      if (width<=960) await page.locator('#toc-toggle').click();
      for(let pass=0;pass<3;pass++){
        for(const level of ['2','3','all','1']){
          await page.locator('.gt7-depth [data-depth="'+level+'"]').click();
          const open = await page.locator('.gt7-branch[open]').count();
          assert.equal(open,level==='1'?0:3);
          assert.equal(await page.locator('.gt7-branch [data-level="3"][open]').count()>0,level==='3'||level==='all');
        }
      }
      if (width<=960) await page.locator('#toc-close').click();
      await page.locator('.corner-nav-toggle').click();
      const actions = await page.locator('#corner-nav-panel > *').all();
      const rects = await Promise.all(actions.map(action=>action.boundingBox()));
      assert.equal(rects.length,6);
      assert(rects.every((r,i)=>r && Math.abs(r.x-rects[0].x)<2 && (!i||r.y>=rects[i-1].y+rects[i-1].height-1)));
      await page.locator('.corner-nav-toggle').click();
      const marked = page.locator('#a01 .core-thesis');
      const original = await marked.textContent();
      await marked.evaluate(el=>{
        const r=document.createRange();
        r.selectNodeContents(el);
        getSelection().removeAllRanges();
        getSelection().addRange(r);
        document.dispatchEvent(new Event('pointerup'));
      });
      await page.locator('[data-gt-preset="core"]').click();
      await page.reload({waitUntil:'domcontentloaded'});
      assert.equal(await marked.textContent(),original);
      assert(await marked.locator('.note-bold.note-fill.note-solid').count());
      await page.goto(base+'library.html',{waitUntil:'domcontentloaded'});
      if (width<=960) await page.locator('#lib-toc-toggle').click();
      await page.locator('#lib-search').fill('海德堡');
      assert(await page.locator('#lib-toc .gt7-branch[open]').count()>0);
      await page.locator('#lib-search').fill('');
      if (width<=960) await page.locator('#lib-toc-toggle').click();
      assert.equal(await page.locator('.gt7-provenance .gt7-provenance-list > li').count(),232);
      const quotation = page.locator('a.scripture-ref[href$="/ROM.9.11.RCUV"]').first();
      await quotation.click();
      assert(await page.locator('#scripture-panel').isVisible());
      await quotation.click();
      assert(await page.locator('#scripture-panel').isHidden());
      await page.goto(base+'atlas.html',{waitUntil:'domcontentloaded'});
      for (let i=0;i<3;i++){
        await page.locator('.culture-recall summary').first().click();
        await page.locator('.v5-film summary').click();
        assert(await fit());
        await page.locator('.v5-film summary').click();
        await page.locator('.culture-recall summary').first().click();
      }
      assert.equal(await page.locator('#atlas-cases article').count(),3);
      assert.deepEqual(errors,[]);
      await page.close();
      results.push({width,pages:pages.length,depth:true,mapViews:5,dock:true,note:true,provenance:232,expansionRepeats:3});
      console.log('Passed '+width+'px');
    }
    return results;
  } finally {
    await browser.close();
  }
}

const base = process.argv[2] || 'http://127.0.0.1:4186/';
run(base).then(results=>{
  if(process.argv[3]) fs.writeFileSync(process.argv[3],JSON.stringify({base,results},null,2)+'\n');
}).catch(error=>{console.error(error);process.exitCode=1});
