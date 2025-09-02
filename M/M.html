<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <title>Paroles — une ligne toutes les 3 minutes</title>
  <style>
    :root {
      --bg: #0f1724;
      --card: #0b1220;
      --text: #e6eef8;
      --muted: #9fb0cf;
      --accent: #60a5fa;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      background: linear-gradient(180deg,#071023 0%, #0b1220 100%);
      color: var(--text);
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial;
      padding: 24px;
    }

    .card {
      width: 100%;
      max-width: 900px;
      background: linear-gradient(180deg, rgba(255,255,255,0.02), rgba(255,255,255,0.01));
      border-radius: 12px;
      padding: 28px;
      box-shadow: 0 10px 30px rgba(2,6,23,0.6);
      border: 1px solid rgba(255,255,255,0.03);
    }

    header {
      display:flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      margin-bottom: 18px;
    }
    h1 { margin: 0; font-size: 1.1rem; letter-spacing: -0.01em; }
    .controls { display:flex; gap:8px; align-items:center; }

    button {
      background: var(--accent);
      color: #062033;
      border: none;
      padding: 8px 12px;
      border-radius: 8px;
      font-weight: 700;
      cursor: pointer;
    }
    button.secondary {
      background: rgba(255,255,255,0.06);
      color: var(--text);
      border: 1px solid rgba(255,255,255,0.03);
    }

    .display {
      min-height: 180px;
      display:flex;
      align-items:center;
      justify-content:center;
      text-align:center;
      padding: 26px;
      border-radius: 10px;
      background: linear-gradient(180deg, rgba(255,255,255,0.01), rgba(255,255,255,0.005));
      font-size: 1.25rem;
      line-height: 1.6;
      color: var(--text);
      position: relative;
      overflow: hidden;
    }

    /* fade in/out */
    .line {
      opacity: 0;
      transform: translateY(6px) scale(0.995);
      transition: opacity 700ms ease, transform 700ms ease;
      white-space: pre-wrap;
      max-width: 100%;
      padding: 0 12px;
    }
    .line.visible {
      opacity: 1;
      transform: translateY(0) scale(1);
    }

    .meta {
      margin-top: 12px;
      display:flex;
      justify-content: space-between;
      align-items:center;
      gap: 12px;
      color: var(--muted);
      font-size: 0.95rem;
    }

    .small {
      font-size: .88rem;
      color: var(--muted);
    }

    /* responsive */
    @media (max-width:600px) {
      .display { font-size: 1rem; min-height: 160px; padding: 18px; }
    }
  </style>
</head>
<body>
  <div class="card" role="region" aria-label="Affichage des paroles">
    <header>
      <h1>Affichage des paroles — 1 ligne toutes les 3 minutes</h1>
      <div class="controls" aria-hidden="false">
        <button id="startBtn">Démarrer</button>
        <button id="pauseBtn" class="secondary">Pause</button>
        <button id="resetBtn" class="secondary">Réinitialiser</button>
      </div>
    </header>

    <div class="display" id="display" aria-live="polite" aria-atomic="true">
      <div id="line" class="line">Clique sur <strong>Démarrer</strong> pour lancer l'affichage.</div>
    </div>

    <div class="meta">
      <div class="small">Ligne <span id="index">0</span> / <span id="total">0</span></div>
      <div class="small">Temps restant : <span id="remaining">—</span></div>
    </div>
  </div>

  <script>
    // --- INTERVAL: 3 minutes (180 000 ms) ---
    // Pour tester plus vite, change cette valeur (ex: 3000 pour 3s)
    const INTERVAL_MS = 180000;

    // Liste des paroles (chaque élément sera affiché une par une)
    const lines = [
`J’ai besoin de toi, que ton mi amor
Tu sais que j’viens d’en bas j’change pas l’fusil d’épaule
J’sais qui veut mon bien j’sais qui veut ma mort
J’le sais mi amor`,

Tous les soirs j’repense au passé,

J’ai du mal à y croire j’ai du mal à réaliser,

Cette fois c’est sur ça y est tu m’a laissé,

Ton cœur ne bat plus ton âme a traversé le ciel,

Mon ange ton absence me tue,

La, la fin de l’aventure,

Pourquoi t’es partie pourquoi les temps sont si dur,

J’te vois t’envoler le soir quand j’suis solo,

Ça y est j’suis saoulé j’préfère rester sous l’eau,

Nan, nan, j’vois mes rêves s’envoler j’ai plus la notion du temps,

Nan, nan, nan, nan sans toi j’vois pas l’future rien ne sera plus comme avant,

`(J’ai besoin de toi, que ton mi amor
Tu sais que j’viens d’en bas j’change pas l’fusil d’épaule
J’sais qui veut mon bien j’sais qui veut ma mort
J’le sais mi amor)`,

J’ai besoin de toi, que de toi hayati,

Ghi sm3i galbi i roh 3lik nadi,

B9iti flmadi ou hada madi,

C’était toi, et pas une autre,

C’était nous, contre les autres,

Mais c’est moi car t’es plus là,

Tout est mort,

J’pense à toi j’regarde en l’air,

J’suis triste j’en ai pas l’air,

Tout ça c’est mon malheur,

Qui protègera mes arrières,

J’me retrouve solitaire,

Perdu sans boussole,

Plus rien me console j’ai la tête sur les épaules,

Nan, nan, j’vois mes rêves s’envoler j’ai plus la notion du temps,

Nan, nan, nan, nan sans toi j’vois pas l’future rien ne sera plus comme avant,

`(J’ai besoin de toi, que ton mi amor
Tu sais que j’viens d’en bas j’change pas l’fusil d’épaule
J’sais qui veut mon bien j’sais qui veut ma mort
J’le sais mi amor)`,

J’ai besoin de toi, que de toi hayati,

Ghi sm3i galbi i roh 3lik nadi,

B9iti flmadi ou hada madi,

`(C’était toi, et pas une autre
C’était nous, contre les autres
Mais c’est moi car t’es plus là
Tout est mort)`
    ];

    // --- éléments DOM ---
    const displayEl = document.getElementById('display');
    const lineEl = document.getElementById('line');
    const startBtn = document.getElementById('startBtn');
    const pauseBtn = document.getElementById('pauseBtn');
    const resetBtn = document.getElementById('resetBtn');
    const indexEl = document.getElementById('index');
    const totalEl = document.getElementById('total');
    const remainingEl = document.getElementById('remaining');

    // état
    let timerId = null;
    let current = 0;
    let startedAt = null;
    let nextTarget = null;

    totalEl.textContent = lines.length;

    // Met à jour l'affichage d'une ligne avec animation
    function showLine(i) {
      const text = lines[i] ?? '';
      // animation: toggle classe visible
      lineEl.classList.remove('visible');
      // small timeout pour permettre la transition de sortie si nécessaire
      setTimeout(() => {
        lineEl.textContent = text;
        lineEl.classList.add('visible');
      }, 60);

      indexEl.textContent = i + 1;
      // préparer le timer info
      startedAt = Date.now();
      nextTarget = startedAt + INTERVAL_MS;
      updateRemaining();
    }

    function updateRemaining() {
      if (!nextTarget) {
        remainingEl.textContent = '—';
        return;
      }
      const ms = Math.max(0, nextTarget - Date.now());
      const minutes = Math.floor(ms / 60000);
      const seconds = Math.floor((ms % 60000) / 1000);
      remainingEl.textContent = ${minutes}m ${String(seconds).padStart(2,'0')}s;
      // rafraîchir chaque seconde si timer actif
      if (timerId) {
        requestAnimationFrame(() => setTimeout(updateRemaining, 1000));
      }
    }

    function step() {
      // afficher la ligne courante
      showLine(current);
      // avancer l'index pour la prochaine fois (boucle)
      current = (current + 1) % lines.length;
    }

    function start() {
      if (timerId) return; // déjà démarré
      // si on n'a encore rien affiché, afficher d'abord la ligne 0 puis démarrer
      if (indexEl.textContent === '0' || lineEl.textContent.includes('Clique')) {
        showLine(current);
        current = (current + 1) % lines.length;
      }
      // timer principal: appelle step toutes les INTERVAL_MS
      timerId = setInterval(step, INTERVAL_MS);
      startBtn.textContent = 'En cours';
      startBtn.disabled = true;
      pauseBtn.disabled = false;
      updateRemaining();
    }

    function pause() {
      if (!timerId) return;
      clearInterval(timerId);
      timerId = null;
      startBtn.textContent = 'Reprendre';
      startBtn.disabled = false;
      pauseBtn.disabled = true;
      // stop countdown
      updateRemaining();
    }

    function reset() {
      pause();
      current = 0;
      lineEl.classList.remove('visible');
      lineEl.textContent = 'Clique sur Démarrer pour lancer l\'affichage.';
      indexEl.textContent = '0';
      nextTarget = null;
      remainingEl.textContent = '—';
      startBtn.textContent = 'Démarrer';
      startBtn.disabled = false;
      pauseBtn.disabled = false;
    }

    // évènements
    startBtn.addEventListener('click', start);
    pauseBtn.addEventListener('click', pause);
    resetBtn.addEventListener('click', reset);

    // initialisation : bouton pause désactivé tant que non démarré
    pauseBtn.disabled = true;

    // accessibilité: support clavier (Espace pour start/pause)
    document.addEventListener('keydown', (e) => {
      if (e.code === 'Space') {
        e.preventDefault();
        if (timerId) pause(); else start();
      }
    });

    // au chargement, afficher total et première info
    totalEl.textContent = lines.length;
  </script>
</body>
</html>