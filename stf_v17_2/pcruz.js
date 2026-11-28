  // 28/11: CTA final em cruz (Segue no centro; Copia o link, Curte, Comenta, Reposta nos braços), fundo da intro
  PN.pcruz = (c, tl, s, k) => {
    const T = { bg: '#F4C982', ink: '#0D0E0C', ac: '#FF53AB' };
    const M = pMast(c, tl, { ls: 0.045, pt: 17 }); let h = M.html;
    // textura da intro: plenário borrado em sépia atrás, com máscara
    if (c.fundo) h += `<div class="ab" data-deco style="inset:0;left:0;right:0;top:0;bottom:0;z-index:0;opacity:.25;-webkit-mask-image:linear-gradient(180deg,transparent 10%,#000 30%,#000 78%,transparent 96%);mask-image:linear-gradient(180deg,transparent 10%,#000 30%,#000 78%,transparent 96%)"><img src="${E(c.fundo)}" style="width:100%;height:100%;object-fit:cover;object-position:center 53%;filter:grayscale(1) sepia(.6) hue-rotate(-12deg) blur(5px) contrast(.8);display:block"><\/div>`;
    const Ti = pTit(c, Math.max(M.bot + 26, 318), k, tl, { fonte: { f: 'Rubik', p: 900, lh: 0.95, ls: -0.035 }, base: 92, extra: `z-index:9;color:${T.ink};` }); h += Ti.html;
    const IC = {
      link: '<path d="M30 40a14 14 0 0 0 20 0l10-10a14 14 0 0 0-20-20l-5 5"/><path d="M40 30a14 14 0 0 0-20 0L10 40a14 14 0 0 0 20 20l5-5"/>',
      curte: '<path d="M35 60S8 44 8 25a13 13 0 0 1 27-6 13 13 0 0 1 27 6c0 19-27 35-27 35z"/>',
      comenta: '<path d="M12 14h46a5 5 0 0 1 5 5v26a5 5 0 0 1-5 5H30L16 60v-10h-4a5 5 0 0 1-5-5V19a5 5 0 0 1 5-5z"/>',
      reposta: '<path d="M14 30V24a8 8 0 0 1 8-8h32"/><path d="M46 8l8 8-8 8"/><path d="M56 40v6a8 8 0 0 1-8 8H16"/><path d="M24 62l-8-8 8-8"/>',
      segue: '<circle cx="30" cy="22" r="11"/><path d="M10 60c0-12 9-20 20-20s20 8 20 20"/><path d="M56 26v18M47 35h18"/>' };
    const svg = (k2, sz, col) => `<svg viewBox="0 0 70 70" width="${sz}" height="${sz}" fill="none" stroke="${col}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round">${IC[k2] || ''}<\/svg>`;
    const cy = Math.max(Ti.bot + 330, 1000), cx = 540, R = 300;
    const ct = c.centro || {}, tc = typeof ct.t === 'number' ? ct.t - s.start : 2.5;
    const pos = { link: [cx, cy - R], curte: [cx - R + 40, cy], comenta: [cx + R - 40, cy], reposta: [cx, cy + R] };
    const its = c.itens || [];
    its.forEach(it => { const [x, y] = pos[it.k] || [cx, cy], t0 = (it.t ?? s.start) - s.start, a = CAPA ? 1 : ease((tl - t0 + 0.15) / 0.45);
      const len = Math.hypot(x - cx, y - cy) - 120, ang = Math.atan2(y - cy, x - cx) * 180 / Math.PI;
      h += `<div class="ab" data-deco style="left:${cx}px;top:${cy - 2}px;width:${len}px;height:4px;right:auto;z-index:3;background:${T.ink};transform-origin:0 50%;transform:rotate(${ang}deg) translateX(110px) scaleX(${a.toFixed(3)})"><\/div>`;
      const sc = 0.6 + 0.4 * a, pop = a < 1 ? 1 + 0.12 * Math.sin(a * Math.PI) : 1;
      h += `<div class="ab" style="left:${x - 85}px;top:${y - 85}px;width:170px;height:170px;right:auto;z-index:6;border-radius:50%;background:${T.ink};display:flex;align-items:center;justify-content:center;opacity:${a.toFixed(3)};transform:scale(${(sc * pop).toFixed(3)})">${svg(it.k, 92, '#F4C982')}<\/div>`;
      h += `<div class="ab zs tx" style="left:${x - 160}px;top:${y + 98}px;width:320px;right:auto;z-index:7;text-align:center;font:800 40px/1.05 Rubik,sans-serif;letter-spacing:-.01em;text-transform:uppercase;color:${T.ink};opacity:${a.toFixed(3)}">${E(it.texto || '')}<\/div>`; });
    const ac = CAPA ? 1 : ease((tl - tc + 0.1) / 0.5), pc = ac < 1 ? 1 + 0.15 * Math.sin(ac * Math.PI) : 1;
    h += `<div class="ab" data-deco style="left:${cx - 300}px;top:${cy - 300}px;width:600px;height:600px;right:auto;z-index:2;border-radius:50%;border:1px solid #0D0E0C4d;background:radial-gradient(circle,#FF53AB66 0%,#FF53AB33 38%,transparent 70%);opacity:${(0.4 + 0.6 * ac).toFixed(3)}"><\/div>`;
    h += `<div class="ab" style="left:${cx - 130}px;top:${cy - 130}px;width:260px;height:260px;right:auto;z-index:8;border-radius:50%;background:${T.ac};box-shadow:0 18px 40px #0d0e0c40;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;opacity:${(0.25 + 0.75 * ac).toFixed(3)};transform:scale(${((0.85 + 0.15 * ac) * pc).toFixed(3)})">${svg('segue', 96, T.ink)}<div class="tx" style="font:900 44px/1 Rubik,sans-serif;text-transform:uppercase;color:${T.ink}">${E(ct.texto || 'Segue')}<\/div><\/div>`;
    if (ct.sub) h += `<div class="ab zs tx" style="left:${cx - 200}px;top:${cy + 140}px;width:400px;right:auto;z-index:8;text-align:center;font:700 26px/1.1 'JetBrains Mono',monospace;text-transform:uppercase;letter-spacing:.04em;color:${T.ink};opacity:${ac.toFixed(3)}">${E(ct.sub)}<\/div>`;
    return { bg: T.bg, fg: T.ink, escuro: 0, vars: pVars(T), html: h + `<div class="p-grao" data-deco style="opacity:.07"><\/div>`, fim: cy + R + 160, falta: false };
  };

