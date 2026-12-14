const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 390, height: 844 } });
  const base = 'file://' + process.cwd() + '/AVL_Graphs.html?reveal';
  const parts = [];
  const grab = async (hash) => {
    await p.goto('about:blank'); await p.goto(base + '#' + hash); await p.waitForTimeout(250);
    for (let k = 0; k < 4; k++) {
      const n = await p.evaluate(() => { let c = 0; for (const el of document.querySelectorAll('#app button')) { if (/Locked in my guess|Show solution|Show answer|Reveal/i.test(el.textContent)) { el.click(); c++; } } return c; });
      if (!n) break; await p.waitForTimeout(200);
    }
    return { hash: await p.evaluate(() => location.hash), html: await p.evaluate(() => document.getElementById('app').innerHTML) };
  };
  parts.push((await grab('title')).html);
  for (let q = 1; q <= 11; q++) {
    for (let i = 1; i < 60; i++) {
      const r = await grab(`q${q}/${i}`);
      if (r.hash !== `#q${q}/${i}`) break;
      parts.push(r.html);
    }
  }
  console.log('screens', parts.length);
  await p.goto(base + '#title'); await p.waitForTimeout(400);
  await p.evaluate((parts) => {
    for (const id of ['hud', 'nav', 'toasts']) { const e = document.getElementById(id); if (e) e.style.display = 'none'; }
    const st = document.createElement('style');
    st.textContent = `@page{size:390px 844px;margin:0} .pg{break-before:page;padding-top:4px} .pg:first-child{break-before:auto}
      body{background:#fff!important} *{animation:none!important;transition:none!important}
      .rv{opacity:1!important;transform:none!important;visibility:visible!important}`;
    document.head.appendChild(st);
    document.getElementById('app').innerHTML = parts.map(h => `<div class="pg">${h}</div>`).join('');
  }, parts);
  await p.waitForTimeout(1500);
  await p.pdf({ path: 'AVL_Graphs_phone.pdf', width: '390px', height: '844px', printBackground: true, margin: { top: '10px', bottom: '10px', left: '0', right: '0' } });
  await b.close();
})();
