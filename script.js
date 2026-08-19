/* ════════════════════════════════════════════════════════════════════════
   PGM Advogados — script.js
   1) Grade cinética do hero (adaptação vanilla do componente KineticGrid)
   2) Menu mobile
   ════════════════════════════════════════════════════════════════════════ */

(function () {
  "use strict";

  /* ── 1. Grade cinética ─────────────────────────────────────────────── */

  const canvas = document.getElementById("kineticGrid");
  const hero = document.getElementById("inicio");
  if (!canvas || !hero) { initMenu(); initTabs(); return; }

  const CELL_SIZE = 58;
  const INFLUENCE_RADIUS = 240;
  const MAX_WARP = 16;
  const DOT_SPACING = 30;
  const LERP_SPEED = 0.08;
  const IDLE_DELAY = 4000; // ms sem mouse → movimento autônomo

  const LINE_BASE = { r: 255, g: 255, b: 255, a: 0.07 };
  const NODE_BASE_RADIUS = 1.5;
  const NODE_ACTIVE_RADIUS = 3.0;

  const THEME = {
    lineActive: { r: 196, g: 110, b: 135, a: 0.75 },
    nodeActive: { r: 214, g: 150, b: 170, a: 1.0 },
    glow: "196,110,135",
    ripple: "196,110,135",
  };

  const ctx = canvas.getContext("2d");
  const mouse = { x: -9999, y: -9999 };
  const target = { x: -9999, y: -9999 };
  const ripples = [];
  const size = { w: 0, h: 0 };
  let lastMove = 0;
  let idle = true;
  let rafId = 0;

  const lerpN = (a, b, t) => a + (b - a) * t;

  function lerpColor(base, active, t) {
    const r = Math.round(lerpN(base.r, active.r, t));
    const g = Math.round(lerpN(base.g, active.g, t));
    const b = Math.round(lerpN(base.b, active.b, t));
    return "rgba(" + r + "," + g + "," + b + "," + lerpN(base.a, active.a, t).toFixed(3) + ")";
  }

  function getWarpedPoint(gx, gy, col, row, cols, rows) {
    const edgeMargin = 1.5;
    const colPin = Math.min(col / edgeMargin, (cols - 1 - col) / edgeMargin, 1);
    const rowPin = Math.min(row / edgeMargin, (rows - 1 - row) / edgeMargin, 1);
    const pinFactor = colPin * colPin * rowPin * rowPin;

    const dx = gx - mouse.x;
    const dy = gy - mouse.y;
    const dist = Math.hypot(dx, dy);
    const proximity = Math.max(0, 1 - dist / INFLUENCE_RADIUS) * pinFactor;

    let rx = 0, ry = 0;
    for (const r of ripples) {
      const rdist = Math.hypot(gx - r.x, gy - r.y);
      const waveWidth = 55;
      const diff = rdist - r.radius;
      if (Math.abs(diff) < waveWidth) {
        const strength = (1 - Math.abs(diff) / waveWidth) * r.opacity * 14 * pinFactor;
        const angle = Math.atan2(gy - r.y, gx - r.x);
        const sign = diff < 0 ? -1 : 1;
        rx += Math.cos(angle) * strength * sign * -1;
        ry += Math.sin(angle) * strength * sign * -1;
      }
    }

    if (dist < INFLUENCE_RADIUS && dist > 0 && pinFactor > 0) {
      const t = dist / INFLUENCE_RADIUS;
      const eased = t < 0.01 ? 0 : (1 - t) * (1 - t) * Math.min(1, dist / 60);
      const warpAmt = eased * MAX_WARP * pinFactor;
      const angle = Math.atan2(dy, dx);
      return {
        x: gx - Math.cos(angle) * warpAmt + rx,
        y: gy - Math.sin(angle) * warpAmt + ry,
        proximity: proximity,
      };
    }
    return { x: gx + rx, y: gy + ry, proximity: proximity };
  }

  function draw(now) {
    const W = size.w, H = size.h;
    ctx.clearRect(0, 0, W, H);

    // Textura de pontos estáticos
    ctx.fillStyle = "rgba(255,255,255,0.04)";
    for (let x = DOT_SPACING / 2; x < W; x += DOT_SPACING) {
      for (let y = DOT_SPACING / 2; y < H; y += DOT_SPACING) {
        ctx.beginPath();
        ctx.arc(x, y, 0.7, 0, Math.PI * 2);
        ctx.fill();
      }
    }

    // Atualiza ondas de clique
    for (let i = ripples.length - 1; i >= 0; i--) {
      const age = (now - ripples[i].born) / 1000;
      ripples[i].radius = Math.max(0, age * 340);
      ripples[i].opacity = Math.max(0, 1 - age * 1.2);
      if (ripples[i].opacity <= 0) ripples.splice(i, 1);
    }

    // Malha deformada
    const cols = Math.max(2, Math.ceil(W / CELL_SIZE)) + 1;
    const rows = Math.max(2, Math.ceil(H / CELL_SIZE)) + 1;
    const cellW = W / (cols - 1);
    const cellH = H / (rows - 1);

    const pts = [];
    for (let row = 0; row < rows; row++) {
      pts[row] = [];
      for (let col = 0; col < cols; col++) {
        pts[row][col] = getWarpedPoint(col * cellW, row * cellH, col, row, cols, rows);
      }
    }

    // Linhas
    function drawSeg(p1, p2) {
      const avg = (p1.proximity + p2.proximity) / 2;
      const t = avg * avg * (3 - 2 * avg);
      ctx.beginPath();
      ctx.moveTo(p1.x, p1.y);
      ctx.lineTo(p2.x, p2.y);
      ctx.strokeStyle = lerpColor(LINE_BASE, THEME.lineActive, t);
      ctx.lineWidth = lerpN(0.7, 1.4, t);
      ctx.stroke();
    }

    for (let row = 0; row < rows; row++)
      for (let col = 0; col < cols - 1; col++)
        drawSeg(pts[row][col], pts[row][col + 1]);
    for (let col = 0; col < cols; col++)
      for (let row = 0; row < rows - 1; row++)
        drawSeg(pts[row][col], pts[row + 1][col]);

    // Nós
    for (let row = 0; row < rows; row++) {
      for (let col = 0; col < cols; col++) {
        const p = pts[row][col];
        const t = p.proximity * p.proximity * (3 - 2 * p.proximity);
        const r = lerpN(NODE_BASE_RADIUS, NODE_ACTIVE_RADIUS, t);

        if (t > 0.3) {
          const glowR = r + lerpN(0, 6, (t - 0.3) / 0.7);
          const grd = ctx.createRadialGradient(p.x, p.y, r * 0.5, p.x, p.y, glowR);
          grd.addColorStop(0, "rgba(" + THEME.glow + "," + (t * 0.3).toFixed(3) + ")");
          grd.addColorStop(1, "rgba(" + THEME.glow + ",0)");
          ctx.beginPath();
          ctx.arc(p.x, p.y, glowR, 0, Math.PI * 2);
          ctx.fillStyle = grd;
          ctx.fill();
        }

        ctx.beginPath();
        ctx.arc(p.x, p.y, r, 0, Math.PI * 2);
        ctx.fillStyle = lerpColor({ r: 255, g: 255, b: 255, a: 0.16 }, THEME.nodeActive, t);
        ctx.fill();
      }
    }

    // Anéis das ondas
    for (const r of ripples) {
      ctx.beginPath();
      ctx.arc(r.x, r.y, Math.max(0, r.radius), 0, Math.PI * 2);
      ctx.strokeStyle = "rgba(" + THEME.ripple + "," + (r.opacity * 0.25).toFixed(3) + ")";
      ctx.lineWidth = 1.4;
      ctx.stroke();
    }
  }

  function animate(now) {
    // Movimento autônomo quando não há cursor (mobile) ou após inatividade
    if (idle || now - lastMove > IDLE_DELAY) {
      const t = now / 1000;
      target.x = size.w * (0.5 + 0.3 * Math.sin(t * 0.29));
      target.y = size.h * (0.5 + 0.24 * Math.sin(t * 0.43 + 1.3));
    }
    mouse.x = lerpN(mouse.x, target.x, LERP_SPEED);
    mouse.y = lerpN(mouse.y, target.y, LERP_SPEED);
    draw(now);
    rafId = requestAnimationFrame(animate);
  }

  function setSize() {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const rect = hero.getBoundingClientRect();
    canvas.width = Math.round(rect.width * dpr);
    canvas.height = Math.round(rect.height * dpr);
    canvas.style.width = rect.width + "px";
    canvas.style.height = rect.height + "px";
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    size.w = rect.width;
    size.h = rect.height;
  }

  setSize();
  if ("ResizeObserver" in window) {
    new ResizeObserver(setSize).observe(hero);
  } else {
    window.addEventListener("resize", setSize);
  }

  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const noHover = window.matchMedia("(hover: none)").matches;

  if (reduced) {
    // Uma única renderização estática, sem loop
    draw(performance.now());
  } else {
    idle = noHover;

    hero.addEventListener("pointermove", function (e) {
      if (e.pointerType !== "mouse") return;
      const rect = hero.getBoundingClientRect();
      target.x = e.clientX - rect.left;
      target.y = e.clientY - rect.top;
      lastMove = performance.now();
      idle = false;
    });

    hero.addEventListener("pointerleave", function () { idle = true; });

    hero.addEventListener("click", function (e) {
      const rect = hero.getBoundingClientRect();
      ripples.push({
        x: e.clientX - rect.left,
        y: e.clientY - rect.top,
        radius: 0,
        opacity: 1,
        born: performance.now(),
      });
    });

    rafId = requestAnimationFrame(animate);
  }

  /* ── 2. Menu mobile ────────────────────────────────────────────────── */

  initMenu();
  initTabs();

  function initMenu() {
    const toggle = document.getElementById("navToggle");
    const menu = document.getElementById("mobileMenu");
    if (!toggle || !menu) return;

    function closeMenu() {
      menu.classList.remove("is-open");
      toggle.setAttribute("aria-expanded", "false");
      toggle.setAttribute("aria-label", "Abrir menu");
    }

    toggle.addEventListener("click", function () {
      const open = menu.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? "Fechar menu" : "Abrir menu");
    });

    // Fecha ao clicar em qualquer link do menu
    menu.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("click", closeMenu);
    });
  }

  /* ── 3. Abas de atuação ────────────────────────────────────────────── */

  function initTabs() {
    const tabs = document.getElementById("atuacaoTabs");
    if (!tabs) return;

    const triggers = Array.prototype.slice.call(tabs.querySelectorAll(".tab-trigger"));
    const panels = Array.prototype.slice.call(tabs.querySelectorAll(".tab-panel"));

    function activate(trigger) {
      const panelId = trigger.getAttribute("data-panel");

      triggers.forEach(function (t) {
        const on = t === trigger;
        t.classList.toggle("is-active", on);
        t.setAttribute("aria-selected", String(on));
        t.setAttribute("tabindex", on ? "0" : "-1");
      });

      panels.forEach(function (p) {
        const on = p.id === panelId;
        p.classList.toggle("is-active", on);
        p.hidden = !on;
      });
    }

    triggers.forEach(function (trigger, i) {
      trigger.addEventListener("click", function () { activate(trigger); });

      // Navegação por teclado (setas ← →)
      trigger.addEventListener("keydown", function (e) {
        let next = null;
        if (e.key === "ArrowRight") next = triggers[(i + 1) % triggers.length];
        else if (e.key === "ArrowLeft") next = triggers[(i - 1 + triggers.length) % triggers.length];
        if (next) { e.preventDefault(); next.focus(); activate(next); }
      });
    });
  }
})();
