/* ════════════════════════════════════════════════════════════════════════
   PGM Advogados — script.js
   1) Grade cinética do hero (só na home)
   2) Menu mobile
   3) Abas de atuação
   4) Triagem "Seu cargo se enquadra?"
   5) Formulário de contato (abre WhatsApp ou e-mail; nada é gravado no site)
   ════════════════════════════════════════════════════════════════════════ */

(function () {
  "use strict";

  var WHATS = "5511988292796";
  var EMAIL = "pgmadvtrabalhista@gmail.com";

  function whatsUrl(texto) {
    return "https://wa.me/" + WHATS + "?text=" + encodeURIComponent(texto);
  }

  initGrid();
  initMenu();
  initTabs();
  initTriagem();
  initContato();

  /* ── 1. Grade cinética ─────────────────────────────────────────────── */

  function initGrid() {
    var canvas = document.getElementById("kineticGrid");
    var hero = document.getElementById("inicio");
    if (!canvas || !hero) return;

    var CELL_SIZE = 58, INFLUENCE_RADIUS = 240, MAX_WARP = 16, DOT_SPACING = 30;
    var LERP_SPEED = 0.08, IDLE_DELAY = 4000;
    var LINE_BASE = { r: 255, g: 255, b: 255, a: 0.07 };
    var NODE_BASE_RADIUS = 1.5, NODE_ACTIVE_RADIUS = 3.0;
    var THEME = {
      lineActive: { r: 196, g: 110, b: 135, a: 0.75 },
      nodeActive: { r: 214, g: 150, b: 170, a: 1.0 },
      glow: "196,110,135",
      ripple: "196,110,135"
    };

    var ctx = canvas.getContext("2d");
    var mouse = { x: -9999, y: -9999 };
    var target = { x: -9999, y: -9999 };
    var ripples = [];
    var size = { w: 0, h: 0 };
    var lastMove = 0, idle = true;

    function lerpN(a, b, t) { return a + (b - a) * t; }
    function lerpColor(base, active, t) {
      return "rgba(" + Math.round(lerpN(base.r, active.r, t)) + "," +
        Math.round(lerpN(base.g, active.g, t)) + "," +
        Math.round(lerpN(base.b, active.b, t)) + "," +
        lerpN(base.a, active.a, t).toFixed(3) + ")";
    }

    function warped(gx, gy, col, row, cols, rows) {
      var edge = 1.5;
      var colPin = Math.min(col / edge, (cols - 1 - col) / edge, 1);
      var rowPin = Math.min(row / edge, (rows - 1 - row) / edge, 1);
      var pin = colPin * colPin * rowPin * rowPin;
      var dx = gx - mouse.x, dy = gy - mouse.y;
      var dist = Math.hypot(dx, dy);
      var proximity = Math.max(0, 1 - dist / INFLUENCE_RADIUS) * pin;
      var rx = 0, ry = 0;
      for (var i = 0; i < ripples.length; i++) {
        var r = ripples[i];
        var rdist = Math.hypot(gx - r.x, gy - r.y);
        var diff = rdist - r.radius;
        if (Math.abs(diff) < 55) {
          var strength = (1 - Math.abs(diff) / 55) * r.opacity * 14 * pin;
          var ang = Math.atan2(gy - r.y, gx - r.x);
          var sign = diff < 0 ? -1 : 1;
          rx -= Math.cos(ang) * strength * sign;
          ry -= Math.sin(ang) * strength * sign;
        }
      }
      if (dist < INFLUENCE_RADIUS && dist > 0 && pin > 0) {
        var t = dist / INFLUENCE_RADIUS;
        var eased = t < 0.01 ? 0 : (1 - t) * (1 - t) * Math.min(1, dist / 60);
        var amt = eased * MAX_WARP * pin;
        var a = Math.atan2(dy, dx);
        return { x: gx - Math.cos(a) * amt + rx, y: gy - Math.sin(a) * amt + ry, p: proximity };
      }
      return { x: gx + rx, y: gy + ry, p: proximity };
    }

    function draw(now) {
      var W = size.w, H = size.h;
      ctx.clearRect(0, 0, W, H);
      ctx.fillStyle = "rgba(255,255,255,0.04)";
      for (var x = DOT_SPACING / 2; x < W; x += DOT_SPACING) {
        for (var y = DOT_SPACING / 2; y < H; y += DOT_SPACING) {
          ctx.beginPath(); ctx.arc(x, y, 0.7, 0, Math.PI * 2); ctx.fill();
        }
      }
      for (var i = ripples.length - 1; i >= 0; i--) {
        var age = (now - ripples[i].born) / 1000;
        ripples[i].radius = Math.max(0, age * 340);
        ripples[i].opacity = Math.max(0, 1 - age * 1.2);
        if (ripples[i].opacity <= 0) ripples.splice(i, 1);
      }
      var cols = Math.max(2, Math.ceil(W / CELL_SIZE)) + 1;
      var rows = Math.max(2, Math.ceil(H / CELL_SIZE)) + 1;
      var cw = W / (cols - 1), ch = H / (rows - 1);
      var pts = [];
      for (var r = 0; r < rows; r++) {
        pts[r] = [];
        for (var c = 0; c < cols; c++) pts[r][c] = warped(c * cw, r * ch, c, r, cols, rows);
      }
      function seg(p1, p2) {
        var avg = (p1.p + p2.p) / 2, t = avg * avg * (3 - 2 * avg);
        ctx.beginPath(); ctx.moveTo(p1.x, p1.y); ctx.lineTo(p2.x, p2.y);
        ctx.strokeStyle = lerpColor(LINE_BASE, THEME.lineActive, t);
        ctx.lineWidth = lerpN(0.7, 1.4, t);
        ctx.stroke();
      }
      for (r = 0; r < rows; r++) for (c = 0; c < cols - 1; c++) seg(pts[r][c], pts[r][c + 1]);
      for (c = 0; c < cols; c++) for (r = 0; r < rows - 1; r++) seg(pts[r][c], pts[r + 1][c]);
      for (r = 0; r < rows; r++) {
        for (c = 0; c < cols; c++) {
          var p = pts[r][c], t = p.p * p.p * (3 - 2 * p.p);
          var rad = lerpN(NODE_BASE_RADIUS, NODE_ACTIVE_RADIUS, t);
          if (t > 0.3) {
            var gr = rad + lerpN(0, 6, (t - 0.3) / 0.7);
            var grd = ctx.createRadialGradient(p.x, p.y, rad * 0.5, p.x, p.y, gr);
            grd.addColorStop(0, "rgba(" + THEME.glow + "," + (t * 0.3).toFixed(3) + ")");
            grd.addColorStop(1, "rgba(" + THEME.glow + ",0)");
            ctx.beginPath(); ctx.arc(p.x, p.y, gr, 0, Math.PI * 2); ctx.fillStyle = grd; ctx.fill();
          }
          ctx.beginPath(); ctx.arc(p.x, p.y, rad, 0, Math.PI * 2);
          ctx.fillStyle = lerpColor({ r: 255, g: 255, b: 255, a: 0.16 }, THEME.nodeActive, t);
          ctx.fill();
        }
      }
      for (i = 0; i < ripples.length; i++) {
        ctx.beginPath(); ctx.arc(ripples[i].x, ripples[i].y, Math.max(0, ripples[i].radius), 0, Math.PI * 2);
        ctx.strokeStyle = "rgba(" + THEME.ripple + "," + (ripples[i].opacity * 0.25).toFixed(3) + ")";
        ctx.lineWidth = 1.4; ctx.stroke();
      }
    }

    function animate(now) {
      if (idle || now - lastMove > IDLE_DELAY) {
        var t = now / 1000;
        target.x = size.w * (0.5 + 0.3 * Math.sin(t * 0.29));
        target.y = size.h * (0.5 + 0.24 * Math.sin(t * 0.43 + 1.3));
      }
      mouse.x = lerpN(mouse.x, target.x, LERP_SPEED);
      mouse.y = lerpN(mouse.y, target.y, LERP_SPEED);
      draw(now);
      requestAnimationFrame(animate);
    }

    function setSize() {
      var dpr = Math.min(window.devicePixelRatio || 1, 2);
      var rect = hero.getBoundingClientRect();
      canvas.width = Math.round(rect.width * dpr);
      canvas.height = Math.round(rect.height * dpr);
      canvas.style.width = rect.width + "px";
      canvas.style.height = rect.height + "px";
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      size.w = rect.width; size.h = rect.height;
    }

    setSize();
    if ("ResizeObserver" in window) new ResizeObserver(setSize).observe(hero);
    else window.addEventListener("resize", setSize);

    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      draw(performance.now());
      return;
    }
    idle = window.matchMedia("(hover: none)").matches;

    hero.addEventListener("pointermove", function (e) {
      if (e.pointerType !== "mouse") return;
      var rect = hero.getBoundingClientRect();
      target.x = e.clientX - rect.left; target.y = e.clientY - rect.top;
      lastMove = performance.now(); idle = false;
    });
    hero.addEventListener("pointerleave", function () { idle = true; });
    hero.addEventListener("click", function (e) {
      var rect = hero.getBoundingClientRect();
      ripples.push({ x: e.clientX - rect.left, y: e.clientY - rect.top, radius: 0, opacity: 1, born: performance.now() });
    });
    requestAnimationFrame(animate);
  }

  /* ── 2. Menu mobile ────────────────────────────────────────────────── */

  function initMenu() {
    var toggle = document.getElementById("navToggle");
    var menu = document.getElementById("mobileMenu");
    if (!toggle || !menu) return;
    function close() {
      menu.classList.remove("is-open");
      toggle.setAttribute("aria-expanded", "false");
      toggle.setAttribute("aria-label", "Abrir menu");
    }
    toggle.addEventListener("click", function () {
      var open = menu.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? "Fechar menu" : "Abrir menu");
    });
    menu.querySelectorAll("a").forEach(function (a) { a.addEventListener("click", close); });
  }

  /* ── 3. Abas de atuação ────────────────────────────────────────────── */

  function initTabs() {
    var tabs = document.getElementById("atuacaoTabs");
    if (!tabs) return;
    var triggers = Array.prototype.slice.call(tabs.querySelectorAll(".tab-trigger"));
    var panels = Array.prototype.slice.call(tabs.querySelectorAll(".tab-panel"));
    function activate(trigger) {
      var id = trigger.getAttribute("data-panel");
      triggers.forEach(function (t) {
        var on = t === trigger;
        t.classList.toggle("is-active", on);
        t.setAttribute("aria-selected", String(on));
        t.setAttribute("tabindex", on ? "0" : "-1");
      });
      panels.forEach(function (p) {
        var on = p.id === id;
        p.classList.toggle("is-active", on);
        p.hidden = !on;
      });
    }
    triggers.forEach(function (trigger, i) {
      trigger.addEventListener("click", function () { activate(trigger); });
      trigger.addEventListener("keydown", function (e) {
        var next = null;
        if (e.key === "ArrowRight") next = triggers[(i + 1) % triggers.length];
        else if (e.key === "ArrowLeft") next = triggers[(i - 1 + triggers.length) % triggers.length];
        if (next) { e.preventDefault(); next.focus(); activate(next); }
      });
    });
  }

  /* ── 4. Triagem ────────────────────────────────────────────────────── */

  function initTriagem() {
    var form = document.getElementById("triagem");
    if (!form) return;
    var resultado = document.getElementById("triagemResultado");
    var enviar = document.getElementById("triagemEnviar");
    var erro = document.getElementById("triagemErro");

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var cargo = form.querySelector("[name=cargo]").value;
      var perguntas = form.querySelectorAll("fieldset[data-pergunta]");
      var linhas = [];
      var faltou = !cargo;
      perguntas.forEach(function (fs, i) {
        var marcada = fs.querySelector("input:checked");
        if (!marcada) { faltou = true; return; }
        linhas.push((i + 1) + ") " + fs.getAttribute("data-pergunta") + " " + marcada.value);
      });
      if (faltou) { erro.hidden = false; resultado.hidden = true; return; }
      erro.hidden = true;
      var texto = "Olá, vim do site do PGM e respondi a triagem.\nCargo: " + cargo + "\n" + linhas.join("\n") +
        "\nGostaria de conversar sobre o meu caso.";
      enviar.href = whatsUrl(texto);
      resultado.hidden = false;
      resultado.scrollIntoView({ behavior: "smooth", block: "nearest" });
    });
  }

  /* ── 5. Formulário de contato ──────────────────────────────────────── */

  function initContato() {
    var form = document.getElementById("formContato");
    if (!form) return;
    var erro = document.getElementById("formErro");
    var emailLink = document.getElementById("formEmail");

    var params = new URLSearchParams(window.location.search);
    var sit = params.get("situacao");
    if (sit) {
      var sel = form.querySelector("[name=situacao]");
      var opt = sel.querySelector('option[data-slug="' + sit + '"]');
      if (opt) sel.value = opt.value;
    }

    function montar() {
      var v = function (n) { var el = form.querySelector("[name=" + n + "]"); return el ? el.value.trim() : ""; };
      return "Olá, vim do site do PGM.\n" +
        "Nome: " + v("nome") + "\n" +
        "Cargo: " + v("cargo") + "\n" +
        "Situação: " + v("situacao") + "\n" +
        "Cidade: " + v("cidade") + "\n" +
        "Vínculo: " + v("vinculo") + "\n" +
        (v("mensagem") ? "Mensagem: " + v("mensagem") : "");
    }

    function valido() {
      var ok = form.querySelector("[name=nome]").value.trim() &&
        form.querySelector("[name=situacao]").value &&
        form.querySelector("[name=consentimento]").checked;
      erro.hidden = !!ok;
      return !!ok;
    }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!valido()) return;
      window.open(whatsUrl(montar()), "_blank", "noopener");
    });

    emailLink.addEventListener("click", function (e) {
      e.preventDefault();
      if (!valido()) return;
      window.location.href = "mailto:" + EMAIL + "?subject=" + encodeURIComponent("Contato pelo site") +
        "&body=" + encodeURIComponent(montar());
    });
  }
})();
