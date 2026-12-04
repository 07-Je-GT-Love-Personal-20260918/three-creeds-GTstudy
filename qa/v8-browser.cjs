const assert = require('node:assert/strict');
const fs = require('node:fs');
const {chromium} = require('../../.task-tools/node_modules/playwright');

const files = [
  'index.html','apostles-study.html','nicene-study.html','athanasian-study.html','compare.html',
  'atlas.html','background.html','memorize.html','library.html',
  'reader-apostles.html','reader-nicene.html','reader-athanasian.html','sources.html','connections.html','discernment.html',
  'reader-belgic.html','reader-heidelberg.html','reader-dort.html',
];
const base = process.argv[2] || 'http://127.0.0.1:4188/';
const report = process.argv[3];
const devices = base.startsWith('https:') ? [[390,844],[1440,900]] :
  [[320,700],[390,844],[430,900],[667,375],[768,850],[1024,820],[1440,900],[1920,1050]];

async function main() {
  const browser = await chromium.launch({channel:'msedge',headless:true});
  try {
    const results=[];
    for (const [width,height] of devices) {
      const context=await browser.newContext({viewport:{width,height},deviceScaleFactor:1,
        isMobile:width<500,hasTouch:width<961,reducedMotion:'reduce'});
      const page = await context.newPage();
      const errors=[];
      page.on('pageerror',error=>errors.push(error.message+' at '+page.url()));
      if (!base.startsWith('https:')) {
        await page.route('https://bible.fhl.net/**', route=>route.fulfill({contentType:'text/html',body:'<p>RCUV browser test</p>'}));
      }
      const goto=async(path)=> {
        const response=await page.goto(base+path,{waitUntil:'domcontentloaded',timeout:45000});
        assert(response?.ok() || (!response && path.includes('#')),path);
        await page.locator('.r8-header').waitFor({state:'visible'});
      };
      const fit=async(label)=>{
        const layout=await page.evaluate(()=>{
          const viewport=document.documentElement.clientWidth;
          const header=document.querySelector('.r8-header');
          const nav = [...header.querySelectorAll('.r10-toplinks a')].map(link => {
            const text=link.querySelector('span').getBoundingClientRect();
            const card=link.getBoundingClientRect();
            return text.left>=card.left-1 && text.right<=card.right+1;
          });
          return {viewport,scroll:document.documentElement.scrollWidth,top:header.scrollWidth,nav,
            header:header.clientWidth,title:document.title,
            panels:[...document.querySelectorAll('.r8-sidebar:not([hidden]), .corner-nav-panel:not([hidden]), .scripture-panel:not([hidden])')]
              .filter(el=>el.getClientRects().length)
              .map(el=>{const {left,right,top,bottom}=el.getBoundingClientRect();return {left,right,top,bottom}})};
        });
        assert(layout.scroll<=layout.viewport+1 && layout.top<=layout.header+1 && layout.nav.every(Boolean),
          JSON.stringify({width,height,label,layout}));
        for(const box of layout.panels) assert(box.left>=-1&&box.right<=layout.viewport+1&&box.top>=-1&&box.bottom<=height+1,JSON.stringify({label,box}));
      };

      for (const file of files) {
        await goto(file);
        assert.equal(await page.locator('main h1').count(),1,file);
        assert.equal(await page.locator('.r8-header [data-r8-toc]').count(),1,file);
        await fit(file);
      }
      await goto('library.html#readers');
      assert.equal(await page.locator('.r11-shelf a').count(),6);
      await page.locator('#lib-toc-toggle').click();
      assert(await page.locator('#lib-toc').isVisible());
      await fit('combined reader chapters');
      await page.locator('#lib-toc-toggle').click();
      assert(await page.locator('#lib-toc').isHidden());
      await page.locator('.r11-shelf a[href="reader-heidelberg.html"]').click();
      await page.waitForURL('**/reader-heidelberg.html');
      assert.equal(await page.locator('[data-original-unit]').count(),129);
      assert.equal(await page.locator('.r11-day').count(),52);
      for(let time=0;time<3;time++){
        await page.locator('.r11-inline-toc > details > summary').click();
        await fit('all-text reader index');
        await page.locator('.r11-inline-toc > details > summary').click();
      }
      await page.locator('.r11-legend a[href="#heidelberg-59"]').click();
      await page.waitForURL('**/reader-heidelberg.html#heidelberg-59');
      await page.locator('.r11-legend a[href="#heidelberg-59"][aria-current]').waitFor();
      assert(await page.locator('#heidelberg-59 .original-body').isVisible());
      await fit('original structure-map jump');
      await goto('reader-nicene.html#nicene-p7');
      assert.equal(await page.locator('main .original-body > p').count(),7);
      assert(await page.locator('.r11-meter a[href="#nicene-p4"][aria-current]').count());
      await fit('clean creed reader');
      await goto('index.html');
      assert.equal(await page.locator('.r10-creed').count(),3);
      assert.equal(await page.locator('.r10-creed a[href^="reader-"]').count(),3);
      const trigger=page.locator('[data-r8-toc]');
      assert.equal((await trigger.textContent()).trim(),'');
      assert((await trigger.boundingBox()).x<50);
      assert(await page.locator('#r8-directory').isHidden());
      assert.equal(await page.locator('#themes .r9-topic').count(),6);
      assert.equal(await page.locator('.clause').count(),0);
      assert.equal(await page.locator('#panorama .r8-cta').getAttribute('href'),'apostles-study.html');
      await page.locator('[data-r8-settings]').click();
      for (const palette of ['ocean','violet','amber','forest']) {
        await page.locator('[data-r8-home-palette="'+palette+'"]').click();
        assert.equal(await page.locator('html').getAttribute('data-palette'),palette);
      }
      await page.locator('[data-r8-appearance]').click();
      assert.equal(await page.locator('html').getAttribute('data-scheme'),'dark');
      await page.locator('[data-r8-appearance]').click();
      await page.locator('[data-r8-settings-close]').click();
      for(let attempt=0;attempt<3;attempt++){
        const menu=page.locator('[data-r8-toc]');
        if (await menu.getAttribute('aria-expanded')==='true') await menu.click();
        await menu.click();
        assert(await page.locator('#r8-directory').isVisible());
        if (attempt===0) {
          const search=page.locator('[data-r8-search]');
          await search.fill('同质');
          await page.locator('[data-r8-results] a[href*="nicene-study"]').first().waitFor({state:'visible'});
          await search.fill('');
        }
        await fit('directory open');
        await page.locator('[data-r8-close]').click();
        assert(await page.locator('#r8-directory').isHidden());
        await page.locator('.corner-nav-toggle').click();
        await fit('corner navigation');
        await page.keyboard.press('Escape');
      }
      await goto('index.html#a01');
      await page.waitForURL('**/apostles-study.html#a01');
      assert.equal(await page.locator('details.r8-clause').count(),12);
      await page.waitForFunction(()=>document.querySelector('#a01').open);
      assert.equal(await page.locator('#context-dossier .r10-stop').count(),4);
      for(let n=0;n<3;n++) {
        await page.locator('#a01 summary').first().click();
        assert.equal(await page.locator('#a01').evaluate(el=>el.open),false);
        await page.locator('#a01 summary').first().click();
        assert.equal(await page.locator('#a01').evaluate(el=>el.open),true);
        await fit('expanded passage');
      }
      const thesis=page.locator('#a01 .core-thesis');
      const original=await thesis.textContent();
      await thesis.evaluate(el=>{
        const range=document.createRange();
        range.selectNodeContents(el);
        const sel=getSelection();sel.removeAllRanges();sel.addRange(range);
        document.dispatchEvent(new Event('pointerup'));
      });
      await page.locator('[data-gt-preset="core"]').click();
      assert.equal(await thesis.textContent(),original);
      assert(await thesis.locator('.note-bold.note-fill').count());
      const directory = page.locator('#r8-directory');
      if (!(await directory.isVisible())) await page.locator('[data-r8-toc]').click();
      await directory.getByRole('button',{name:'全部',exact:true}).click();
      assert.equal(await directory.locator('[data-r9-branch]:not([open])').count(),0);
      await directory.getByRole('button',{name:'章节',exact:true}).click();
      assert.equal(await directory.locator('[data-r9-branch][open]').count(),0);
      await directory.getByRole('button',{name:'一级',exact:true}).click();
      assert.equal(await directory.locator('nav > details[open]').count(),0);
      await fit('directory levels');
      await goto('discernment.html#case-eternal-son');
      assert.equal(await page.locator('.r10-case').count(),6);
      const evidence=page.locator('#case-eternal-son-analysis');
      for(let i=0;i<3;i++){
        await evidence.locator('summary').click();
        assert.equal(await evidence.locator('.r10-argument li:visible').count(),3);
        await fit('doctrine evidence');
        if(i<2)await evidence.locator('summary').click();
      }
      await page.locator('[data-r8-toc]').click();
      await page.locator('[data-r10-current] a[href="#case-eternal-son-analysis"]').waitFor();
      await fit('contextual directory');
      await page.keyboard.press('Escape');
      assert(await page.locator('#r8-directory').isHidden());
      await goto('connections.html#thread-son');
      assert.equal(await page.locator('.r9-route').count(),6);
      assert.equal(await page.locator('.r9-comparison blockquote').count(),18);
      assert((await page.locator('.r9-route a.scripture-ref').count())>=18);
      for (const id of ['son-bible','son-history','son-creeds','son-covenant']) {
        const step=page.locator('[data-r9-step="'+id+'"]');
        await step.click();
        assert.equal(await step.getAttribute('aria-pressed'),'true');
        assert.equal(await page.locator('#'+id).getAttribute('data-r9-selected'),'');
        await fit('study route '+id);
      }
      const recall=page.locator('#thread-son .r9-recall');
      for (let i=0;i<3;i++) {
        await recall.locator('summary').click();
        assert(await recall.locator('p').isVisible());
        await fit('recall open');
        await recall.locator('summary').click();
      }
      await goto('nicene-study.html#lab-nicene');
      const version=page.locator('[data-version="1"]');
      await version.evaluate(button=>button.scrollIntoView({block:'center',behavior:'instant'}));
      await version.click();
      assert(await page.locator('[data-version-note="1"]').isVisible());
      await fit('interactive version diagram');
      await goto('athanasian-study.html#lab-athanasian');
      const term=page.locator('[data-term="christ"]');
      await term.evaluate(button=>button.scrollIntoView({block:'center',behavior:'instant'}));
      await term.click();
      assert(await page.locator('[data-term-panel="christ"]').isVisible());
      await fit('two-natures diagram');
      await goto('memorize.html');
      await page.locator('[data-reader="nicene"]').click();
      assert((await page.locator('#reader-title').textContent()).includes('尼西亚'));
      const mask=page.locator('#mask-toggle');
      await mask.click(); assert(await page.locator('.hidden-word').count());
      await mask.click();
      assert.equal(await page.locator('.quiz-card').count(),6);
      await fit('memorization controls');
      await goto('library.html');
      const verse=page.locator('a.scripture-ref[href$="/ROM.9.11.RCUV"]').first();
      await verse.click();
      assert(await page.locator('#scripture-panel').isVisible());
      await fit('scripture panel');
      await verse.click();
      assert(await page.locator('#scripture-panel').isHidden());
      await goto('atlas.html');
      for(let i=0;i<3;i++){
        await page.locator('.v5-film summary').click();
        assert(await page.locator('.v5-film video').isVisible());
        await fit('map and video open');
        await page.locator('.v5-film summary').click();
      }
      assert.deepEqual(errors,[]);
      results.push({width,height,pages:files.length,expandRepeats:3,legacyBookmark:true,notes:true,scripture:true,directoryLevels:true,studyRoutes:true,workshop:true,contextualDirectory:true});
      await context.close();
      console.log('PASS '+width+'×'+height);
    }
    if(report) fs.writeFileSync(report,JSON.stringify({base,results},null,2)+'\n');
  } finally {
    await browser.close();
  }
}

main().catch(error=>{console.error(error);process.exitCode=1});
