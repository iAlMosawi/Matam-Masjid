const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const d = process.argv[2];
  for (const [n,w,h] of [['product-page-header',1920,823],['product-page-header-safe',1920,823],['search-results',1920,1280],['search-results-safe',1920,1280]]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 2 });
    await p.goto('file://'+d+'/'+n+'.html'); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(300);
    await p.screenshot({ path: d+'/'+n+'.png' }); await p.close();
  }
  await b.close();
})();
