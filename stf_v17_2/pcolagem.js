  // 28/11: "peso da carreira" em colagem: meio corpo espalhado, fundo rosa, letra preta, destaque amarelo, glow amarelo
  PN.pcolagem = (c, tl, s, k) => {
    const T = { bg: '#FF53AB', ink: '#0D0E0C', ac: '#FFE27A' };
    const M = pMast(c, tl, { ls: 0.045, pt: 17 }); let h = M.html;
    if (c.fundo) h += `<div class="ab" data-deco style="inset:0;left:0;right:0;top:0;bottom:0;z-index:0;opacity:.16;mix-blend-mode:multiply;-webkit-mask-image:linear-gradient(180deg,transparent 8%,#000 28%,#000 80%,transparent 97%);mask-image:linear-gradient(180deg,transparent 8%,#000 28%,#000 80%,transparent 97%)"><img src="${E(c.fundo)}" style="width:100%;height:100%;object-fit:cover;filter:grayscale(1) blur(2px)"><\/div>`;
    [[540, 980, 760], [180, 700, 420], [900, 1300, 460]].forEach(([x, y, d]) => { h += `<div class="ab" data-deco style="left:${x - d / 2}px;top:${y - d / 2}px;width:${d}px;height:${d}px;right:auto;z-index:1;border-radius:50%;border:1px solid #0D0E0C2e"><\/div>`; });
    const Ti = pTit(c, Math.max(M.bot + 26, 318), k, tl, { fonte: { f: 'Rubik', p: 900, lh: 0.95, ls: -0.035 }, base: 96, min: 80, extra: `z-index:9;color:${T.ink};` }); h += Ti.html;
    const its = c.itens || [], ats = its.map(it => (it.t ?? s.start) - s.start);
    let cur = -1; ats.forEach((a, i) => { if (tl >= a) cur = i; });
    its.forEach((it, i) => {
      const a = CAPA ? 1 : ease((tl - ats[i]) / 0.5); if (a <= 0.001) return;
      const foco = i === cur, apag = !foco && cur > i ? 0.78 : 1;
      const w = it.w || 290, hh = Math.round(w * 1.15), x = it.x, y = it.y, rot = it.rot || 0;
      h += `<div class="ab" data-deco style="left:${x - 30}px;top:${y + hh * 0.05}px;width:${w + 60}px;height:${w + 60}px;right:auto;z-index:${2 + i};border-radius:50%;background:radial-gradient(circle,#FFE27Acc 0%,#FFE27A55 40%,transparent 70%);opacity:${(a * (foco ? 1 : 0.5)).toFixed(3)}"><\/div>`;
      h += `<div class="ab" style="left:${x}px;top:${y}px;width:${w}px;height:${hh}px;right:auto;z-index:${3 + i};opacity:${(a * apag).toFixed(3)};transform:translateY(${((1 - a) * 40).toFixed(1)}px) scale(${foco ? 1.04 : 1});transform-origin:center bottom;filter:drop-shadow(4px 10px 10px #0d0e1040);-webkit-mask-image:linear-gradient(180deg,#000 70%,transparent 100%);mask-image:linear-gradient(180deg,#000 70%,transparent 100%)"><img src="${E(it.foto)}" style="width:100%;height:100%;object-fit:contain;object-position:center bottom;filter:grayscale(1) contrast(1.08) brightness(1.06)"><\/div>`;
      const ly = y + hh - 30, lw = Math.max(w + 20, 270);
      h += `<div class="ab zs" style="left:${x + w / 2 - lw / 2}px;top:${ly}px;width:${lw}px;right:auto;z-index:${20 + i};text-align:center;opacity:${a.toFixed(3)};transform:rotate(${rot}deg)">
        <div class="tx" style="font:800 ${it.big ? 30 : 26}px/1.05 Rubik,sans-serif;letter-spacing:-.01em;color:${T.ink}">${E(it.nome)}<\/div>
        <span class="tx" style="display:inline-block;margin-top:6px;padding:6px 10px;border-radius:9px;background:${foco ? T.ink : '#0D0E0Cd9'};color:${T.ac};font:700 ${it.big ? 23 : 21}px/1.15 Rubik,sans-serif">${it.n ? `<b style="font-weight:900;font-size:1.25em">${E(it.n)}<\/b> ` : ''}${E(it.txt || '')}<\/span><\/div>`;
    });
    (c.passos || []).forEach(p => { const t0 = (p.t ?? 0) - s.start; if (tl < t0) return;
      h += `<div class="ab zs" style="top:${Ti.bot + 14}px;z-index:30;${ent(tl, t0, 0.4, 16)}"><span class="tx" style="display:inline-block;padding:8px 14px;border-radius:10px;background:${T.ink};color:${T.ac};font:800 30px/1.1 Rubik,sans-serif">${E(p.texto)}<\/span><\/div>`; });
    return { bg: T.bg, fg: T.ink, escuro: 0, vars: pVars(T), html: h + `<div class="p-grao" data-deco style="opacity:.08"><\/div>`, fim: 1440, falta: false };
  };

