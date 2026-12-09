const { chromium } = require('playwright');
(async () => {
  const dir = process.argv[2];
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 440, height: 956 }, deviceScaleFactor: 3 });
  for (const n of ['shot-1','shot-2','shot-3','shot-4','shot-5','preview']) {
    await p.setViewportSize(n==='preview'?{width:393,height:852}:{width:440,height:956});
    await p.goto('file://' + dir + '/' + n + '.html');
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(300);
    await p.screenshot({ path: dir + '/' + n + '.png' });
  }
  await b.close();
})();
