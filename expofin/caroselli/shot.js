const { chromium } = require('playwright');
(async () => {
  const [file, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  await pg.goto('file://' + file);
  await pg.waitForTimeout(400);
  const els = await pg.$$('section');
  for (let i = 0; i < els.length; i++) {
    await els[i].screenshot({ path: `${out}/${String(i + 1).padStart(2, '0')}.png` });
  }
  await b.close();
  console.log('ok', els.length);
})();
