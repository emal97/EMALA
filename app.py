<!doctype html>
<html lang="fr">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Emala Engine v4.1 — Laboratoire de Physique</title>
  <style>
    :root {
      --bg: #0b0d10;
      --surface: #12161c;
      --surface-2: #181d25;
      --border: #262e3a;
      --text: #eef2f7;
      --muted: #9aa6b8;
      --accent: #ef4444;
      --curve: #38bdf8;
      --ok: #22c55e;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
    }
    .emala-app { max-width: 1380px; margin: 0 auto; padding: 20px 24px 36px; }
    .topbar {
      display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between;
      gap: 16px; padding-bottom: 16px; border-bottom: 1px solid var(--border);
    }
    .nav-links { display: flex; flex-wrap: wrap; gap: 8px; }
    .nav-links a {
      color: var(--muted); text-decoration: none; font-weight: 600;
      white-space: nowrap; padding: 8px 14px; border-radius: 10px;
    }
    .nav-links a.active, .nav-links a:hover { color: var(--text); background: var(--surface-2); }
    .status-pill {
      display: inline-flex; align-items: center; gap: 8px; padding: 7px 12px;
      border-radius: 999px; background: var(--surface); border: 1px solid var(--border);
      font-size: 0.85rem; color: var(--muted); white-space: nowrap;
    }
    .dot { width: 8px; height: 8px; border-radius: 50%; background: var(--ok); }
    .workspace {
      display: grid; grid-template-columns: minmax(0, 1fr) 320px;
      gap: 24px; margin-top: 24px; align-items: start;
    }
    .sim-panel, .social-panel {
      background: var(--surface); border: 1px solid var(--border); border-radius: 16px; padding: 22px;
    }
    .sim-header { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 16px; margin-bottom: 20px; }
    h1 { margin: 0; font-size: 1.65rem; }
    .subtitle { margin: 6px 0 0; color: var(--muted); font-size: 0.95rem; }
    .actions { display: flex; gap: 8px; }
    button {
      background: var(--surface-2); color: var(--text); border: 1px solid var(--border);
      border-radius: 10px; padding: 8px 12px; font-weight: 600; cursor: pointer;
    }
    button:hover { border-color: #475569; }
    .controls-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 18px; margin-bottom: 20px; }
    .control-head { display: flex; justify-content: space-between; font-size: 0.9rem; margin-bottom: 8px; }
    .control-head span { color: #f87171; font-variant-numeric: tabular-nums; font-weight: 700; }
    input[type="range"] { width: 100%; accent-color: var(--accent); }
    .kpis { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; margin-bottom: 20px; }
    .kpi { background: var(--surface-2); border: 1px solid var(--border); border-radius: 12px; padding: 14px 16px; }
    .kpi span { display: block; color: var(--muted); font-size: 0.85rem; }
    .kpi strong { display: block; margin-top: 6px; font-size: 1.5rem; font-variant-numeric: tabular-nums; }
    .canvas-wrap { position: relative; background: #0d1015; border: 1px solid var(--border); border-radius: 12px; overflow: hidden; }
    canvas { display: block; width: 100%; height: auto; }
    .hover-readout { padding: 8px 12px; border-top: 1px solid var(--border); font-size: 0.84rem; color: var(--muted); font-variant-numeric: tabular-nums; }
    .social-panel h2 { margin: 0; font-size: 1.15rem; }
    .muted { color: var(--muted); font-size: 0.88rem; margin: 6px 0 14px; }
    .lead-member { padding: 12px 0; border-top: 1px solid var(--border); border-bottom: 1px solid var(--border); margin-bottom: 14px; }
    .section-label { color: #60a5fa; font-size: 0.82rem; font-weight: 700; margin-bottom: 10px; }
    .member { display: flex; flex-direction: column; gap: 3px; margin-bottom: 12px; }
    .member .role { font-size: 0.82rem; color: #4ade80; }
    .chat-btn { width: 100%; margin-top: 8px; padding: 11px 14px; }
    @media (max-width: 980px) {
      .workspace { grid-template-columns: 1fr; }
      .controls-grid, .kpis { grid-template-columns: 1fr; }
    }
  </style>
</head>
<body>
  <div class="emala-app">
    <header class="topbar">
      <nav class="nav-links" aria-label="Navigation principale">
        <a href="#boutique">Boutique</a>
        <a href="#bibliotheque">Bibliothèque</a>
        <a href="#studio" class="active">Moteur Studio</a>
        <a href="#communaute">Communauté</a>
      </nav>
      <div class="status-pill"><span class="dot"></span>Emala Engine v4.1 · Studio Pro Actif</div>
    </header>

    <main class="workspace">
      <section class="sim-panel">
        <div class="sim-header">
          <div>
            <h1>Laboratoire de Physique &amp; Trajectoire 3D</h1>
            <p class="subtitle">Simulateur de moteur physique en temps réel (calculs vectoriels et cinématiques)</p>
          </div>
          <div class="actions">
            <button id="btn-moon" type="button">Preset : Lune</button>
            <button id="btn-earth" type="button">Terre</button>
            <button id="btn-reset" type="button">Reset</button>
          </div>
        </div>

        <div class="controls-grid">
          <div class="control">
            <div class="control-head"><label for="v0">Vitesse Initiale (m/s)</label><span id="v0-val">50</span></div>
            <input id="v0" type="range" min="5" max="150" value="50" />
          </div>
          <div class="control">
            <div class="control-head"><label for="angle">Angle de Tir (Degrés)</label><span id="angle-val">45</span></div>
            <input id="angle" type="range" min="1" max="89" value="45" />
          </div>
          <div class="control">
            <div class="control-head"><label for="gravity">Gravité (m/s²)</label><span id="gravity-val">9.81</span></div>
            <input id="gravity" type="range" min="1" max="25" step="0.01" value="9.81" />
          </div>
        </div>

        <div class="kpis">
          <div class="kpi"><span>Portée Maximale</span><strong id="kpi-range">254.84 m</strong></div>
          <div class="kpi"><span>Hauteur Atteinte</span><strong id="kpi-height">63.71 m</strong></div>
          <div class="kpi"><span>Temps de Vol</span><strong id="kpi-flight">7.21 s</strong></div>
        </div>

        <div class="canvas-wrap">
          <canvas id="trajCanvas" width="920" height="340"></canvas>
          <div id="hover-readout" class="hover-readout">Survole la courbe pour inspecter (x, y, t)</div>
        </div>
      </section>

      <aside class="social-panel">
        <h2>Panneau social</h2>
        <p class="muted">Groupe : Session Studio</p>
        <div class="lead-member">
          <strong>Emala!</strong>
          <div class="muted" style="margin:2px 0 0;">(Développeur Principal)</div>
        </div>
        <div class="section-label">Membres du Studio :</div>
        <div class="member"><strong>Alex_Dev</strong><span class="role">Édition de shaders</span></div>
        <div class="member"><strong>NvidiaEng</strong><span class="role">Optimisation CUDA</span></div>
        <button id="open-chat" class="chat-btn" type="button">Ouvrir le Chat Studio</button>
      </aside>
    </main>
  </div>

  <script>
    const v0Input = document.querySelector('#v0');
    const angleInput = document.querySelector('#angle');
    const gravityInput = document.querySelector('#gravity');
    const canvas = document.querySelector('#trajCanvas');
    const ctx = canvas.getContext('2d');
    const readout = document.querySelector('#hover-readout');

    let points = [];
    let hoverPt = null;

    function compute(v0, angleDeg, g) {
      const rad = (angleDeg * Math.PI) / 180;
      const vx = v0 * Math.cos(rad);
      const vy = v0 * Math.sin(rad);
      const flightTime = (2 * vy) / g;
      const maxHeight = (vy * vy) / (2 * g);
      const range = vx * flightTime;
      return { vx, vy, flightTime, maxHeight, range };
    }

    function draw(stats) {
      const { width, height } = canvas;
      const pad = { top: 24, right: 24, bottom: 38, left: 56 };
      ctx.clearRect(0, 0, width, height);

      const maxX = Math.max(stats.range * 1.08, 10);
      const maxY = Math.max(stats.maxHeight * 1.2, 10);
      const plotW = width - pad.left - pad.right;
      const plotH = height - pad.top - pad.bottom;
      const toX = (x) => pad.left + (x / maxX) * plotW;
      const toY = (y) => pad.top + plotH - (y / maxY) * plotH;

      ctx.strokeStyle = '#1e2633';
      ctx.lineWidth = 1;
      for (let i = 0; i <= 5; i++) {
        const gy = pad.top + (plotH * i) / 5;
        ctx.beginPath(); ctx.moveTo(pad.left, gy); ctx.lineTo(width - pad.right, gy); ctx.stroke();
        ctx.fillStyle = '#7c8a9e'; ctx.font = '12px sans-serif';
        ctx.fillText(`${((maxY * (5 - i)) / 5).toFixed(0)}m`, 10, gy + 4);
      }
      for (let j = 0; j <= 6; j++) {
        const gx = pad.left + (plotW * j) / 6;
        ctx.beginPath(); ctx.moveTo(gx, pad.top); ctx.lineTo(gx, height - pad.bottom); ctx.stroke();
        ctx.fillStyle = '#7c8a9e'; ctx.font = '12px sans-serif';
        ctx.fillText(`${((maxX * j) / 6).toFixed(0)}m`, gx - 12, height - 14);
      }

      if (points.length > 1) {
        ctx.strokeStyle = '#38bdf8';
        ctx.lineWidth = 3;
        ctx.beginPath();
        points.forEach((p, i) => i ? ctx.lineTo(toX(p.x), toY(p.y)) : ctx.moveTo(toX(p.x), toY(p.y)));
        ctx.stroke();
      }
      if (hoverPt) {
        ctx.fillStyle = '#f87171';
        ctx.beginPath(); ctx.arc(toX(hoverPt.x), toY(hoverPt.y), 5, 0, Math.PI * 2); ctx.fill();
      }
    }

    function update() {
      const v0 = Number(v0Input.value);
      const angle = Number(angleInput.value);
      const g = Number(gravityInput.value);
      document.querySelector('#v0-val').textContent = v0.toFixed(0);
      document.querySelector('#angle-val').textContent = angle.toFixed(0);
      document.querySelector('#gravity-val').textContent = g.toFixed(2);

      const stats = compute(v0, angle, g);
      points = Array.from({ length: 121 }, (_, i) => {
        const t = (stats.flightTime * i) / 120;
        return { x: stats.vx * t, y: Math.max(0, stats.vy * t - 0.5 * g * t * t), t };
      });

      document.querySelector('#kpi-range').textContent = `${stats.range.toFixed(2)} m`;
      document.querySelector('#kpi-height').textContent = `${stats.maxHeight.toFixed(2)} m`;
      document.querySelector('#kpi-flight').textContent = `${stats.flightTime.toFixed(2)} s`;
      draw(stats);
    }

    canvas.addEventListener('mousemove', (e) => {
      const rect = canvas.getBoundingClientRect();
      const xPx = (e.clientX - rect.left) * (canvas.width / rect.width);
      const stats = compute(Number(v0Input.value), Number(angleInput.value), Number(gravityInput.value));
      const maxX = Math.max(stats.range * 1.08, 10);
      const targetX = Math.max(0, Math.min(maxX, ((xPx - 56) / (canvas.width - 80)) * maxX));
      hoverPt = points.reduce((best, p) => Math.abs(p.x - targetX) < Math.abs(best.x - targetX) ? p : best, points[0]);
      if (hoverPt) readout.textContent = `x = ${hoverPt.x.toFixed(1)} m  |  y = ${hoverPt.y.toFixed(1)} m  |  t = ${hoverPt.t.toFixed(2)} s`;
      draw(stats);
    });

    canvas.addEventListener('mouseleave', () => { hoverPt = null; readout.textContent = 'Survole la courbe pour inspecter (x, y, t)'; update(); });
    [v0Input, angleInput, gravityInput].forEach((el) => el.addEventListener('input', update));
    document.querySelector('#btn-moon').onclick = () => { gravityInput.value = '1.62'; update(); };
    document.querySelector('#btn-earth').onclick = () => { gravityInput.value = '9.81'; update(); };
    document.querySelector('#btn-reset').onclick = () => { v0Input.value = '50'; angleInput.value = '45'; gravityInput.value = '9.81'; update(); };
    document.querySelector('#open-chat').onclick = () => { readout.textContent = 'Chat Studio : connecté à Session Studio.'; };

    update();
  </script>
</body>
</html>
