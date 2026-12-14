const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + process.cwd() + '/flash.html'); await p.waitForTimeout(300);
  await p.pdf({ path: 'AVL_Graphs_flashcards.pdf', width: '390px', height: '844px', printBackground: true });
  await b.close(); })();
