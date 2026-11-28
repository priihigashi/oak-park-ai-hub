  // 28/11: "O peso da carreira delas" no estilo da abertura: uma pessoa grande no centro (meio corpo), glow amarelo + anel, as anteriores vão pros cantos, bagunçadas
  PN.pcarreira = (c, tl, s, k) => {
    const T = { bg: '#FF53AB', ink: '#0D0E0C', ac: '#FFE27A' };
    const M = pMast(c, tl, { ls: 0.045, pt: 17 }); let h = M.html;
    if (c.fundo) h += `<div class="ab" data-deco style="inset:0;left:0;right:0;top:0;bottom:0;z-index:0;opacity:.18;mix-blend-mode:multiply;-webkit-mask-image:linear-gradient(180deg,transparent 8%,#000 28%,#000 80%,transparent 97%);mask-image:linear-gradient(180deg,transparent 8%,#000 28%,#000 80%,transparent 97%)"><img src="${E(c.fundo)}" style="width:100%;height:100%;object-fit:cover;object-position:center 40%;filter:grayscale(1) blur(2px)"><\/div>`;
    [[540, 940, 640], [160, 640, 300], [930, 1250, 340]].forEach(([x, y, d]) => { h += `<div class="ab" data-deco style="left:${x - d / 2}px;top:${y - d / 2}px;width:${d}px;height:${d}px;right:auto;z-index:1;border-radius:50%;border:1px solid #0D0E0C30"><\/div>`; });
    const Ti = pTit(c, Math.max(M.bot + 26, 318), k, tl, { fonte: { f: 'Rubik', p: 900, lh: 0.95, ls: -0.035 }, base: 96, min: 80, extra: `z-index:12;color:${T.ink};` }); h += Ti.html;
    // glow amarelo + anel atrás do centro
    h += `<div class="ab" data-deco style="left:240px;top:600px;width:600px;height:600px;right:auto;z-index:2;border-radius:50%;border:1px solid #0D0E0C55;background:radial-gradient(circle,#FFE27Ad9 0%,#FFE27A70 38%,transparent 70%)"><\/div>`;
    const its = c.itens || [], SL = c.slots || [], fim = s.end - s.start;
    const lerp = (a, b, p) => a + (b - a) * p;
    const CX = 270, CY = 590, CW = 540, CH = 720;
    let fala = null;
    its.forEach((it, i) => {
      const t0 = (it.t ?? s.start) - s.start; if (tl < t0) return;
      const t1 = it.so_canto ? t0 : ((its.slice(i + 1).find(o => !o.so_canto)?.t ?? s.end) - s.start);
      const a = ease((tl - t0) / 0.5), mv = it.so_canto ? 1 : (tl < t1 ? 0 : ease((tl - t1) / 0.6));
      const sl = SL[it.slot ?? i] || [40, 560, 170], sh = Math.round(sl[2] * 1.3);
      const x = lerp(CX, sl[0], mv), y = lerp(CY, sl[1], mv), w = lerp(CW, sl[2], mv), hh = lerp(CH, sh, mv), rot = lerp(0, sl[3] || 0, mv);
      const topo = it.topo_fade ? '#0000 0%,#000 14%,' : '';
      const z = mv > 0.5 ? 3 + i : 8;
      h += `<div class="ab" style="left:${x.toFixed(1)}px;top:${y.toFixed(1)}px;width:${w.toFixed(1)}px;height:${hh.toFixed(1)}px;right:auto;z-index:${z};opacity:${(it.so_canto ? a : Math.min(1, a)).toFixed(3)};transform:translateY(${((1 - a) * 40).toFixed(1)}px) rotate(${rot.toFixed(2)}deg);transform-origin:center bottom;filter:drop-shadow(5px 12px 12px #0d0e1050);-webkit-mask-image:linear-gradient(180deg,${topo}#000 ${it.topo_fade ? 20 : 1}%,#000 74%,#000a 88%,transparent 100%);mask-image:linear-gradient(180deg,${topo}#000 ${it.topo_fade ? 20 : 1}%,#000 74%,#000a 88%,transparent 100%)"><img src="${E(it.foto)}" style="width:100%;height:100%;object-fit:contain;object-position:center bottom;filter:grayscale(1) contrast(1.06) brightness(1.06)"><\/div>`;
      if (mv > 0.05) { const cw = 210, cx = Math.max(30, Math.min(1080 - 30 - cw, sl[0] + sl[2] / 2 - cw / 2)), cy = sl[1] + sh - 34;
        h += `<div class="ab zs" style="left:${cx}px;top:${cy}px;width:${cw}px;right:auto;z-index:${20 + i};text-align:center;opacity:${mv.toFixed(3)};transform:rotate(${(sl[3] || 0) * 0.6}deg)"><span class="tx" style="display:inline-block;padding:5px 9px;border-radius:8px;background:${T.ink};color:${T.ac};font:700 19px/1.15 Rubik,sans-serif"><b style="font-weight:900;color:#fff">${E(it.nome)}<\/b><br>${E(it.curto || it.txt || '')}<\/span><\/div>`; }
      if (!it.so_canto && mv < 0.95) fala = { it, o: (1 - mv) * a };
    });
    if (fala) { const { it, o } = fala;
      h += `<div class="ab zs" style="top:1255px;z-index:30;text-align:center;left:0;right:0;opacity:${o.toFixed(3)}"><div class="tx" style="font:900 52px/1 Rubik,sans-serif;letter-spacing:-.02em;color:${T.ink}">${E(it.nome)}<\/div><span class="tx" style="display:inline-block;margin-top:10px;padding:8px 16px;border-radius:12px;background:${T.ink};color:${T.ac};font:800 30px/1.15 Rubik,sans-serif">${it.n ? `<b style="font-weight:900;font-size:1.25em">${E(it.n)}<\/b> ` : ''}${E(it.txt || '')}<\/span><\/div>`; }
    return { bg: T.bg, fg: T.ink, escuro: 0, vars: pVars(T), html: h + `<div class="p-grao" data-deco style="opacity:.08"><\/div>`, fim: 1440, falta: false };
  };

