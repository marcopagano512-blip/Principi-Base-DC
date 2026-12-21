html_content = """<!DOCTYPE html>
<html lang="it">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Elettrotecnica 3ª ITIS — Regime in Corrente Continua (DC)</title>
  <style>
    :root {
      --bg-app: #0b1120;
      --bg-surface: #111827;
      --bg-card: #151f32;
      --bg-card-hover: #1b2840;
      --bg-input: #0d1526;
      --border: #24334d;
      --border-strong: #354b70;
      --text-main: #f1f5f9;
      --text-muted: #94a3b8;
      --text-dim: #64748b;
      --accent: #38bdf8;
      --accent-2: #22d3ee;
      --accent-glow: rgba(56, 189, 248, 0.16);
      --success: #10b981;
      --success-bg: rgba(16, 185, 129, 0.12);
      --warning: #f59e0b;
      --warning-bg: rgba(245, 158, 11, 0.12);
      --danger: #ef4444;
      --danger-bg: rgba(239, 68, 68, 0.12);
      --radius-lg: 16px;
      --radius-md: 12px;
      --radius-sm: 8px;
      --shadow: 0 12px 32px rgba(0, 0, 0, 0.35);
      --font-sans: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, sans-serif;
      --font-mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    html {
      scroll-behavior: smooth;
    }

    body {
      font-family: var(--font-sans);
      background: radial-gradient(circle at top right, rgba(56, 189, 248, 0.08), transparent 42%),
                  radial-gradient(circle at bottom left, rgba(16, 185, 129, 0.06), transparent 45%),
                  var(--bg-app);
      color: var(--text-main);
      line-height: 1.65;
      min-height: 100vh;
    }

    /* Top Header */
    .topbar {
      position: sticky;
      top: 0;
      z-index: 50;
      background: rgba(11, 17, 32, 0.88);
      backdrop-filter: blur(14px);
      border-bottom: 1px solid var(--border);
      padding: 0.85rem 1.25rem;
    }

    .topbar-inner {
      max-width: 1380px;
      margin: 0 auto;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 1rem;
      flex-wrap: wrap;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 0.75rem;
    }

    .brand-badge {
      width: 40px;
      height: 40px;
      border-radius: 10px;
      background: linear-gradient(135deg, #0284c7, #10b981);
      display: grid;
      place-items: center;
      font-weight: 800;
      font-size: 1rem;
      color: #fff;
      box-shadow: 0 4px 16px rgba(2, 132, 199, 0.35);
      flex-shrink: 0;
    }

    .brand-title {
      font-size: 1.05rem;
      font-weight: 700;
      letter-spacing: -0.01em;
    }

    .brand-sub {
      font-size: 0.78rem;
      color: var(--text-muted);
    }

    .nav-tabs {
      display: flex;
      gap: 0.4rem;
      background: var(--bg-surface);
      padding: 0.28rem;
      border-radius: 11px;
      border: 1px solid var(--border);
      flex-wrap: wrap;
    }

    .nav-tab {
      border: none;
      background: transparent;
      color: var(--text-muted);
      padding: 0.5rem 0.9rem;
      border-radius: 8px;
      font-size: 0.86rem;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.2s ease;
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
    }

    .nav-tab:hover {
      color: var(--text-main);
      background: rgba(255, 255, 255, 0.04);
    }

    .nav-tab.active {
      background: linear-gradient(135deg, #0284c7, #0369a1);
      color: #ffffff;
      box-shadow: 0 2px 10px rgba(2, 132, 199, 0.35);
    }

    .progress-pill {
      display: flex;
      align-items: center;
      gap: 0.6rem;
      background: var(--bg-surface);
      border: 1px solid var(--border);
      padding: 0.42rem 0.75rem;
      border-radius: 999px;
      font-size: 0.8rem;
      color: var(--text-muted);
    }

    .progress-bar-wrap {
      width: 84px;
      height: 7px;
      background: #1e293b;
      border-radius: 999px;
      overflow: hidden;
    }

    .progress-bar-fill {
      height: 100%;
      width: 0%;
      background: linear-gradient(90deg, #38bdf8, #10b981);
      transition: width 0.35s ease;
    }

    /* Main Layout */
    .container {
      max-width: 1380px;
      margin: 0 auto;
      padding: 1.5rem 1.25rem 3.5rem;
    }

    .view {
      display: none;
    }

    .view.active {
      display: block;
      animation: fadeIn 0.25s ease;
    }

    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(6px); }
      to { opacity: 1; transform: translateY(0); }
    }

    /* Hero Banner */
    .hero {
      background: linear-gradient(135deg, rgba(14, 116, 144, 0.22), rgba(16, 185, 129, 0.12));
      border: 1px solid var(--border-strong);
      border-radius: var(--radius-lg);
      padding: 1.75rem;
      margin-bottom: 1.5rem;
      box-shadow: var(--shadow);
    }

    .hero-kicker {
      display: inline-flex;
      align-items: center;
      gap: 0.45rem;
      font-size: 0.78rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: var(--accent);
      background: rgba(56, 189, 248, 0.12);
      border: 1px solid rgba(56, 189, 248, 0.28);
      padding: 0.25rem 0.7rem;
      border-radius: 999px;
      margin-bottom: 0.75rem;
    }

    .hero h1 {
      font-size: clamp(1.45rem, 2.6vw, 2.15rem);
      font-weight: 800;
      letter-spacing: -0.02em;
      margin-bottom: 0.5rem;
    }

    .hero p {
      color: var(--text-muted);
      max-width: 82ch;
      font-size: 0.98rem;
    }

    .module-pills {
      display: flex;
      gap: 0.45rem;
      flex-wrap: wrap;
      margin-top: 1.15rem;
    }

    .pill-btn {
      border: 1px solid var(--border);
      background: var(--bg-surface);
      color: var(--text-muted);
      padding: 0.42rem 0.78rem;
      border-radius: 999px;
      font-size: 0.8rem;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.2s ease;
    }

    .pill-btn:hover, .pill-btn.active {
      border-color: var(--accent);
      color: var(--text-main);
      background: var(--accent-glow);
    }

    /* Lesson Layout */
    .lesson-grid {
      display: grid;
      grid-template-columns: 270px minmax(0, 1fr);
      gap: 1.5rem;
      align-items: start;
    }

    @media (max-width: 980px) {
      .lesson-grid {
        grid-template-columns: 1fr;
      }
      .sidebar-nav {
        position: static !important;
      }
    }

    .sidebar-nav {
      position: sticky;
      top: 5.2rem;
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      padding: 1rem;
      box-shadow: var(--shadow);
    }

    .sidebar-title {
      font-size: 0.78rem;
      text-transform: uppercase;
      letter-spacing: 0.07em;
      color: var(--text-dim);
      font-weight: 700;
      margin-bottom: 0.7rem;
      padding-left: 0.4rem;
    }

    .side-link {
      width: 100%;
      text-align: left;
      background: transparent;
      border: 1px solid transparent;
      color: var(--text-muted);
      padding: 0.58rem 0.7rem;
      border-radius: var(--radius-sm);
      font-size: 0.86rem;
      font-weight: 500;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 0.5rem;
      transition: all 0.18s ease;
      margin-bottom: 0.25rem;
    }

    .side-link:hover {
      background: rgba(255, 255, 255, 0.03);
      color: var(--text-main);
    }

    .side-link.active {
      background: var(--accent-glow);
      border-color: rgba(56, 189, 248, 0.35);
      color: var(--accent);
      font-weight: 600;
    }

    .done-dot {
      width: 9px;
      height: 9px;
      border-radius: 50%;
      background: #24334d;
      flex-shrink: 0;
    }

    .side-link.completed .done-dot {
      background: var(--success);
      box-shadow: 0 0 8px rgba(16, 185, 129, 0.7);
    }

    /* Cards & Sections */
    .card {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      padding: 1.5rem;
      margin-bottom: 1.35rem;
      box-shadow: var(--shadow);
    }

    .sec-header {
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 1rem;
      margin-bottom: 1rem;
      flex-wrap: wrap;
    }

    .sec-num {
      font-family: var(--font-mono);
      font-size: 0.8rem;
      color: var(--accent);
      font-weight: 700;
    }

    .sec-title {
      font-size: 1.38rem;
      font-weight: 800;
      letter-spacing: -0.015em;
    }

    .two-col {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
      gap: 1.25rem;
      align-items: start;
      margin-top: 0.85rem;
    }

    .callout {
      background: rgba(56, 189, 248, 0.08);
      border-left: 4px solid var(--accent);
      border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
      padding: 0.85rem 1rem;
      margin: 0.9rem 0;
      font-size: 0.92rem;
    }

    .callout-warn {
      background: var(--warning-bg);
      border-left-color: var(--warning);
    }

    .formula-box {
      background: var(--bg-input);
      border: 1px solid var(--border-strong);
      border-radius: var(--radius-md);
      padding: 0.9rem 1.1rem;
      margin: 0.75rem 0;
      font-family: var(--font-mono);
      font-size: 0.95rem;
      color: #e0f2fe;
      overflow-x: auto;
    }

    ul.clean-list {
      padding-left: 1.2rem;
      margin: 0.55rem 0 0.85rem;
    }

    ul.clean-list li {
      margin-bottom: 0.45rem;
      color: var(--text-main);
    }

    table.data-table {
      width: 100%;
      border-collapse: collapse;
      margin: 0.8rem 0;
      font-size: 0.88rem;
    }

    table.data-table th,
    table.data-table td {
      border: 1px solid var(--border);
      padding: 0.65rem 0.75rem;
      text-align: left;
    }

    table.data-table th {
      background: #1a263d;
      color: var(--accent);
      font-weight: 700;
    }

    table.data-table tr:nth-child(even) td {
      background: rgba(255, 255, 255, 0.015);
    }

    /* Schema SVG Frame */
    .diagram-box {
      background: var(--bg-input);
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      padding: 0.85rem;
      text-align: center;
    }

    .diagram-box svg {
      width: 100%;
      max-height: 250px;
      height: auto;
    }

    .diagram-caption {
      font-size: 0.78rem;
      color: var(--text-muted);
      margin-top: 0.45rem;
    }

    /* Exercises */
    .exercise-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(310px, 1fr));
      gap: 1rem;
      margin-top: 1rem;
    }

    .ex-card {
      background: var(--bg-input);
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      padding: 1rem;
    }

    .ex-tag {
      display: inline-block;
      font-size: 0.72rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      padding: 0.2rem 0.55rem;
      border-radius: 6px;
      margin-bottom: 0.55rem;
    }

    .ex-tag.solved {
      background: var(--accent-glow);
      color: var(--accent);
      border: 1px solid rgba(56, 189, 248, 0.3);
    }

    .ex-tag.verify {
      background: var(--warning-bg);
      color: var(--warning);
      border: 1px solid rgba(245, 158, 11, 0.3);
    }

    .ex-prompt {
      font-size: 0.92rem;
      margin-bottom: 0.75rem;
    }

    .btn {
      border: 1px solid var(--border-strong);
      background: #1e293b;
      color: var(--text-main);
      padding: 0.48rem 0.85rem;
      border-radius: var(--radius-sm);
      font-size: 0.84rem;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.18s ease;
      display: inline-flex;
      align-items: center;
      gap: 0.35rem;
    }

    .btn:hover {
      border-color: var(--accent);
      background: #24334d;
    }

    .btn-primary {
      background: linear-gradient(135deg, #0284c7, #0369a1);
      border-color: #38bdf8;
      color: #fff;
    }

    .btn-primary:hover {
      filter: brightness(1.08);
    }

    .btn-success {
      background: rgba(16, 185, 129, 0.18);
      border-color: var(--success);
      color: #6ee7b7;
    }

    .solution-panel {
      display: none;
      margin-top: 0.75rem;
      padding-top: 0.75rem;
      border-top: 1px dashed var(--border-strong);
      font-size: 0.88rem;
      color: #cbd5e1;
    }

    .solution-panel.open {
      display: block;
    }

    /* Interactive Resistor Color Code */
    .resistor-widget {
      background: var(--bg-input);
      border: 1px solid var(--border-strong);
      border-radius: var(--radius-md);
      padding: 1.1rem;
      margin-top: 0.85rem;
    }

    .band-selects {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
      gap: 0.65rem;
      margin-top: 0.85rem;
    }

    .field-group {
      display: flex;
      flex-direction: column;
      gap: 0.3rem;
    }

    .field-group label {
      font-size: 0.78rem;
      color: var(--text-muted);
      font-weight: 600;
    }

    select, input[type="number"], input[type="text"] {
      background: var(--bg-surface);
      border: 1px solid var(--border-strong);
      color: var(--text-main);
      padding: 0.5rem 0.65rem;
      border-radius: var(--radius-sm);
      font-size: 0.88rem;
      font-family: var(--font-sans);
    }

    select:focus, input:focus {
      outline: none;
      border-color: var(--accent);
      box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.15);
    }

    .resistor-readout {
      margin-top: 0.9rem;
      padding: 0.75rem 0.95rem;
      border-radius: var(--radius-sm);
      background: rgba(16, 185, 129, 0.1);
      border: 1px solid rgba(16, 185, 129, 0.3);
      font-family: var(--font-mono);
      font-size: 0.9rem;
      color: #a7f3d0;
    }

    /* Simulators View */
    .sim-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(360px, 1fr));
      gap: 1.35rem;
    }

    .slider-row {
      margin-bottom: 0.9rem;
    }

    .slider-head {
      display: flex;
      justify-content: space-between;
      font-size: 0.86rem;
      margin-bottom: 0.3rem;
    }

    .slider-val {
      font-family: var(--font-mono);
      color: var(--accent);
      font-weight: 700;
    }

    input[type="range"] {
      width: 100%;
      accent-color: var(--accent);
      cursor: pointer;
    }

    .kpi-strip {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(130px, 1fr));
      gap: 0.65rem;
      margin-top: 0.9rem;
    }

    .kpi {
      background: var(--bg-input);
      border: 1px solid var(--border);
      border-radius: var(--radius-sm);
      padding: 0.7rem;
    }

    .kpi-label {
      font-size: 0.74rem;
      color: var(--text-muted);
    }

    .kpi-val {
      font-family: var(--font-mono);
      font-size: 1.05rem;
      font-weight: 700;
      color: var(--text-main);
      margin-top: 0.15rem;
    }

    .status-banner {
      margin-top: 0.75rem;
      padding: 0.65rem 0.85rem;
      border-radius: var(--radius-sm);
      font-size: 0.85rem;
      font-weight: 600;
    }

    .status-ok {
      background: var(--success-bg);
      color: #6ee7b7;
      border: 1px solid rgba(16, 185, 129, 0.35);
    }

    .status-warn {
      background: var(--danger-bg);
      color: #fca5a5;
      border: 1px solid rgba(239, 68, 68, 0.4);
    }

    /* Quiz View */
    .quiz-q {
      background: var(--bg-input);
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      padding: 1.1rem;
      margin-bottom: 1rem;
    }

    .quiz-options {
      display: grid;
      gap: 0.45rem;
      margin-top: 0.65rem;
    }

    .opt-label {
      display: flex;
      align-items: center;
      gap: 0.6rem;
      padding: 0.55rem 0.75rem;
      border-radius: var(--radius-sm);
      border: 1px solid var(--border);
      background: var(--bg-surface);
      cursor: pointer;
      font-size: 0.9rem;
      transition: border-color 0.15s ease;
    }

    .opt-label:hover {
      border-color: var(--accent);
    }

    .feedback-box {
      margin-top: 0.65rem;
      padding: 0.65rem 0.85rem;
      border-radius: var(--radius-sm);
      font-size: 0.86rem;
      display: none;
    }

    .feedback-box.show {
      display: block;
    }

    .feedback-box.correct {
      background: var(--success-bg);
      border: 1px solid rgba(16, 185, 129, 0.35);
      color: #a7f3d0;
    }

    .feedback-box.wrong {
      background: var(--danger-bg);
      border: 1px solid rgba(239, 68, 68, 0.35);
      color: #fecaca;
    }

    /* Lab Cards */
    .lab-step {
      counter-reset: step;
      list-style: none;
      margin-top: 0.65rem;
    }

    .lab-step li {
      position: relative;
      padding-left: 2rem;
      margin-bottom: 0.55rem;
      font-size: 0.92rem;
    }

    .lab-step li::before {
      counter-increment: step;
      content: counter(step);
      position: absolute;
      left: 0;
      top: 0.1rem;
      width: 1.35rem;
      height: 1.35rem;
      border-radius: 50%;
      background: var(--accent-glow);
      border: 1px solid rgba(56, 189, 248, 0.45);
      color: var(--accent);
      font-size: 0.76rem;
      font-weight: 700;
      display: grid;
      place-items: center;
    }

    footer {
      text-align: center;
      color: var(--text-dim);
      font-size: 0.82rem;
      padding: 1.5rem 1rem 2.5rem;
      border-top: 1px solid var(--border);
      margin-top: 2rem;
    }
  </style>
</head>
<body>

<header class="topbar">
  <div class="topbar-inner">
    <div class="brand">
      <div class="brand-badge">DC</div>
      <div>
        <div class="brand-title">Elettrotecnica — Classe 3ª ITIS</div>
        <div class="brand-sub">Leggi Fondamentali in Regime Stazionario (Corrente Continua)</div>
      </div>
    </div>

    <nav class="nav-tabs" aria-label="Navigazione principale">
      <button class="nav-tab active" data-view="lezione">📘 Lezione (7 Parti)</button>
      <button class="nav-tab" data-view="simulatori">🎛️ Simulatori Interattivi</button>
      <button class="nav-tab" data-view="laboratorio">🔬 Laboratorio</button>
      <button class="nav-tab" data-view="verifica">📝 Test di Verifica</button>
    </nav>

    <div class="progress-pill" title="Sezioni completate">
      <span>Progresso:</span>
      <div class="progress-bar-wrap">
        <div class="progress-bar-fill" id="progressBar"></div>
      </div>
      <span id="progressText">0/7</span>
    </div>
  </div>
</header>

<main class="container">

  <!-- ==================== VISTA 1: LEZIONE ==================== -->
  <section id="view-lezione" class="view active">
    <div class="hero">
      <div class="hero-kicker">⚡ Regime Stazionario • Corrente Continua (DC)</div>
      <h1>Le Leggi Fondamentali dell'Elettrotecnica in Continua</h1>
      <p>
        Percorso didattico completo per la classe Terza ITIS: dai modelli ideali e reali dei bipoli alle convenzioni di segno,
        dalle leggi di Ohm e Kirchhoff al codice colori, serie/parallelo e potenza elettrica, con esercizi svolti, esercizi di verifica e simulazioni.
      </p>
      <div class="module-pills" id="quickJumpPills"></div>
    </div>

    <div class="lesson-grid">
      <aside class="sidebar-nav" aria-label="Indice delle 7 parti">
        <div class="sidebar-title">Indice della lezione</div>
        <div id="sidebarLinks"></div>
      </aside>

      <div id="lessonSections">

        <!-- PARTE 1 -->
        <article class="card" id="part-1">
          <div class="sec-header">
            <div>
              <div class="sec-num">PARTE 01 / 07</div>
              <h2 class="sec-title">Componenti Attivi e Passivi (Ideali e Reali)</h2>
            </div>
            <button class="btn" onclick="toggleComplete(1)" id="btn-complete-1">Segna come studiata</button>
          </div>

          <div class="two-col">
            <div>
              <p>Un <strong>bipolo</strong> è un elemento elettrico con due morsetti attraverso cui scambia energia con il resto del circuito.</p>
              <ul class="clean-list">
                <li><strong>Componenti attivi:</strong> possono <strong>erogare energia elettrica</strong> al circuito (es. generatori di tensione e di corrente).</li>
                <li><strong>Componenti passivi:</strong> <strong>assorbono, dissipano o immagazzinano energia</strong> (es. resistori per effetto Joule; condensatori e induttori, che in regime continuo ideale si comportano rispettivamente come circuito aperto e cortocircuito).</li>
              </ul>
            </div>

            <div class="diagram-box">
              <svg viewBox="0 0 360 155" role="img" aria-label="Generatore reale di tensione con forza elettromotrice E e resistenza interna Ri">
                <text x="180" y="18" fill="#94a3b8" font-size="11" text-anchor="middle" font-family="sans-serif">Modello del Generatore Reale di Tensione (DC)</text>
                <!-- Wire top -->
                <line x1="40" y1="72" x2="80" y2="72" stroke="#38bdf8" stroke-width="2.5"/>
                <!-- Ideal source circle -->
                <circle cx="102" cy="72" r="22" fill="#0f172a" stroke="#38bdf8" stroke-width="2.5"/>
                <text x="102" y="68" fill="#38bdf8" font-size="12" font-weight="bold" text-anchor="middle">+</text>
                <text x="102" y="83" fill="#38bdf8" font-size="12" font-weight="bold" text-anchor="middle">−</text>
                <text x="102" y="112" fill="#e2e8f0" font-size="11" text-anchor="middle">E (f.e.m.)</text>
                <!-- Ri -->
                <line x1="124" y1="72" x2="165" y2="72" stroke="#38bdf8" stroke-width="2.5"/>
                <rect x="165" y="61" width="52" height="22" rx="4" fill="#1e293b" stroke="#f59e0b" stroke-width="2.2"/>
                <text x="191" y="76" fill="#fbbf24" font-size="11" font-weight="bold" text-anchor="middle">Rᵢ</text>
                <line x1="217" y1="72" x2="310" y2="72" stroke="#38bdf8" stroke-width="2.5"/>
                <!-- Terminals -->
                <circle cx="310" cy="72" r="4" fill="#38bdf8"/>
                <circle cx="310" cy="125" r="4" fill="#38bdf8"/>
                <line x1="102" y1="94" x2="102" y2="125" stroke="#38bdf8" stroke-width="2.5"/>
                <line x1="102" y1="125" x2="310" y2="125" stroke="#38bdf8" stroke-width="2.5"/>
                <!-- Voltage V -->
                <line x1="330" y1="72" x2="330" y2="125" stroke="#10b981" stroke-width="2" stroke-dasharray="4,3"/>
                <text x="342" y="102" fill="#34d399" font-size="12" font-weight="bold">V</text>
                <!-- Current arrow -->
                <line x1="245" y1="56" x2="285" y2="56" stroke="#22d3ee" stroke-width="2"/>
                <polygon points="285,52 293,56 285,60" fill="#22d3ee"/>
                <text x="265" y="48" fill="#22d3ee" font-size="11" font-weight="bold" text-anchor="middle">I</text>
              </svg>
              <div class="diagram-caption">V = E − Rᵢ·I (in convenzione del generatore)</div>
            </div>
          </div>

          <table class="data-table">
            <thead>
              <tr>
                <th>Bipolo</th>
                <th>Modello Ideale</th>
                <th>Modello Reale (in continua)</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td><strong>Generatore di tensione</strong></td>
                <td>Tensione costante <em>E</em> indipendente dalla corrente erogata (<em>R<sub>i</sub></em> = 0).</td>
                <td>Resistenza interna <em>R<sub>i</sub></em> in serie: ai morsetti <em>V = E − R<sub>i</sub>·I</em>.</td>
              </tr>
              <tr>
                <td><strong>Generatore di corrente</strong></td>
                <td>Corrente costante <em>I<sub>0</sub></em> indipendente dalla tensione ai capi.</td>
                <td>Conduttanza interna <em>G<sub>p</sub></em> (o resistenza <em>R<sub>p</sub></em>) in parallelo.</td>
              </tr>
              <tr>
                <td><strong>Resistore</strong></td>
                <td>Relazione lineare <em>V = R·I</em> con resistenza costante e zero parassite.</td>
                <td>Tolleranza, coefficiente termico, massima potenza dissipabile e parassite.</td>
              </tr>
            </tbody>
          </table>

          <div class="exercise-grid">
            <div class="ex-card">
              <span class="ex-tag solved">Esercizio svolto</span>
              <p class="ex-prompt">Un generatore reale ha f.e.m. <strong>E = 12 V</strong> e resistenza interna <strong>R<sub>i</sub> = 2 Ω</strong>. Calcola la tensione ai morsetti quando eroga <strong>I = 1,5 A</strong>.</p>
              <button class="btn" onclick="toggleSol(this)">Mostra svolgimento</button>
              <div class="solution-panel">
                Caduta interna: <code>R<sub>i</sub> · I = 2 · 1,5 = 3 V</code>.<br/>
                Tensione ai morsetti: <code>V = E − R<sub>i</sub>·I = 12 − 3 = <strong>9 V</strong></code>.
              </div>
            </div>

            <div class="ex-card">
              <span class="ex-tag verify">Esercizio di verifica</span>
              <p class="ex-prompt">Un generatore reale ha <strong>E = 24 V</strong>. Con un carico che assorbe <strong>I = 2 A</strong>, la tensione scende a <strong>V = 21,6 V</strong>. Trova <strong>R<sub>i</sub></strong>.</p>
              <button class="btn" onclick="toggleSol(this)">Controlla risultato</button>
              <div class="solution-panel">
                <code>R<sub>i</sub> = (E − V) / I = (24 − 21,6) / 2 = 2,4 / 2 = <strong>1,2 Ω</strong></code>.
              </div>
            </div>
          </div>
        </article>

        <!-- PARTE 2 -->
        <article class="card" id="part-2">
          <div class="sec-header">
            <div>
              <div class="sec-num">PARTE 02 / 07</div>
              <h2 class="sec-title">Convenzioni del Generatore e dell'Utilizzatore</h2>
            </div>
            <button class="btn" onclick="toggleComplete(2)" id="btn-complete-2">Segna come studiata</button>
          </div>

          <div class="two-col">
            <div>
              <p>Per scrivere equazioni corrette senza errori di segno, definiamo due <strong>convenzioni sui versi di riferimento</strong> di tensione <em>v</em> e corrente <em>i</em>:</p>
              <ul class="clean-list">
                <li><strong>Convenzione del generatore:</strong> versi di <em>v</em> e <em>i</em> <strong>concordi</strong> (corrente uscente dal morsetto positivo). Con <code>p = v · i</code>: se <code>p &gt; 0</code> <strong>eroga</strong> potenza, se <code>p &lt; 0</code> <strong>assorbe</strong>.</li>
                <li><strong>Convenzione dell'utilizzatore:</strong> versi di <em>v</em> e <em>i</em> <strong>discordi</strong> (corrente entrante nel morsetto positivo). Con <code>p = v · i</code>: se <code>p &gt; 0</code> <strong>assorbe</strong> potenza, se <code>p &lt; 0</code> <strong>eroga</strong>.</li>
              </ul>
              <div class="callout">
                Il segno di <code>p = v · i</code> va sempre letto <strong>insieme alla convenzione adottata</strong>.
              </div>
            </div>

            <div class="diagram-box">
              <svg viewBox="0 0 360 155" role="img" aria-label="Confronto tra convenzione del generatore e dell'utilizzatore">
                <!-- Left: Generator -->
                <rect x="14" y="14" width="158" height="126" rx="10" fill="#111827" stroke="#24334d"/>
                <text x="93" y="34" fill="#38bdf8" font-size="11" font-weight="bold" text-anchor="middle">GENERATORE (Concordi)</text>
                <rect x="65" y="54" width="56" height="34" rx="5" fill="#1e293b" stroke="#38bdf8" stroke-width="2"/>
                <text x="93" y="75" fill="#e2e8f0" font-size="11" text-anchor="middle">Bipolo</text>
                <!-- i out right -->
                <line x1="121" y1="64" x2="152" y2="64" stroke="#22d3ee" stroke-width="2"/>
                <polygon points="152,60 160,64 152,68" fill="#22d3ee"/>
                <text x="140" y="56" fill="#22d3ee" font-size="11" font-weight="bold">i</text>
                <!-- v + on right -->
                <text x="128" y="84" fill="#34d399" font-size="12" font-weight="bold">+</text>
                <text x="53" y="84" fill="#f87171" font-size="12" font-weight="bold">−</text>
                <text x="93" y="114" fill="#94a3b8" font-size="10.5" text-anchor="middle">p = v·i &gt; 0 ⇒ Eroga</text>

                <!-- Right: Load -->
                <rect x="188" y="14" width="158" height="126" rx="10" fill="#111827" stroke="#24334d"/>
                <text x="267" y="34" fill="#fbbf24" font-size="11" font-weight="bold" text-anchor="middle">UTILIZZATORE (Discordi)</text>
                <rect x="239" y="54" width="56" height="34" rx="5" fill="#1e293b" stroke="#fbbf24" stroke-width="2"/>
                <text x="267" y="75" fill="#e2e8f0" font-size="11" text-anchor="middle">Bipolo</text>
                <!-- i in left -->
                <line x1="198" y1="64" x2="231" y2="64" stroke="#22d3ee" stroke-width="2"/>
                <polygon points="231,60 239,64 231,68" fill="#22d3ee"/>
                <text x="212" y="56" fill="#22d3ee" font-size="11" font-weight="bold">i</text>
                <!-- v + on right -->
                <text x="302" y="84" fill="#34d399" font-size="12" font-weight="bold">+</text>
                <text x="227" y="84" fill="#f87171" font-size="12" font-weight="bold">−</text>
                <text x="267" y="114" fill="#94a3b8" font-size="10.5" text-anchor="middle">p = v·i &gt; 0 ⇒ Assorbe</text>
              </svg>
              <div class="diagram-caption">Confronto tra versi di riferimento di tensione v e corrente i</div>
            </div>
          </div>

          <div class="exercise-grid">
            <div class="ex-card">
              <span class="ex-tag solved">Esercizio svolto</span>
              <p class="ex-prompt">In <strong>convenzione dell'utilizzatore</strong> si ha <strong>v = 10 V</strong> e <strong>i = −0,5 A</strong>. Assorbe o eroga potenza? Quanto vale?</p>
              <button class="btn" onclick="toggleSol(this)">Mostra svolgimento</button>
              <div class="solution-panel">
                <code>p = v · i = 10 · (−0,5) = −5 W</code>.<br/>
                In convenzione dell'utilizzatore un valore negativo indica che il bipolo <strong>eroga 5 W</strong>.
              </div>
            </div>

            <div class="ex-card">
              <span class="ex-tag verify">Esercizio di verifica</span>
              <p class="ex-prompt">In <strong>convenzione del generatore</strong> si misura <strong>v = 6 V</strong> e <strong>i = 0,8 A</strong>. Calcola la potenza e indica se eroga o assorbe.</p>
              <button class="btn" onclick="toggleSol(this)">Controlla risultato</button>
              <div class="solution-panel">
                <code>p = v · i = 6 · 0,8 = +4,8 W</code> → il bipolo <strong>eroga 4,8 W</strong>.
              </div>
            </div>
          </div>
        </article>

        <!-- PARTE 3 -->
        <article class="card" id="part-3">
          <div class="sec-header">
            <div>
              <div class="sec-num">PARTE 03 / 07</div>
              <h2 class="sec-title">Prima e Seconda Legge di Ohm</h2>
            </div>
            <button class="btn" onclick="toggleComplete(3)" id="btn-complete-3">Segna come studiata</button>
          </div>

          <div class="two-col">
            <div>
              <p><strong>Prima legge di Ohm:</strong> per un conduttore ohmico a temperatura costante, la corrente è direttamente proporzionale alla tensione applicata:</p>
              <div class="formula-box">V = R · I &nbsp;&nbsp;⇔&nbsp;&nbsp; I = V / R &nbsp;&nbsp;⇔&nbsp;&nbsp; R = V / I &nbsp;&nbsp;[R in Ω]</div>
              <p><strong>Seconda legge di Ohm:</strong> la resistenza di un filo omogeneo dipende da resistività <em>ρ</em> (Ω·m), lunghezza <em>l</em> (m) e sezione <em>S</em> (m²):</p>
              <div class="formula-box">R = ρ · (l / S) &nbsp;&nbsp;&nbsp;&nbsp; (per sezione circolare: S = π·d² / 4)</div>
            </div>

            <div class="diagram-box">
              <svg viewBox="0 0 360 155" role="img" aria-label="Conduttore cilindrico di lunghezza l, sezione S e resistività rho">
                <text x="180" y="18" fill="#94a3b8" font-size="11" text-anchor="middle">Conduttore Filiforme (2ª Legge di Ohm)</text>
                <!-- Cylinder body -->
                <rect x="85" y="45" width="180" height="54" fill="#1e293b" stroke="#38bdf8" stroke-width="2"/>
                <!-- Left ellipse -->
                <ellipse cx="85" cy="72" rx="14" ry="27" fill="#0f172a" stroke="#38bdf8" stroke-width="2"/>
                <!-- Right ellipse -->
                <ellipse cx="265" cy="72" rx="14" ry="27" fill="#172554" stroke="#38bdf8" stroke-width="2"/>
                <text x="265" y="76" fill="#7dd3fc" font-size="11" font-weight="bold" text-anchor="middle">S</text>
                <text x="175" y="76" fill="#e2e8f0" font-size="11" text-anchor="middle">Materiale: ρ</text>
                <!-- Length arrow -->
                <line x1="85" y1="120" x2="265" y2="120" stroke="#10b981" stroke-width="2"/>
                <polygon points="85,120 93,116 93,124" fill="#10b981"/>
                <polygon points="265,120 257,116 257,124" fill="#10b981"/>
                <text x="175" y="138" fill="#34d399" font-size="11.5" font-weight="bold" text-anchor="middle">Lunghezza l</text>
              </svg>
              <div class="diagram-caption">R cresce con l e diminuisce all'aumentare della sezione S</div>
            </div>
          </div>

          <div class="exercise-grid">
            <div class="ex-card">
              <span class="ex-tag solved">Esercizio svolto</span>
              <p class="ex-prompt">Filo di rame (<strong>ρ = 1,7·10⁻⁸ Ω·m</strong>), <strong>l = 50 m</strong>, diametro <strong>d = 1,6 mm</strong>. Calcola <strong>R</strong> e la corrente <strong>I</strong> con <strong>V = 12 V</strong>.</p>
              <button class="btn" onclick="toggleSol(this)">Mostra svolgimento</button>
              <div class="solution-panel">
                <code>d = 1,6·10⁻³ m</code> → <code>S = π·(1,6·10⁻³)² / 4 ≈ 2,01·10⁻⁶ m²</code>.<br/>
                <code>R = 1,7·10⁻⁸ · 50 / 2,01·10⁻⁶ ≈ <strong>0,423 Ω</strong></code>.<br/>
                <code>I = 12 / 0,423 ≈ <strong>28,4 A</strong></code>.
              </div>
            </div>

            <div class="ex-card">
              <span class="ex-tag verify">Esercizio di verifica</span>
              <p class="ex-prompt">Un resistore percorso da <strong>250 mA</strong> ha <strong>V = 15 V</strong> ai capi. Trova <strong>R</strong> e la tensione necessaria per far passare <strong>0,4 A</strong>.</p>
              <button class="btn" onclick="toggleSol(this)">Controlla risultato</button>
              <div class="solution-panel">
                <code>I = 0,25 A</code> → <code>R = 15 / 0,25 = <strong>60 Ω</strong></code>.<br/>
                Per <code>I' = 0,4 A</code>: <code>V' = 60 · 0,4 = <strong>24 V</strong></code>.
              </div>
            </div>
          </div>
        </article>

        <!-- PARTE 4 -->
        <article class="card" id="part-4">
          <div class="sec-header">
            <div>
              <div class="sec-num">PARTE 04 / 07</div>
              <h2 class="sec-title">Leggi di Kirchhoff (LKC e LKT)</h2>
            </div>
            <button class="btn" onclick="toggleComplete(4)" id="btn-complete-4">Segna come studiata</button>
          </div>

          <div class="two-col">
            <div>
              <ul class="clean-list">
                <li><strong>LKC (Legge dei Nodi):</strong> in ogni nodo, la somma delle correnti entranti uguaglia quella delle correnti uscenti:
                  <div class="formula-box">∑ I<sub>entranti</sub> = ∑ I<sub>uscenti</sub> &nbsp;&nbsp;⇔&nbsp;&nbsp; ∑ i<sub>k</sub> = 0</div>
                </li>
                <li><strong>LKT (Legge delle Maglie):</strong> lungo ogni percorso chiuso (maglia), la somma algebrica delle tensioni è nulla:
                  <div class="formula-box">∑ v<sub>m</sub> = 0</div>
                </li>
              </ul>
            </div>

            <div class="diagram-box">
              <svg viewBox="0 0 360 155" role="img" aria-label="Nodo con correnti entranti e uscenti secondo LKC">
                <text x="180" y="18" fill="#94a3b8" font-size="11" text-anchor="middle">Legge di Kirchhoff per le Correnti (Nodo N)</text>
                <!-- Branch 1 in -->
                <line x1="45" y1="42" x2="155" y2="82" stroke="#38bdf8" stroke-width="2.2"/>
                <polygon points="108,65 98,60 101,69" fill="#38bdf8"/>
                <text x="72" y="45" fill="#38bdf8" font-size="11" font-weight="bold">I₁ (entra)</text>
                <!-- Branch 3 in -->
                <line x1="65" y1="128" x2="155" y2="82" stroke="#38bdf8" stroke-width="2.2"/>
                <polygon points="115,103 105,104 109,112" fill="#38bdf8"/>
                <text x="72" y="144" fill="#38bdf8" font-size="11" font-weight="bold">I₃ (entra)</text>
                <!-- Branch 2 out -->
                <line x1="155" y1="82" x2="295" y2="48" stroke="#10b981" stroke-width="2.2"/>
                <polygon points="240,61 230,59 232,68" fill="#10b981"/>
                <text x="255" y="40" fill="#34d399" font-size="11" font-weight="bold">I₂ (esce)</text>
                <!-- Branch 4 out -->
                <line x1="155" y1="82" x2="295" y2="122" stroke="#fbbf24" stroke-width="2.2"/>
                <polygon points="242,107 234,100 231,109" fill="#fbbf24"/>
                <text x="255" y="140" fill="#fbbf24" font-size="11" font-weight="bold">I₄</text>
                <!-- Node dot -->
                <circle cx="155" cy="82" r="7" fill="#f8fafc" stroke="#0284c7" stroke-width="3"/>
                <text x="167" y="76" fill="#f8fafc" font-size="12" font-weight="bold">N</text>
              </svg>
              <div class="diagram-caption">In un nodo: I₁ + I₃ = I₂ + I₄</div>
            </div>
          </div>

          <div class="exercise-grid">
            <div class="ex-card">
              <span class="ex-tag solved">Esercizio svolto</span>
              <p class="ex-prompt">In un nodo: <strong>I₁ = 3,2 A</strong> entra, <strong>I₂ = 1,4 A</strong> esce, <strong>I₃ = 0,9 A</strong> entra. Determina valore e verso di <strong>I₄</strong>.</p>
              <button class="btn" onclick="toggleSol(this)">Mostra svolgimento</button>
              <div class="solution-panel">
                Ipotizzando <code>I₄</code> uscente: <code>3,2 + 0,9 = 1,4 + I₄</code> → <code>4,1 = 1,4 + I₄</code> → <code>I₄ = <strong>2,7 A (uscente)</strong></code>.
              </div>
            </div>

            <div class="ex-card">
              <span class="ex-tag verify">Esercizio di verifica</span>
              <p class="ex-prompt">In una maglia con generatore <strong>E = 20 V</strong> e due resistori in serie, su R₁ cade <strong>V₁ = 7,5 V</strong>. Trova <strong>V₂</strong> con la LKT.</p>
              <button class="btn" onclick="toggleSol(this)">Controlla risultato</button>
              <div class="solution-panel">
                Per LKT: <code>E − V₁ − V₂ = 0</code> → <code>V₂ = 20 − 7,5 = <strong>12,5 V</strong></code>.
              </div>
            </div>
          </div>
        </article>

        <!-- PARTE 5 -->
        <article class="card" id="part-5">
          <div class="sec-header">
            <div>
              <div class="sec-num">PARTE 05 / 07</div>
              <h2 class="sec-title">Codice dei Colori delle Resistenze (4 Bande)</h2>
            </div>
            <button class="btn" onclick="toggleComplete(5)" id="btn-complete-5">Segna come studiata</button>
          </div>

          <p>Sui resistori assiali a 4 bande (leggendo da sinistra, con la banda di tolleranza — oro o argento — a destra): <strong>1ª banda</strong> = 1ª cifra, <strong>2ª banda</strong> = 2ª cifra, <strong>3ª banda</strong> = moltiplicatore (×10ⁿ), <strong>4ª banda</strong> = tolleranza.</p>

          <div class="resistor-widget">
            <strong style="color:var(--accent);">Decodificatore Interattivo Resistore a 4 Bande</strong>
            <div class="diagram-box" style="margin-top:0.65rem;">
              <svg id="resistorSvg" viewBox="0 0 380 95" role="img" aria-label="Rappresentazione grafica di un resistore a 4 bande colorate">
                <!-- Leads -->
                <line x1="15" y1="48" x2="85" y2="48" stroke="#94a3b8" stroke-width="5"/>
                <line x1="295" y1="48" x2="365" y2="48" stroke="#94a3b8" stroke-width="5"/>
                <!-- Body -->
                <rect x="85" y="22" width="210" height="52" rx="14" fill="#e2d5b5" stroke="#475569" stroke-width="2"/>
                <!-- 4 bands -->
                <rect id="band1Rect" x="115" y="23" width="14" height="50" fill="#eab308"/>
                <rect id="band2Rect" x="145" y="23" width="14" height="50" fill="#8b5cf6"/>
                <rect id="band3Rect" x="175" y="23" width="14" height="50" fill="#ef4444"/>
                <rect id="band4Rect" x="252" y="23" width="14" height="50" fill="#d4af37"/>
              </svg>
            </div>

            <div class="band-selects">
              <div class="field-group">
                <label for="b1Select">1ª Banda (Cifra 1)</label>
                <select id="b1Select" onchange="updateResistorWidget()"></select>
              </div>
              <div class="field-group">
                <label for="b2Select">2ª Banda (Cifra 2)</label>
                <select id="b2Select" onchange="updateResistorWidget()"></select>
              </div>
              <div class="field-group">
                <label for="b3Select">3ª Banda (Moltiplicatore)</label>
                <select id="b3Select" onchange="updateResistorWidget()"></select>
              </div>
              <div class="field-group">
                <label for="b4Select">4ª Banda (Tolleranza)</label>
                <select id="b4Select" onchange="updateResistorWidget()"></select>
              </div>
            </div>

            <div class="resistor-readout" id="resistorReadout"></div>
          </div>

          <div class="exercise-grid">
            <div class="ex-card">
              <span class="ex-tag solved">Esercizio svolto</span>
              <p class="ex-prompt">Decodifica <strong>Giallo – Viola – Rosso – Oro</strong> (valore nominale e intervallo di tolleranza).</p>
              <button class="btn" onclick="toggleSol(this)">Mostra svolgimento</button>
              <div class="solution-panel">
                Giallo (4), Viola (7), Rosso (×100 Ω) → <code>R<sub>nom</sub> = 47 × 100 = 4 700 Ω = <strong>4,7 kΩ</strong></code>.<br/>
                Oro (±5%): <code>±235 Ω</code> → intervallo <code><strong>4 465 Ω ÷ 4 935 Ω</strong></code>.
              </div>
            </div>

            <div class="ex-card">
              <span class="ex-tag verify">Esercizio di verifica</span>
              <p class="ex-prompt">Indica i colori delle 4 bande per un resistore da <strong>22 kΩ ± 5%</strong> e calcola valore minimo e massimo.</p>
              <button class="btn" onclick="toggleSol(this)">Controlla risultato</button>
              <div class="solution-panel">
                2 (<strong>Rosso</strong>), 2 (<strong>Rosso</strong>), ×1 kΩ = ×10³ (<strong>Arancione</strong>), ±5% (<strong>Oro</strong>).<br/>
                Tolleranza: <code>±1 100 Ω</code> → intervallo <code><strong>20 900 Ω ÷ 23 100 Ω</strong></code>.
              </div>
            </div>
          </div>
        </article>

        <!-- PARTE 6 -->
        <article class="card" id="part-6">
          <div class="sec-header">
            <div>
              <div class="sec-num">PARTE 06 / 07</div>
              <h2 class="sec-title">Serie e Parallelo dei Resistori</h2>
            </div>
            <button class="btn" onclick="toggleComplete(6)" id="btn-complete-6">Segna come studiata</button>
          </div>

          <div class="two-col">
            <div>
              <p><strong>In serie</strong> (stessa corrente <em>I</em>): la resistenza equivalente è la somma delle resistenze.</p>
              <div class="formula-box">R<sub>eq, serie</sub> = R₁ + R₂ + … + Rₙ &nbsp;&nbsp;|&nbsp;&nbsp; V₁ = V · R₁/(R₁+R₂)</div>
              <p><strong>In parallelo</strong> (stessa tensione <em>V</em>): il reciproco di <em>R<sub>eq</sub></em> è la somma dei reciproci.</p>
              <div class="formula-box">1/R<sub>eq</sub> = 1/R₁ + 1/R₂ + … &nbsp;&nbsp;|&nbsp;&nbsp; R<sub>eq</sub> = (R₁·R₂)/(R₁+R₂)</div>
            </div>

            <div class="diagram-box">
              <svg viewBox="0 0 360 155" role="img" aria-label="Schema resistori in serie e in parallelo">
                <text x="92" y="18" fill="#38bdf8" font-size="11" font-weight="bold" text-anchor="middle">SERIE (stessa I)</text>
                <rect x="25" y="42" width="42" height="20" rx="3" fill="#1e293b" stroke="#38bdf8" stroke-width="2"/>
                <text x="46" y="56" fill="#e2e8f0" font-size="10" text-anchor="middle">R₁</text>
                <line x1="67" y1="52" x2="88" y2="52" stroke="#38bdf8" stroke-width="2"/>
                <rect x="88" y="42" width="42" height="20" rx="3" fill="#1e293b" stroke="#38bdf8" stroke-width="2"/>
                <text x="109" y="56" fill="#e2e8f0" font-size="10" text-anchor="middle">R₂</text>
                <text x="92" y="92" fill="#94a3b8" font-size="10" text-anchor="middle">R_eq = R₁ + R₂</text>

                <line x1="180" y1="14" x2="180" y2="142" stroke="#24334d" stroke-dasharray="4,3"/>

                <text x="270" y="18" fill="#10b981" font-size="11" font-weight="bold" text-anchor="middle">PARALLELO (stessa V)</text>
                <line x1="215" y1="38" x2="325" y2="38" stroke="#10b981" stroke-width="2"/>
                <line x1="215" y1="92" x2="325" y2="92" stroke="#10b981" stroke-width="2"/>
                <rect x="225" y="52" width="32" height="24" rx="3" fill="#1e293b" stroke="#10b981" stroke-width="2"/>
                <text x="241" y="68" fill="#e2e8f0" font-size="10" text-anchor="middle">R₁</text>
                <rect x="282" y="52" width="32" height="24" rx="3" fill="#1e293b" stroke="#10b981" stroke-width="2"/>
                <text x="298" y="68" fill="#e2e8f0" font-size="10" text-anchor="middle">R₂</text>
                <line x1="241" y1="38" x2="241" y2="52" stroke="#10b981" stroke-width="2"/>
                <line x1="241" y1="76" x2="241" y2="92" stroke="#10b981" stroke-width="2"/>
                <line x1="298" y1="38" x2="298" y2="52" stroke="#10b981" stroke-width="2"/>
                <line x1="298" y1="76" x2="298" y2="92" stroke="#10b981" stroke-width="2"/>
                <text x="270" y="116" fill="#94a3b8" font-size="10" text-anchor="middle">R_eq &lt; min(R₁, R₂)</text>
              </svg>
              <div class="diagram-caption">In parallelo la resistenza equivalente è sempre minore della più piccola</div>
            </div>
          </div>

          <div class="exercise-grid">
            <div class="ex-card">
              <span class="ex-tag solved">Esercizio svolto</span>
              <p class="ex-prompt"><strong>R₁ = 60 Ω</strong> e <strong>R₂ = 40 Ω</strong> in <strong>parallelo</strong> con <strong>V = 24 V</strong>. Calcola <strong>R<sub>eq</sub></strong>, corrente totale e correnti nei rami.</p>
              <button class="btn" onclick="toggleSol(this)">Mostra svolgimento</button>
              <div class="solution-panel">
                <code>R<sub>eq</sub> = (60·40)/(60+40) = 2400/100 = <strong>24 Ω</strong></code>.<br/>
                <code>I<sub>tot</sub> = 24 / 24 = <strong>1 A</strong></code>.<br/>
                <code>I₁ = 1 · 40/100 = <strong>0,4 A</strong></code>; <code>I₂ = 1 · 60/100 = <strong>0,6 A</strong></code>.
              </div>
            </div>

            <div class="ex-card">
              <span class="ex-tag verify">Esercizio di verifica</span>
              <p class="ex-prompt">Tre resistori <strong>R₁ = 100 Ω</strong>, <strong>R₂ = 200 Ω</strong>, <strong>R₃ = 300 Ω</strong> in <strong>serie</strong> con <strong>V = 12 V</strong>. Trova <strong>R<sub>eq</sub></strong>, <strong>I</strong> e tensione su <strong>R₃</strong>.</p>
              <button class="btn" onclick="toggleSol(this)">Controlla risultato</button>
              <div class="solution-panel">
                <code>R<sub>eq</sub> = 100 + 200 + 300 = <strong>600 Ω</strong></code>.<br/>
                <code>I = 12 / 600 = <strong>0,02 A (20 mA)</strong></code>; <code>V₃ = 300 · 0,02 = <strong>6 V</strong></code>.
              </div>
            </div>
          </div>
        </article>

        <!-- PARTE 7 -->
        <article class="card" id="part-7">
          <div class="sec-header">
            <div>
              <div class="sec-num">PARTE 07 / 07</div>
              <h2 class="sec-title">Potenza Elettrica ed Effetto Joule</h2>
            </div>
            <button class="btn" onclick="toggleComplete(7)" id="btn-complete-7">Segna come studiata</button>
          </div>

          <p>La potenza elettrica <strong>P</strong> (in watt, <strong>W</strong>) è l'energia trasformata nell'unità di tempo (<code>P = W / t</code>). Su un resistore si trasforma interamente in calore (<strong>effetto Joule</strong>):</p>
          <div class="formula-box">P = V · I = R · I² = V² / R &nbsp;&nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;&nbsp; Energia: W = P · t &nbsp;[in Joule, J]</div>
          <div class="callout callout-warn">
            <strong>Attenzione alla potenza nominale:</strong> non superare mai la potenza massima indicata sul componente (es. 0,25 W o 0,5 W), per evitare surriscaldamento o danneggiamento.
          </div>

          <div class="exercise-grid">
            <div class="ex-card">
              <span class="ex-tag solved">Esercizio svolto</span>
              <p class="ex-prompt">Resistore da <strong>120 Ω</strong> percorso da <strong>50 mA</strong>. Calcola potenza dissipata ed energia in <strong>10 minuti</strong>.</p>
              <button class="btn" onclick="toggleSol(this)">Mostra svolgimento</button>
              <div class="solution-panel">
                <code>I = 0,05 A</code>, <code>t = 600 s</code>.<br/>
                <code>P = 120 · (0,05)² = 120 · 0,0025 = <strong>0,3 W</strong></code>.<br/>
                <code>W = 0,3 · 600 = <strong>180 J</strong></code>.
              </div>
            </div>

            <div class="ex-card">
              <span class="ex-tag verify">Esercizio di verifica</span>
              <p class="ex-prompt">Un ferro da stiro ha potenza nominale <strong>1 500 W</strong> a <strong>230 V</strong>. Calcola la corrente assorbita e la resistenza equivalente.</p>
              <button class="btn" onclick="toggleSol(this)">Controlla risultato</button>
              <div class="solution-panel">
                <code>I = P / V = 1500 / 230 ≈ <strong>6,52 A</strong></code>.<br/>
                <code>R = V² / P = 230² / 1500 ≈ <strong>35,27 Ω</strong></code>.
              </div>
            </div>
          </div>
        </article>

      </div>
    </div>
  </section>

  <!-- ==================== VISTA 2: SIMULATORI ==================== -->
  <section id="view-simulatori" class="view">
    <div class="hero">
      <div class="hero-kicker">🎛️ Laboratorio Virtuale • Analisi in Tempo Reale</div>
      <h1>Simulatori Interattivi per la 3ª ITIS</h1>
      <p>Sperimenta con la Legge di Ohm, la potenza dissipata e le configurazioni serie/parallelo osservando subito come cambiano grandezze e sicurezza termica.</p>
    </div>

    <div class="sim-grid">
      <!-- Sim 1: Ohm & Power -->
      <div class="card">
        <h2 class="sec-title" style="font-size:1.15rem; margin-bottom:0.85rem;">1. Legge di Ohm e Verifica Potenza Nominale</h2>

        <div class="slider-row">
          <div class="slider-head">
            <span>Tensione applicata (V)</span>
            <span class="slider-val" id="ohmVVal">12.0 V</span>
          </div>
          <input type="range" id="ohmV" min="0" max="24" step="0.5" value="12" oninput="updateOhmSim()"/>
        </div>

        <div class="slider-row">
          <div class="slider-head">
            <span>Resistenza del carico (Ω)</span>
            <span class="slider-val" id="ohmRVal">100 Ω</span>
          </div>
          <input type="range" id="ohmR" min="10" max="1000" step="10" value="100" oninput="updateOhmSim()"/>
        </div>

        <div class="field-group" style="margin-bottom:0.75rem;">
          <label for="ohmPmax">Potenza nominale resistore (P<sub>max</sub>)</label>
          <select id="ohmPmax" onchange="updateOhmSim()">
            <option value="0.25">0,25 W (1/4 W — assiale standard)</option>
            <option value="0.5" selected>0,50 W (1/2 W)</option>
            <option value="1">1,00 W</option>
            <option value="5">5,00 W (corazzato/ceramico)</option>
          </select>
        </div>

        <div class="kpi-strip">
          <div class="kpi">
            <div class="kpi-label">Corrente (I)</div>
            <div class="kpi-val" id="ohmIOut">0.120 A</div>
          </div>
          <div class="kpi">
            <div class="kpi-label">Potenza (P)</div>
            <div class="kpi-val" id="ohmPOut">1.44 W</div>
          </div>
          <div class="kpi">
            <div class="kpi-label">Conduttanza (G)</div>
            <div class="kpi-val" id="ohmGOut">10.0 mS</div>
          </div>
        </div>

        <div id="ohmStatus" class="status-banner status-ok">Condizione operativa sicura</div>
      </div>

      <!-- Sim 2: Series / Parallel -->
      <div class="card">
        <h2 class="sec-title" style="font-size:1.15rem; margin-bottom:0.85rem;">2. Due Resistori: Serie vs Parallelo</h2>

        <div class="field-group" style="margin-bottom:0.85rem;">
          <label for="spMode">Tipo di collegamento</label>
          <select id="spMode" onchange="updateSpSim()">
            <option value="serie">Collegamento in SERIE</option>
            <option value="parallelo">Collegamento in PARALLELO</option>
          </select>
        </div>

        <div class="slider-row">
          <div class="slider-head">
            <span>Tensione sorgente (V)</span>
            <span class="slider-val" id="spVVal">24.0 V</span>
          </div>
          <input type="range" id="spV" min="1" max="36" step="1" value="24" oninput="updateSpSim()"/>
        </div>

        <div class="slider-row">
          <div class="slider-head">
            <span>Resistenza R₁ (Ω)</span>
            <span class="slider-val" id="spR1Val">120 Ω</span>
          </div>
          <input type="range" id="spR1" min="20" max="600" step="10" value="120" oninput="updateSpSim()"/>
        </div>

        <div class="slider-row">
          <div class="slider-head">
            <span>Resistenza R₂ (Ω)</span>
            <span class="slider-val" id="spR2Val">240 Ω</span>
          </div>
          <input type="range" id="spR2" min="20" max="600" step="10" value="240" oninput="updateSpSim()"/>
        </div>

        <div class="kpi-strip">
          <div class="kpi">
            <div class="kpi-label">R<sub>eq</sub></div>
            <div class="kpi-val" id="spReqOut">360.0 Ω</div>
          </div>
          <div class="kpi">
            <div class="kpi-label">Corrente Totale</div>
            <div class="kpi-val" id="spItotOut">0.067 A</div>
          </div>
          <div class="kpi">
            <div class="kpi-label">Dettaglio R₁ / R₂</div>
            <div class="kpi-val" id="spDetailOut" style="font-size:0.86rem;">8V / 16V</div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ==================== VISTA 3: LABORATORIO ==================== -->
  <section id="view-laboratorio" class="view">
    <div class="hero">
      <div class="hero-kicker">🔬 Sicurezza e Misure al Banco</div>
      <h1>Esperienze di Laboratorio in Corrente Continua</h1>
      <p>Prima di alimentare qualunque circuito: controlla portata e boccole del multimetro (mai l'amperometro in parallelo a una tensione!) e fai verificare il cablaggio al docente.</p>
    </div>

    <div class="sim-grid">
      <div class="card">
        <span class="ex-tag solved">Esperienza 01</span>
        <h2 class="sec-title" style="font-size:1.15rem;">Caratteristica V–I e Verifica della Legge di Ohm</h2>
        <ol class="lab-step">
          <li>Decodifica un resistore (es. 1 kΩ, 0,5 W) dal codice colore e misuralo con l'ohmetro a circuito aperto.</li>
          <li>Monta l'alimentatore DC regolabile (0–15 V), l'amperometro in serie e il voltmetro in parallelo al resistore.</li>
          <li>Rileva almeno 7 coppie (V, I) aumentando gradualmente la tensione; traccia il grafico e ricava R dalla pendenza.</li>
        </ol>
      </div>

      <div class="card">
        <span class="ex-tag solved">Esperienza 02</span>
        <h2 class="sec-title" style="font-size:1.15rem;">Bilancio ai Nodi (LKC) e lungo le Maglie (LKT)</h2>
        <ol class="lab-step">
          <li>Realizza su breadboard una rete resistiva con almeno un nodo e due maglie.</li>
          <li>Assegna sullo schema i versi di riferimento di correnti e tensioni prima di accendere l'alimentatore.</li>
          <li>Misura i valori reali e verifica che la somma delle correnti entranti eguagli quelle uscenti e che ∑v = 0 sulle maglie.</li>
        </ol>
      </div>

      <div class="card">
        <span class="ex-tag solved">Esperienza 03</span>
        <h2 class="sec-title" style="font-size:1.15rem;">Serie, Parallelo e Partitori</h2>
        <ol class="lab-step">
          <li>Collega due resistori prima in serie e poi in parallelo, misurando la resistenza equivalente.</li>
          <li>In serie verifica il rapporto tra tensioni parziali e resistenze; in parallelo verifica la ripartizione delle correnti.</li>
        </ol>
      </div>

      <div class="card">
        <span class="ex-tag solved">Esperienza 04</span>
        <h2 class="sec-title" style="font-size:1.15rem;">Caratteristica Esterna di un Generatore Reale</h2>
        <ol class="lab-step">
          <li>Misura la tensione a vuoto E₀ ai morsetti dell'alimentatore (con limite di corrente impostato in sicurezza).</li>
          <li>Inserisci un carico resistivo variabile, registra V e I per più punti e stima la resistenza interna R<sub>i</sub>.</li>
        </ol>
      </div>
    </div>
  </section>

  <!-- ==================== VISTA 4: VERIFICA ==================== -->
  <section id="view-verifica" class="view">
    <div class="hero">
      <div class="hero-kicker">📝 Autovalutazione Guidata</div>
      <h1>Test Interattivo sulle Leggi del Regime in Continua</h1>
      <p>Rispondi ai quesiti di autovalutazione e clicca su <strong>Correggi Test</strong> per ricevere punteggio, voto indicativo e spiegazione di ogni risposta.</p>
    </div>

    <div class="card" id="quizContainer"></div>

    <div style="display:flex; gap:0.75rem; flex-wrap:wrap; align-items:center;">
      <button class="btn btn-primary" onclick="gradeQuiz()">Correggi Test</button>
      <button class="btn" onclick="resetQuiz()">Azzera risposte</button>
      <div id="quizScoreBanner" class="status-banner" style="display:none; margin-top:0;"></div>
    </div>
  </section>

</main>

<footer>
  Dispensa interattiva di Elettrotecnica • Classe Terza ITIS • Regime Stazionario in Corrente Continua
</footer>

<script>
  // --- Navigation & State ---
  const partsMeta = [
    { id: 1, title: "1. Attivi e Passivi" },
    { id: 2, title: "2. Convenzioni" },
    { id: 3, title: "3. Leggi di Ohm" },
    { id: 4, title: "4. Leggi di Kirchhoff" },
    { id: 5, title: "5. Codice Colori" },
    { id: 6, title: "6. Serie e Parallelo" },
    { id: 7, title: "7. Potenza Elettrica" }
  ];

  const completedSet = new Set();

  function initNav() {
    const pills = document.getElementById("quickJumpPills");
    const side = document.getElementById("sidebarLinks");

    partsMeta.forEach((p, idx) => {
      const pill = document.createElement("button");
      pill.className = "pill-btn" + (idx === 0 ? " active" : "");
      pill.textContent = p.title;
      pill.onclick = () => jumpToPart(p.id);
      pills.appendChild(pill);

      const link = document.createElement("button");
      link.className = "side-link" + (idx === 0 ? " active" : "");
      link.id = "side-link-" + p.id;
      link.innerHTML = `<span>${p.title}</span><span class="done-dot"></span>`;
      link.onclick = () => jumpToPart(p.id);
      side.appendChild(link);
    });

    document.querySelectorAll(".nav-tab").forEach(tab => {
      tab.addEventListener("click", () => {
        document.querySelectorAll(".nav-tab").forEach(t => t.classList.remove("active"));
        tab.classList.add("active");
        const target = tab.dataset.view;
        document.querySelectorAll(".view").forEach(v => v.classList.remove("active"));
        document.getElementById("view-" + target).classList.add("active");
        window.scrollTo({ top: 0, behavior: "smooth" });
      });
    });
  }

  function jumpToPart(id) {
    document.querySelectorAll(".side-link").forEach(el => el.classList.remove("active"));
    document.querySelectorAll(".pill-btn").forEach(el => el.classList.remove("active"));
    const sideEl = document.getElementById("side-link-" + id);
    if (sideEl) sideEl.classList.add("active");
    const pills = document.querySelectorAll(".pill-btn");
    if (pills[id - 1]) pills[id - 1].classList.add("active");

    const targetCard = document.getElementById("part-" + id);
    if (targetCard) {
      const y = targetCard.getBoundingClientRect().top + window.scrollY - 82;
      window.scrollTo({ top: y, behavior: "smooth" });
    }
  }

  function toggleComplete(id) {
    const btn = document.getElementById("btn-complete-" + id);
    const side = document.getElementById("side-link-" + id);
    if (completedSet.has(id)) {
      completedSet.delete(id);
      btn.classList.remove("btn-success");
      btn.textContent = "Segna come studiata";
      side.classList.remove("completed");
    } else {
      completedSet.add(id);
      btn.classList.add("btn-success");
      btn.textContent = "✓ Studiata";
      side.classList.add("completed");
    }
    const count = completedSet.size;
    document.getElementById("progressText").textContent = `${count}/7`;
    document.getElementById("progressBar").style.width = `${(count / 7) * 100}%`;
  }

  function toggleSol(btn) {
    const panel = btn.nextElementSibling;
    const isOpen = panel.classList.toggle("open");
    btn.textContent = isOpen ? "Nascondi soluzione" : "Mostra soluzione";
  }

  // --- Resistor Color Code Widget ---
  const digitColors = [
    { name: "Nero (0)", val: 0, hex: "#1e293b" },
    { name: "Marrone (1)", val: 1, hex: "#78350f" },
    { name: "Rosso (2)", val: 2, hex: "#dc2626" },
    { name: "Arancione (3)", val: 3, hex: "#ea580c" },
    { name: "Giallo (4)", val: 4, hex: "#eab308" },
    { name: "Verde (5)", val: 5, hex: "#16a34a" },
    { name: "Blu (6)", val: 6, hex: "#2563eb" },
    { name: "Viola (7)", val: 7, hex: "#7c3aed" },
    { name: "Grigio (8)", val: 8, hex: "#64748b" },
    { name: "Bianco (9)", val: 9, hex: "#f8fafc" }
  ];

  const multColors = [
    { name: "Nero (×1 Ω)", mult: 1, hex: "#1e293b" },
    { name: "Marrone (×10 Ω)", mult: 10, hex: "#78350f" },
    { name: "Rosso (×100 Ω)", mult: 100, hex: "#dc2626" },
    { name: "Arancione (×1 kΩ)", mult: 1000, hex: "#ea580c" },
    { name: "Giallo (×10 kΩ)", mult: 10000, hex: "#eab308" },
    { name: "Verde (×100 kΩ)", mult: 100000, hex: "#16a34a" },
    { name: "Blu (×1 MΩ)", mult: 1000000, hex: "#2563eb" },
    { name: "Oro (×0,1 Ω)", mult: 0.1, hex: "#d4af37" },
    { name: "Argento (×0,01 Ω)", mult: 0.01, hex: "#cbd5e1" }
  ];

  const tolColors = [
    { name: "Oro (±5%)", tol: 0.05, hex: "#d4af37" },
    { name: "Argento (±10%)", tol: 0.10, hex: "#cbd5e1" },
    { name: "Marrone (±1%)", tol: 0.01, hex: "#78350f" },
    { name: "Rosso (±2%)", tol: 0.02, hex: "#dc2626" }
  ];

  function formatOhm(val) {
    if (val >= 1e6) return `${(val / 1e6).toLocaleString("it-IT", { maximumFractionDigits: 3 })} MΩ`;
    if (val >= 1e3) return `${(val / 1e3).toLocaleString("it-IT", { maximumFractionDigits: 3 })} kΩ`;
    return `${val.toLocaleString("it-IT", { maximumFractionDigits: 2 })} Ω`;
  }

  function initResistorWidget() {
    const b1 = document.getElementById("b1Select");
    const b2 = document.getElementById("b2Select");
    const b3 = document.getElementById("b3Select");
    const b4 = document.getElementById("b4Select");

    digitColors.forEach((c, idx) => {
      b1.add(new Option(c.name, idx));
      b2.add(new Option(c.name, idx));
    });
    multColors.forEach((c, idx) => b3.add(new Option(c.name, idx)));
    tolColors.forEach((c, idx) => b4.add(new Option(c.name, idx)));

    // Default: Giallo (4), Viola (7), Rosso (2 -> x100), Oro (0 -> +-5%)
    b1.value = 4;
    b2.value = 7;
    b3.value = 2;
    b4.value = 0;

    updateResistorWidget();
  }

  function updateResistorWidget() {
    const c1 = digitColors[Number(document.getElementById("b1Select").value)];
    const c2 = digitColors[Number(document.getElementById("b2Select").value)];
    const c3 = multColors[Number(document.getElementById("b3Select").value)];
    const c4 = tolColors[Number(document.getElementById("b4Select").value)];

    document.getElementById("band1Rect").setAttribute("fill", c1.hex);
    document.getElementById("band2Rect").setAttribute("fill", c2.hex);
    document.getElementById("band3Rect").setAttribute("fill", c3.hex);
    document.getElementById("band4Rect").setAttribute("fill", c4.hex);

    const nom = (c1.val * 10 + c2.val) * c3.mult;
    const minVal = nom * (1 - c4.tol);
    const maxVal = nom * (1 + c4.tol);

    document.getElementById("resistorReadout").innerHTML =
      `Nominale: <strong>${formatOhm(nom)}</strong> (${(c4.tol * 100).toFixed(0)}%) &nbsp;|&nbsp; ` +
      `Intervallo: <strong>${formatOhm(minVal)}</strong> ÷ <strong>${formatOhm(maxVal)}</strong>`;
  }

  // --- Simulators ---
  function updateOhmSim() {
    const v = Number(document.getElementById("ohmV").value);
    const r = Number(document.getElementById("ohmR").value);
    const pmax = Number(document.getElementById("ohmPmax").value);

    const i = v / r;
    const p = v * i;
    const gMs = (1 / r) * 1000;

    document.getElementById("ohmVVal").textContent = `${v.toFixed(1)} V`;
    document.getElementById("ohmRVal").textContent = `${r} Ω`;
    document.getElementById("ohmIOut").textContent = `${i.toFixed(3)} A`;
    document.getElementById("ohmPOut").textContent = `${p.toFixed(2)} W`;
    document.getElementById("ohmGOut").textContent = `${gMs.toFixed(1)} mS`;

    const banner = document.getElementById("ohmStatus");
    if (p > pmax) {
      banner.className = "status-banner status-warn";
      banner.textContent = `⚠ Sovraccarico termico: P = ${p.toFixed(2)} W supera P_max = ${pmax.toFixed(2)} W!`;
    } else {
      banner.className = "status-banner status-ok";
      banner.textContent = `✓ Sicuro: P = ${p.toFixed(2)} W entro il limite nominale di ${pmax.toFixed(2)} W.`;
    }
  }

  function updateSpSim() {
    const mode = document.getElementById("spMode").value;
    const v = Number(document.getElementById("spV").value);
    const r1 = Number(document.getElementById("spR1").value);
    const r2 = Number(document.getElementById("spR2").value);

    document.getElementById("spVVal").textContent = `${v.toFixed(1)} V`;
    document.getElementById("spR1Val").textContent = `${r1} Ω`;
    document.getElementById("spR2Val").textContent = `${r2} Ω`;

    if (mode === "serie") {
      const req = r1 + r2;
      const itot = v / req;
      const v1 = v * (r1 / req);
      const v2 = v * (r2 / req);
      document.getElementById("spReqOut").textContent = `${req.toFixed(1)} Ω`;
      document.getElementById("spItotOut").textContent = `${itot.toFixed(3)} A`;
      document.getElementById("spDetailOut").textContent = `${v1.toFixed(1)}V / ${v2.toFixed(1)}V`;
    } else {
      const req = (r1 * r2) / (r1 + r2);
      const itot = v / req;
      const i1 = v / r1;
      const i2 = v / r2;
      document.getElementById("spReqOut").textContent = `${req.toFixed(1)} Ω`;
      document.getElementById("spItotOut").textContent = `${itot.toFixed(3)} A`;
      document.getElementById("spDetailOut").textContent = `${i1.toFixed(2)}A / ${i2.toFixed(2)}A`;
    }
  }

  // --- Quiz ---
  const quizData = [
    {
      q: "1. In un generatore reale di tensione con f.e.m. E = 15 V e resistenza interna Rᵢ = 1 Ω, se scorre I = 3 A in convenzione del generatore, qual è la tensione ai morsetti?",
      opts: ["18 V", "12 V", "5 V", "15 V"],
      ans: 1,
      exp: "V = E − Rᵢ·I = 15 − 1·3 = 12 V."
    },
    {
      q: "2. Adottando la convenzione dell'utilizzatore, un bipolo presenta p = v·i = −8 W. Cosa significa?",
      opts: [
        "Il bipolo assorbe 8 W sotto forma di calore",
        "Il bipolo eroga 8 W (si comporta da generatore)",
        "Il bipolo è in cortocircuito",
        "La corrente è nulla"
      ],
      ans: 1,
      exp: "In convenzione dell'utilizzatore, p < 0 indica erogazione di potenza."
    },
    {
      q: "3. Se raddoppia la lunghezza l di un conduttore (a parità di materiale e sezione S), cosa accade alla sua resistenza R?",
      opts: ["Dimezza", "Rimane invariata", "Raddoppia", "Quadruplica"],
      ans: 2,
      exp: "Dalla 2ª legge di Ohm R = ρ·l/S, R è direttamente proporzionale a l."
    },
    {
      q: "4. In un nodo entrano 2,5 A e 1,5 A; esce una corrente di 1,2 A. Quanto vale la corrente uscente mancante?",
      opts: ["2,8 A", "5,2 A", "1,0 A", "4,0 A"],
      ans: 0,
      exp: "Per la LKC: (2,5 + 1,5) = 1,2 + I_x → I_x = 4,0 − 1,2 = 2,8 A."
    },
    {
      q: "5. Quale valore nominale corrisponde alle bande Rosso – Nero – Arancione – Oro?",
      opts: ["200 Ω ± 5%", "2,0 kΩ ± 5%", "20 kΩ ± 5%", "22 kΩ ± 5%"],
      ans: 2,
      exp: "Rosso (2), Nero (0), Arancione (×1 000 Ω) → 20 × 1 000 = 20 kΩ ± 5%."
    },
    {
      q: "6. Due resistori uguali da 100 Ω in parallelo equivalgono a:",
      opts: ["200 Ω", "100 Ω", "50 Ω", "25 Ω"],
      ans: 2,
      exp: "Due resistori uguali R in parallelo danno R/2 = 100 / 2 = 50 Ω."
    }
  ];

  function renderQuiz() {
    const box = document.getElementById("quizContainer");
    box.innerHTML = "";
    quizData.forEach((item, idx) => {
      const div = document.createElement("div");
      div.className = "quiz-q";
      let optsHtml = item.opts.map((opt, oIdx) => `
        <label class="opt-label">
          <input type="radio" name="q${idx}" value="${oIdx}"/>
          <span>${opt}</span>
        </label>
      `).join("");

      div.innerHTML = `
        <div style="font-weight:700; font-size:0.95rem;">${item.q}</div>
        <div class="quiz-options">${optsHtml}</div>
        <div class="feedback-box" id="fb-${idx}"></div>
      `;
      box.appendChild(div);
    });
  }

  function gradeQuiz() {
    let score = 0;
    quizData.forEach((item, idx) => {
      const selected = document.querySelector(`input[name="q${idx}"]:checked`);
      const fb = document.getElementById("fb-" + idx);
      fb.classList.add("show");
      fb.classList.remove("correct", "wrong");

      if (selected && Number(selected.value) === item.ans) {
        score++;
        fb.classList.add("correct");
        fb.innerHTML = `<strong>Corretto!</strong> ${item.exp}`;
      } else {
        fb.classList.add("wrong");
        fb.innerHTML = `<strong>Non corretto.</strong> Risposta esatta: <em>${item.opts[item.ans]}</em>. ${item.exp}`;
      }
    });

    const banner = document.getElementById("quizScoreBanner");
    const voto10 = ((score / quizData.length) * 10).toFixed(1);
    banner.style.display = "block";
    banner.className = "status-banner " + (score >= 4 ? "status-ok" : "status-warn");
    banner.textContent = `Punteggio: ${score}/${quizData.length} — Valutazione indicativa: ${voto10}/10`;
  }

  function resetQuiz() {
    document.querySelectorAll('#quizContainer input[type="radio"]').forEach(r => r.checked = false);
    document.querySelectorAll(".feedback-box").forEach(fb => {
      fb.className = "feedback-box";
      fb.innerHTML = "";
    });
    document.getElementById("quizScoreBanner").style.display = "none";
  }

  // Boot
  initNav();
  initResistorWidget();
  updateOhmSim();
  updateSpSim();
  renderQuiz();
</script>
</body>
</html>
"""

with open("RegimeinContinua.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("Salvato RegimeinContinua.html correttamente.")