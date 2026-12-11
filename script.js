/* ════════════════════════════════════════════════════════════════════════
   PGM Advogados — script.js
   1) Cabeçalho, botões, grade do fundo, pilha da home e vitrine de cargos
   2) Menu mobile
   3) Abas de atuação
   4) Formulários em etapas: triagem e contato (abrem WhatsApp ou e-mail;
      nada é gravado no site)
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

  /* ── 4. Formulários em etapas (triagem e contato) ──────────────────────
     Um cartão que mostra uma pergunta por vez. Adaptado do componente
     "Magic Link OTP Login" (21st.dev) para HTML e JavaScript puros.     */

  var CHECK_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" ' +
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
  var CURVA = "cubic-bezier(.22,1,.36,1)";
  var comMouse = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

  function criaPassos(form, cfg) {
    var corpo = form.querySelector(".passos-corpo");
    var passos = Array.prototype.slice.call(form.querySelectorAll(".passo:not(.passo-ok)"));
    var ok = form.querySelector(".passo-ok");
    var nav = form.querySelector(".passos-nav");
    var voltar = form.querySelector(".passos-voltar");
    var avancar = form.querySelector(".passos-avancar");
    var progresso = form.querySelector(".passos-progresso");
    var status = form.querySelector(".passos-status");
    var ultimo = passos.length - 1;
    var atual = 0, visivel = passos[0], espera = 0;

    passos.forEach(function (p, i) {
      var li = document.createElement("li");
      var num = document.createElement("span");
      var rotulo = document.createElement("span");
      num.className = "pp-num";
      num.textContent = String(i + 1);
      rotulo.className = "pp-rotulo";
      rotulo.textContent = p.getAttribute("data-rotulo");
      li.appendChild(num);
      li.appendChild(rotulo);
      progresso.appendChild(li);
    });
    var itens = Array.prototype.slice.call(progresso.children);

    // Lê campos de texto e grupos de escolha do mesmo jeito.
    function valor(nome) {
      var els = form.querySelectorAll('[name="' + nome + '"]');
      if (!els.length) return "";
      if (els[0].type === "radio") {
        var c = form.querySelector('[name="' + nome + '"]:checked');
        return c ? c.value : "";
      }
      return els[0].value.trim();
    }

    function erro(msg) {
      var e = visivel.querySelector(".passo-erro");
      if (!e) return;
      e.textContent = msg || "";
      e.hidden = !msg;
      if (msg && !reduzido && visivel.animate) {
        visivel.animate(
          [{ transform: "translateX(0)" }, { transform: "translateX(-6px)" }, { transform: "translateX(6px)" },
           { transform: "translateX(-4px)" }, { transform: "translateX(0)" }],
          { duration: 420, easing: "ease-in-out" });
      }
    }

    function valida() {
      var p = passos[atual], exige = p.getAttribute("data-exige");
      if (exige && !valor(exige)) {
        erro(p.getAttribute("data-erro"));
        var campo = p.querySelector('[name="' + exige + '"]');
        if (campo && campo.type !== "radio") campo.focus();
        return false;
      }
      erro("");
      return true;
    }

    function pinta() {
      var fim = visivel === ok;
      itens.forEach(function (li, i) {
        var feito = fim || i < atual;
        li.className = feito ? "is-feito" : (i === atual ? "is-atual" : "");
        if (feito) li.firstChild.innerHTML = CHECK_SVG; else li.firstChild.textContent = String(i + 1);
        if (!fim && i === atual) li.setAttribute("aria-current", "step"); else li.removeAttribute("aria-current");
      });
      nav.hidden = fim;
      voltar.hidden = atual === 0;
      avancar.hidden = atual === ultimo;
    }

    function anima(p) {
      var aba = p.querySelector(".envelope-aba");
      var papel = p.querySelector(".envelope-papel");
      var carimbo = p.querySelector(".carimbo");
      if (aba) aba.animate([{ transform: "rotateX(0deg)" }, { transform: "rotateX(180deg)" }], { duration: 580, easing: CURVA });
      if (papel) papel.animate([{ transform: "translateY(14px)" }, { transform: "translateY(-10px)" }], { duration: 720, easing: CURVA });
      if (carimbo) {
        carimbo.animate(
          [{ opacity: 0, transform: "scale(1.3) rotate(-16deg)" },
           { opacity: 1, transform: "scale(.94) rotate(3deg)", offset: 0.7 },
           { opacity: 1, transform: "scale(1) rotate(0deg)" }],
          { duration: 480, easing: CURVA });
      }
    }

    function troca(para) {
      var de = visivel;
      if (de === para) return;
      var h0 = corpo.offsetHeight;
      de.classList.remove("is-ativo");
      para.classList.add("is-ativo");
      visivel = para;
      pinta();
      var h1 = corpo.offsetHeight;
      var caixa = form.getBoundingClientRect();   // medida já com a nova etapa, antes de animar
      if (!reduzido && corpo.animate) {
        corpo.animate([{ height: h0 + "px" }, { height: h1 + "px" }], { duration: 320, easing: CURVA });
        para.animate([{ opacity: 0, transform: "translateY(8px)" }, { opacity: 1, transform: "translateY(0)" }],
          { duration: 280, easing: CURVA });
        anima(para);
      }
      var titulo = para.querySelector(".passo-titulo");
      var campo = para.querySelector("input[type=text], textarea");
      var alvo = campo && comMouse ? campo : titulo;
      if (alvo) alvo.focus({ preventScroll: true });
      status.textContent = para === ok
        ? titulo.textContent
        : "Etapa " + (atual + 1) + " de " + passos.length + ": " + titulo.textContent;
      // Mantém o cartão inteiro à vista: se o topo ficou atrás do cabeçalho, sobe;
      // se a base passou do fim da tela, desce só o necessário.
      var margem = 100, desloca = 0;
      if (caixa.top < margem) desloca = caixa.top - margem;
      else if (caixa.bottom > window.innerHeight - 16) {
        desloca = Math.min(caixa.bottom - window.innerHeight + 24, caixa.top - margem);
      }
      if (Math.abs(desloca) > 4) window.scrollBy({ top: desloca, behavior: reduzido ? "auto" : "smooth" });
    }

    function vai(i) {
      clearTimeout(espera);
      if (visivel === ok || i < 0 || i > ultimo || i === atual) return;
      if (i > atual && !valida()) return;
      erro("");
      atual = i;
      if (i === ultimo && cfg.aoChegarNoFim) cfg.aoChegarNoFim();
      troca(passos[i]);
    }

    function concluir(url) {
      var reabrir = ok.querySelector(".passos-reabrir");
      if (reabrir && url) reabrir.href = url;
      troca(ok);
    }

    avancar.addEventListener("click", function () { vai(atual + 1); });
    voltar.addEventListener("click", function () { vai(atual - 1); });

    // Tocar numa resposta já leva à próxima etapa (pelo teclado, a pessoa confirma com Enter).
    form.addEventListener("click", function (e) {
      var chip = e.target.closest ? e.target.closest(".chip") : null;
      if (!chip || e.target.tagName === "INPUT" || e.detail === 0) return;
      if (atual === ultimo || !passos[atual].contains(chip)) return;
      clearTimeout(espera);
      espera = setTimeout(function () { vai(atual + 1); }, 300);
    });

    form.addEventListener("change", function () { if (visivel !== ok) erro(""); });

    form.addEventListener("keydown", function (e) {
      if (e.key !== "Enter" || visivel === ok || atual === ultimo) return;
      var t = e.target;
      if (t.tagName !== "INPUT" || t.type === "checkbox") return;
      e.preventDefault();
      vai(atual + 1);
    });

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (visivel === ok) return;
      if (atual < ultimo) { vai(atual + 1); return; }
      var url = cfg.enviar ? cfg.enviar() : "";
      if (url) concluir(url);
    });

    ok.querySelector(".passos-recomecar").addEventListener("click", function () {
      form.reset();
      atual = 0;
      troca(passos[0]);
    });

    form.classList.add("is-pronto");
    passos[0].classList.add("is-ativo");
    pinta();

    return { valor: valor, erro: erro, concluir: concluir, passos: passos };
  }

  function preencheResumo(dl, pares) {
    dl.textContent = "";
    pares.forEach(function (par) {
      if (!par[1]) return;
      var linha = document.createElement("div");
      var dt = document.createElement("dt");
      var dd = document.createElement("dd");
      dt.textContent = par[0];
      dd.textContent = par[1];
      linha.appendChild(dt);
      linha.appendChild(dd);
      dl.appendChild(linha);
    });
  }

  /* ── 4a. Triagem "Seu cargo se enquadra?" ──────────────────────────── */

  function initTriagem() {
    var form = document.getElementById("triagem");
    if (!form) return;
    var enviar = document.getElementById("triagemEnviar");
    var resumo = document.getElementById("triagemResumo");

    var etapas = criaPassos(form, {
      aoChegarNoFim: function () {
        var cargo = etapas.valor("cargo");
        var linhas = [];
        var pares = [["Qual era o seu cargo?", cargo]];
        Array.prototype.forEach.call(form.querySelectorAll(".passo[data-pergunta]"), function (p, i) {
          var pergunta = p.getAttribute("data-pergunta");
          var resposta = etapas.valor(p.getAttribute("data-exige"));
          linhas.push((i + 1) + ") " + pergunta + " " + resposta);
          pares.push([pergunta, resposta]);
        });
        enviar.href = whatsUrl("Olá, vim do site do PGM e respondi a triagem.\nCargo: " + cargo + "\n" +
          linhas.join("\n") + "\nGostaria de conversar sobre o meu caso.");
        preencheResumo(resumo, pares);
      }
    });

    // O link abre o WhatsApp em outra aba; aqui o cartão passa para a tela de confirmação.
    enviar.addEventListener("click", function () {
      var url = enviar.href;
      setTimeout(function () { etapas.concluir(url); }, 350);
    });
  }

  /* ── 4b. Formulário de contato ─────────────────────────────────────── */

  function initContato() {
    var form = document.getElementById("formContato");
    if (!form) return;
    var emailLink = document.getElementById("formEmail");
    var resumo = document.getElementById("contatoResumo");

    // Quem chega de uma página de tema já encontra a situação marcada.
    var sit = new URLSearchParams(window.location.search).get("situacao");
    if (sit) {
      var marcada = form.querySelector('input[name=situacao][data-slug="' + sit + '"]');
      if (marcada) marcada.checked = true;
    }

    function corta(texto, max) {
      return texto.length > max ? texto.slice(0, max).replace(/\s+\S*$/, "") + "…" : texto;
    }

    var etapas = criaPassos(form, {
      aoChegarNoFim: function () {
        preencheResumo(resumo, [
          ["Situação", v("situacao")], ["Vínculo", v("vinculo")], ["Rotina", corta(v("mensagem"), 160)],
          ["Nome", v("nome")], ["Cargo", v("cargo")], ["Cidade", v("cidade")]
        ]);
      },
      enviar: function () {
        if (!consentiu()) return "";
        var url = whatsUrl(montar());
        window.open(url, "_blank", "noopener");
        return url;
      }
    });
    var v = etapas.valor;

    function montar() {
      return "Olá, vim do site do PGM.\n" +
        "Nome: " + v("nome") + "\n" +
        "Cargo: " + v("cargo") + "\n" +
        "Situação: " + v("situacao") + "\n" +
        "Cidade: " + v("cidade") + "\n" +
        "Vínculo: " + (v("vinculo") || "Não informado") + "\n" +
        (v("mensagem") ? "Mensagem: " + v("mensagem") : "");
    }

    function consentiu() {
      var sim = form.querySelector("[name=consentimento]").checked;
      etapas.erro(sim ? "" : "Marque a concordância para enviar.");
      return sim;
    }

    emailLink.addEventListener("click", function (e) {
      e.preventDefault();
      if (!consentiu()) return;
      window.location.href = "mailto:" + EMAIL + "?subject=" + encodeURIComponent("Contato pelo site") +
        "&body=" + encodeURIComponent(montar());
    });
  }
})();
