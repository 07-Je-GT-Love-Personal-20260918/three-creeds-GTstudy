const fs = require('node:fs');
const {chromium} = require('../../.task-tools/node_modules/playwright');

const network = process.argv.includes('--network');

async function collect(browser, base) {
  const session = await browser.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true});
  try {
    const page = await session.newPage();
    const cdp = await session.newCDPSession(page);
    await cdp.send('Emulation.setCPUThrottlingRate',{rate:4});
    if (network) await cdp.send('Network.emulateNetworkConditions',{
      offline:false,latency:80,downloadThroughput:200000,uploadThroughput:85000,connectionType:'cellular4g'
    });
    await page.addInitScript(()=>{
      window.longTasks=[];
      new PerformanceObserver(list=>window.longTasks.push(...list.getEntries()))
        .observe({type:'longtask',buffered:true});
    });
    await page.goto(base,{waitUntil:'load'});
    await page.waitForFunction(()=>performance.getEntriesByName('first-contentful-paint').length>0);
    return await page.evaluate(()=>{
      const nav=performance.getEntriesByType('navigation')[0];
      const first=performance.getEntriesByName('first-contentful-paint')[0].startTime;
      const resources=performance.getEntriesByType('resource').filter(r=>r.transferSize && r.startTime < nav.loadEventEnd);
      return {
        html:nav.encodedBodySize, elements:document.querySelectorAll('*').length,
        resources:resources.length, bytes:resources.reduce((sum,r)=>sum+r.encodedBodySize,nav.encodedBodySize),
        fcp:Math.round(first), longTasks:window.longTasks.length
      };
    });
  } finally {
    await session.close();
  }
}

async function main() {
  const browser=await chromium.launch({channel:'msedge',headless:true});
  try {
    const versions={
      v7:'http://127.0.0.1:4189/',
      v8:'http://127.0.0.1:4188/'
    };
    const runs={v7:[],v8:[]};
    for(let run=0;run<5;run++){
      const labels=run%2===0?['v7','v8']:['v8','v7'];
      for(const version of labels) runs[version].push(await collect(browser,versions[version]));
    }
    const median=values=>[...values].sort((a,b)=>a-b)[Math.floor(values.length/2)];
    const summary=Object.fromEntries(Object.entries(runs).map(([version,observations])=>
      [version,Object.fromEntries(Object.keys(observations[0]).map(key=>[key,median(observations.map(row=>row[key]))]))]));
    const result={method:'Five cold Edge contexts per version, 390×844 viewport, 4× CPU throttle, local HTTP'
      +(network?', simulated 1.6 Mbps download and 80 ms latency':''),summary,runs};
    const file=network?'qa/v8-network-report.json':'qa/v8-performance-report.json';
    fs.writeFileSync(file,JSON.stringify(result,null,2)+'\n');
    console.log(JSON.stringify(summary));
  } finally {
    await browser.close();
  }
}

main().catch(error=>{console.error(error);process.exitCode=1});
