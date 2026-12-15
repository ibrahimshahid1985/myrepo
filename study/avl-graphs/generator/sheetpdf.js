const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + __dirname + '/AVL_Graphs_quiz_sheet.html'); await p.waitForTimeout(500);
  await p.emulateMedia({ media: 'print' });
  await p.pdf({ path: 'AVL_Graphs_quiz_sheet.pdf', format: 'A4', printBackground: true,
    margin: { top: '12mm', bottom: '14mm', left: '12mm', right: '12mm' },
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#888">AVL Trees & Graphs, quiz sheet · <span class="pageNumber"></span>/<span class="totalPages"></span></div>' });
  await b.close();
})();
