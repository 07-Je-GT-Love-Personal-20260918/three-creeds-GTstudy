const {chromium} = require('../../.task-tools/node_modules/playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const metadata = require('../deployment.json');
const release = metadata.version.split('.')[0];

async function main() {
  const browser=await chromium.launch({channel:'msedge',headless:true});
  try {
    const publicSites=[metadata.githubPagesUrl,metadata.surgeUrl,metadata.vercelUrl];
    const verified=await Promise.all(publicSites.map(async base=>{
      const page=await browser.newPage({viewport:{width:390,height:844}});
      const panel=page.locator('#scripture-panel');
      const reader=page.frameLocator('#scripture-frame');
      const source=page.locator('#scripture-frame');
      const verseAnchor=(chapter,verse)=>reader.locator('a[name="'+chapter+':'+verse+'"]');
      async function checkSource(range) {
        const link=new URL(await source.getAttribute('src'));
        assert.equal(link.hostname,'bible.fhl.net');
        assert.equal(link.searchParams.get('VERSION'),'rcuv');
        assert.equal(link.searchParams.get('sec'),range);
      }
      async function go(path) {
        const reply=await page.goto(base+path,{waitUntil:'domcontentloaded'});
        assert(reply.ok() && page.url().startsWith(base),base+path);
      }
      await go('library.html');
      const ref=page.locator('a.scripture-ref[href$="/ROM.9.11.RCUV"]').first();
      await ref.click();
      await checkSource('11');
      await verseAnchor(9,11).waitFor({state:'attached'});
      const body=await reader.locator('body').innerText();
      assert(body.includes('雙胞胎還沒有生下來')&&!body.includes('絆腳石'),base);
      await ref.click();
      assert(await panel.isHidden());

      await go('apostles-study.html');
      const cross=page.locator('a.scripture-ref[data-book="1JN"][data-chapter="1"][data-endchapter="2"]').first();
      await cross.evaluate(el=>{
        for(let detail=el.closest('details:not([open])');detail;detail=detail.parentElement.closest('details:not([open])')) detail.open=true;
      });
      await cross.click();
      await checkSource('5-999');
      await verseAnchor(1,5).waitFor({state:'attached'});
      await page.getByRole('button',{name:'第 2 章'}).click();
      await checkSource('1-2');
      await verseAnchor(2,2).waitFor({state:'attached'});
      assert.equal(await verseAnchor(2,3).count(),0);
      await go('connections.html#thread-creation');
      const creation=page.locator('#creation-bible a.scripture-ref[data-book="GEN"]').first();
      await creation.click();
      await checkSource('1-3');
      await verseAnchor(1,3).waitFor({state:'attached'});
      await creation.click();
      assert(await panel.isHidden());
      await go('discernment.html#case-creator-analysis');
      const workshop=page.locator('#case-creator-analysis a.scripture-ref[data-book="JHN"]').first();
      await workshop.click();
      await checkSource('1-3');
      await verseAnchor(1,3).waitFor({state:'attached'});
      await workshop.click();
      assert(await panel.isHidden());
      await go('reader-heidelberg.html#heidelberg-1');
      const original=page.locator('#heidelberg-1 .original-body a.scripture-ref[data-book="ROM"][data-chapter="14"]').first();
      await original.click();
      await checkSource('7-9');
      await verseAnchor(14,9).waitFor({state:'attached'});
      await original.click();
      assert(await panel.isHidden());
      await page.close();
      return {base,single:'ROM 9:11',range:'1JN 1:5–2:2',studyRoute:'GEN 1:1–3',workshop:'JHN 1:1–3',original:'ROM 14:7–9',actualText:true,toggle:true};
    }));
    fs.writeFileSync('qa/v'+release+'-scripture-report.json',JSON.stringify(verified,null,2)+'\n');
    console.log('Actual RCUV text verified on all three hosts');
  } finally {
    await browser.close();
  }
}

main().catch(error=>{console.error(error);process.exitCode=1});
