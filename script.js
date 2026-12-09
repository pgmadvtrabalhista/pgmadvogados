/* ════════════════════════════════════════════════════════════════════════
   PGM Advogados — script.js
   1) Cabeçalho, botões, grade do fundo, pilha da home e vitrine de cargos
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

  var reduzido = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  initHeader();
  initFlip();
  initChao();
  initPilha();
  initVitrine();
  initMenu();
  initTabs();
  initTriagem();
  initContato();

  /* ── Cabeçalho: ganha fundo ao rolar ───────────────────────────────── */

  function initHeader() {
    var h = document.getElementById("header");
    if (!h) return;
    function marca() { h.classList.toggle("is-rolado", window.scrollY > 12); }
    marca();
    window.addEventListener("scroll", marca, { passive: true });
  }

  /* ── Botões: rótulo em duas faces, que vira ao passar o mouse ──────── */

  function initFlip() {
    document.querySelectorAll(".btn").forEach(function (b) {
      if (b.querySelector(".flip-box")) return;
      var rotulo = b.innerHTML;
      b.innerHTML = '<span class="flip-box"><span class="flip-face">' + rotulo +
        '</span><span class="flip-face flip-back" aria-hidden="true">' + rotulo + "</span></span>";
      b.classList.add("flip");
    });
  }

  /* ── Grade do fundo: a lanterna bordô segue o mouse ────────────────── */

  function initChao() {
    if (reduzido) return;
    document.querySelectorAll(".chao").forEach(function (chao) {
      var secao = chao.parentElement;
      var luz = chao.querySelector(".chao-luz");
      var aceso = chao.querySelector(".chao-aceso");
      if (!secao || !luz || !aceso) return;
      var TAM = 340, quadro = 0;
      function ajusta() {
        aceso.style.width = secao.offsetWidth + "px";
        aceso.style.height = secao.offsetHeight + "px";
      }
      ajusta();
      if (window.ResizeObserver) new ResizeObserver(ajusta).observe(secao);
      secao.addEventListener("pointermove", function (e) {
        if (e.pointerType !== "mouse") return;
        cancelAnimationFrame(quadro);
        quadro = requestAnimationFrame(function () {
          var r = secao.getBoundingClientRect();
          var x = e.clientX - r.left - TAM / 2, y = e.clientY - r.top - TAM / 2;
          luz.style.transform = "translate3d(" + x + "px," + y + "px,0)";
          aceso.style.transform = "translate3d(" + (-x) + "px," + (-y) + "px,0)";
          chao.setAttribute("data-luz", "on");
        });
      });
      secao.addEventListener("pointerleave", function () {
        cancelAnimationFrame(quadro);
        chao.setAttribute("data-luz", "off");
      });
    });
  }

  /* ── A pilha de registros: inclina com o mouse e se abre em camadas ── */

  function initPilha() {
    var pilha = document.getElementById("pilha");
    if (!pilha) return;
    var botao = pilha.querySelector(".pilha-botao");
    var inclina = pilha.querySelector(".pilha-inclina");
    var alvo = { x: 0, y: 0 }, atual = { x: 0, y: 0 }, rodando = false, tipoPonteiro = "mouse";

    function abre(sim) {
      pilha.classList.toggle("is-aberta", sim);
      botao.setAttribute("aria-expanded", String(sim));
      if (!sim) pilha.removeAttribute("data-lit");
    }
    function anima() {
      atual.x += (alvo.x - atual.x) * 0.08;
      atual.y += (alvo.y - atual.y) * 0.08;
      var aberta = pilha.classList.contains("is-aberta") ? 4 : 0;
      inclina.style.setProperty("--ry", (atual.x * 3.5).toFixed(3));
      inclina.style.setProperty("--rx", (atual.y * -3.5 + aberta).toFixed(3));
      if (Math.abs(alvo.x - atual.x) > 0.001 || Math.abs(alvo.y - atual.y) > 0.001) {
        requestAnimationFrame(anima);
      } else { rodando = false; }
    }
    function mexe() { if (!rodando && !reduzido) { rodando = true; requestAnimationFrame(anima); } }

    pilha.addEventListener("pointermove", function (e) {
      if (reduzido || e.pointerType !== "mouse") return;
      var r = pilha.getBoundingClientRect();
      alvo.x = ((e.clientX - r.left) / r.width - 0.5) * 2;
      alvo.y = ((e.clientY - r.top) / r.height - 0.5) * 2;
      mexe();
    });
    pilha.addEventListener("pointerleave", function () {
      alvo.x = 0; alvo.y = 0; mexe();
      abre(false);
    });
    botao.addEventListener("pointerdown", function (e) { tipoPonteiro = e.pointerType; });
    botao.addEventListener("pointerenter", function (e) { if (e.pointerType === "mouse") abre(true); });
    // Toque e teclado não têm "passar o mouse": alternam com o clique.
    botao.addEventListener("click", function (e) {
      if (e.detail === 0 || tipoPonteiro !== "mouse") abre(!pilha.classList.contains("is-aberta"));
    });
    pilha.querySelectorAll(".cartao").forEach(function (c) {
      c.addEventListener("pointerenter", function () {
        pilha.setAttribute("data-lit", c.getAttribute("data-i"));
        abre(true);
      });
      c.addEventListener("pointerleave", function () { pilha.removeAttribute("data-lit"); });
    });
  }

  /* ── Vitrine: escolher um cargo mostra o exemplo ───────────────────── */

  function initVitrine() {
    var v = document.getElementById("vitrine");
    if (!v) return;
    var abas = Array.prototype.slice.call(v.querySelectorAll(".vitrine-aba"));
    var itens = abas.map(function (a) { return a.parentElement; });
    var cartoes = Array.prototype.slice.call(v.querySelectorAll(".vitrine-cartao"));
    var palco = document.getElementById("vitrinePalco");
    var pilula = v.querySelector(".vitrine-pilula");
    var ativo = 0;

    function posicionaPilula() {
      var item = itens[ativo];
      pilula.style.transform = "translateY(" + item.offsetTop + "px)";
      pilula.style.height = item.offsetHeight + "px";
    }
    function ativa(i, foco) {
      ativo = i;
      abas.forEach(function (a, j) {
        var on = j === i;
        itens[j].classList.toggle("is-ativo", on);
        a.setAttribute("aria-selected", String(on));
        a.setAttribute("tabindex", on ? "0" : "-1");
      });
      cartoes.forEach(function (c, j) { c.classList.toggle("is-ativo", j === i); });
      palco.setAttribute("data-desenho", abas[i].getAttribute("data-desenho"));
      palco.setAttribute("aria-labelledby", abas[i].id);
      if (foco) abas[i].focus();
      // A altura do item muda enquanto a descrição abre: a pílula acompanha.
      var t0 = performance.now();
      (function segue() {
        posicionaPilula();
        if (performance.now() - t0 < 500) requestAnimationFrame(segue);
      })();
    }
    abas.forEach(function (a, i) {
      a.addEventListener("click", function () { ativa(i); });
      a.addEventListener("keydown", function (e) {
        var n = abas.length, prox = null;
        if (e.key === "ArrowDown") prox = (i + 1) % n;
        else if (e.key === "ArrowUp") prox = (i - 1 + n) % n;
        else if (e.key === "Home") prox = 0;
        else if (e.key === "End") prox = n - 1;
        if (prox !== null) { e.preventDefault(); ativa(prox, true); }
      });
    });
    posicionaPilula();
    window.addEventListener("resize", posicionaPilula);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(posicionaPilula);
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
      var cargoEl = form.querySelector("[name=cargo]:checked");
      var cargo = cargoEl ? cargoEl.value : "";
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
      var marcada = form.querySelector('input[name=situacao][data-slug="' + sit + '"]');
      if (marcada) marcada.checked = true;
    }

    // Lê campos de texto e grupos de escolha (rádio) do mesmo jeito.
    function v(n) {
      var els = form.querySelectorAll("[name=" + n + "]");
      if (!els.length) return "";
      if (els[0].type === "radio") {
        var c = form.querySelector("[name=" + n + "]:checked");
        return c ? c.value : "";
      }
      return els[0].value.trim();
    }

    function montar() {
      return "Olá, vim do site do PGM.\n" +
        "Nome: " + v("nome") + "\n" +
        "Cargo: " + v("cargo") + "\n" +
        "Situação: " + v("situacao") + "\n" +
        "Cidade: " + v("cidade") + "\n" +
        "Vínculo: " + (v("vinculo") || "Não informado") + "\n" +
        (v("mensagem") ? "Mensagem: " + v("mensagem") : "");
    }

    function valido() {
      var ok = v("nome") && v("situacao") && form.querySelector("[name=consentimento]").checked;
      erro.hidden = !!ok;
      return !!ok;
    }

    form.addEventListener("change", function () { if (!erro.hidden) valido(); });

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
