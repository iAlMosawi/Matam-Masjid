const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const d = process.argv[2];
  const p = await b.newPage({ viewport: { width: 1032, height: 1376 }, deviceScaleFactor: 2 });
  for (let i = 1; i <= 5; i++) {
    await p.goto('file://'+d+'/ipad-'+i+'.html'); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(300);
    await p.screenshot({ path: d+'/ipad-'+i+'.png' });
  }
  await b.close();
})();
