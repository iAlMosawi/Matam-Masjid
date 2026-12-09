const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const d = process.argv[2];
  for (const [n,w,h,s] of [['header',1200,400,2],['og',1200,630,1]]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: s });
    await p.goto('file://'+d+'/'+n+'.html'); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(300);
    await p.screenshot({ path: d+'/'+n+'.png' }); await p.close();
  }
  await b.close();
})();
