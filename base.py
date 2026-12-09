# -*- coding: utf-8 -*-
"""
Modelo comum de todas as páginas do site do PGM (cabeçalho, rodapé, SEO).

A pasta _fonte não é publicada pelo GitHub Pages (pastas com "_" são ignoradas).
Para regerar o site: python3 _fonte/gerar_site.py  (na raiz do repositório)
"""
import json
from html import escape

DOMINIO = "https://pgmadvogados.com.br"
VERSAO = "20261209"  # muda a cada publicação para o navegador não usar CSS/JS antigos
WHATS = "5511988292796"
TELEFONE = "(11) 98829-2796"
EMAIL = "pgmadvtrabalhista@gmail.com"
ENDERECO_1 = "Alameda Andrômeda, 885 — Sala 2922"
ENDERECO_2 = "Cond. Brascan, Alphaville, Barueri/SP"
OG_IMAGE = DOMINIO + "/og-image.jpg"

# Dados ainda não informados. Quando chegarem, preencher e regerar o site.
CNPJ = ""                 # ex.: "00.000.000/0001-00"
REGISTRO_OAB_SOCIEDADE = ""  # ex.: "OAB/SP nº 00.000"

TEMAS = [
    ("/cargo-de-confianca/", "Cargo de confiança"),
    ("/trabalho-externo/", "Trabalho externo"),
    ("/teletrabalho/", "Home office e teletrabalho"),
]

PERFIS = [
    {"slug": "gerente-de-loja", "nome": "Gerente de loja ou filial", "tag": "Art. 62, II",
     "resumo": "Abre e fecha a loja, responde à regional e cumpre metas que vêm de cima."},
    {"slug": "coordenador-e-supervisor", "nome": "Coordenador e supervisor", "tag": "Art. 62, II",
     "resumo": "Lidera a equipe, mas executa decisões tomadas acima do cargo."},
    {"slug": "vendedor-externo", "nome": "Vendedor e gerente comercial", "tag": "Art. 62, I",
     "resumo": "Trabalha na rua com rota, metas diárias e pedidos lançados em sistema."},
    {"slug": "representante-e-promotor", "nome": "Promotor e representante em rota", "tag": "Art. 62, I",
     "resumo": "Cumpre roteiro de lojas e clientes com check-in no aplicativo."},
    {"slug": "home-office", "nome": "Profissional em home office", "tag": "Art. 62, III",
     "resumo": "Trabalha de casa com login, reuniões fixas e mensagens fora do horário."},
    {"slug": "bancario", "nome": "Gerente e cargo de confiança bancário", "tag": "Art. 62, II e art. 224",
     "resumo": "Gerente de agência ou de contas com jornada de 8 horas ou sem controle."},
]

SITUACOES = [
    ("cargo-de-confianca", "Cargo de confiança (art. 62, II)"),
    ("trabalho-externo", "Trabalho externo (art. 62, I)"),
    ("teletrabalho", "Home office ou teletrabalho (art. 62, III)"),
    ("bancario", "Bancário: gerente ou cargo de confiança"),
    ("outra", "Outra situação"),
]

AVISO_LEGAL = ("Este site tem caráter meramente informativo, em conformidade com o Código de Ética e "
               "Disciplina da OAB e o Provimento nº 205/2021 do Conselho Federal da OAB. Não constitui oferta "
               "de serviços, promessa de resultado ou captação de clientela, e o contato por este canal não "
               "estabelece relação advogado-cliente.")


def whats_link(texto="Olá, vim do site do PGM e gostaria de falar sobre o meu caso."):
    from urllib.parse import quote
    return "https://wa.me/" + WHATS + "?text=" + quote(texto)


def org_jsonld():
    return {
        "@context": "https://schema.org",
        "@type": "LegalService",
        "@id": DOMINIO + "/#escritorio",
        "name": "PGM Advogados — Pessoa, Gomes e Moura Advogados Associados",
        "alternateName": "PGM Advogados",
        "url": DOMINIO + "/",
        "logo": DOMINIO + "/pgm-logo.png",
        "image": OG_IMAGE,
        "description": ("Advocacia trabalhista pelo trabalhador, com foco nas exceções do art. 62 da CLT: "
                        "cargo de confiança, trabalho externo e teletrabalho."),
        "email": EMAIL,
        "telephone": "+55-11-98829-2796",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Alameda Andrômeda, 885, Sala 2922, Cond. Brascan",
            "addressLocality": "Barueri",
            "addressRegion": "SP",
            "addressCountry": "BR",
        },
        "areaServed": [
            {"@type": "City", "name": "Barueri"},
            {"@type": "City", "name": "São Paulo"},
            {"@type": "Country", "name": "Brasil"},
        ],
        "knowsAbout": ["Direito do Trabalho", "Horas extras", "Cargo de confiança",
                       "Trabalho externo", "Teletrabalho", "Art. 62 da CLT"],
    }


def breadcrumb_jsonld(crumbs):
    itens = []
    for i, (nome, url) in enumerate(crumbs, start=1):
        itens.append({"@type": "ListItem", "position": i, "name": nome, "item": DOMINIO + url})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": itens}


def faq_jsonld(perguntas):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": p,
             "acceptedAnswer": {"@type": "Answer", "text": r}} for p, r in perguntas
        ],
    }


# ── Blocos reutilizáveis ────────────────────────────────────────────────────

def breadcrumb_html(crumbs):
    partes = []
    for i, (nome, url) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            partes.append('<span aria-current="page">' + escape(nome) + "</span>")
        else:
            partes.append('<a href="' + url + '">' + escape(nome) + "</a>")
    return '<nav class="breadcrumb" aria-label="Você está em">' + '<span aria-hidden="true">/</span>'.join(partes) + "</nav>"


def page_hero(crumbs, eyebrow, h1, lead, situacao=None, cta2=None):
    ctas = ""
    if situacao is not None:
        href = "/contato/" + ("?situacao=" + situacao if situacao else "")
        ctas = '<div class="hero-ctas"><a class="btn btn-solid-light" href="' + href + '">Enviar meu caso para análise</a>'
        if cta2:
            ctas += '<a class="btn btn-ghost-light" href="' + cta2[1] + '">' + cta2[0] + "</a>"
        ctas += "</div>"
    return (
        '<section class="page-hero"><div class="page-hero-inner">'
        + breadcrumb_html(crumbs)
        + '<p class="eyebrow eyebrow-light">' + eyebrow + "</p>"
        + "<h1>" + h1 + "</h1>"
        + '<p class="page-lead">' + lead + "</p>"
        + ctas
        + "</div></section>"
    )


def lei(texto, referencia):
    return '<blockquote class="lei">' + texto + "<cite>" + referencia + "</cite></blockquote>"


def faq_html(perguntas, titulo="Perguntas frequentes", nivel="h2"):
    itens = "".join(
        "<details><summary>" + escape(p) + "</summary><p>" + escape(r) + "</p></details>" for p, r in perguntas
    )
    cab = "<" + nivel + ">" + titulo + "</" + nivel + ">" if titulo else ""
    return cab + '<div class="faq">' + itens + "</div>"


def aside_cta(situacao, titulo="Sua rotina parece com essa?",
              texto="Conte como era o seu dia de trabalho. Um advogado do escritório responde para marcar a conversa."):
    href = "/contato/" + ("?situacao=" + situacao if situacao else "")
    return (
        '<div class="aside-card aside-dark"><h2>' + titulo + "</h2><p>" + texto + "</p>"
        '<a class="btn btn-solid-light" href="' + href + '">Enviar meu caso para análise</a>'
        "</div>"
    )


def aside_links(titulo, links):
    lis = "".join('<li><a href="' + u + '">' + escape(n) + "</a></li>" for u, n in links)
    return '<div class="aside-card"><h3>' + titulo + "</h3><ul>" + lis + "</ul></div>"


def cta_band(titulo="Sua jornada deixou rastros?",
             texto="Conte como era a sua rotina. A primeira conversa serve para entender o caso e dizer, com clareza, se há base para uma ação."):
    return (
        '<section class="cta-band"><h2>' + titulo + "</h2><p>" + texto + "</p>"
        '<div class="hero-ctas"><a class="btn btn-solid-light" href="/contato/">Enviar meu caso para análise</a>'
        '<a class="btn btn-ghost-light" href="' + whats_link() + '" target="_blank" rel="noopener">Falar pelo WhatsApp</a></div>'
        "</section>"
    )


def perfis_cards(nivel="h3"):
    cards = ""
    for p in PERFIS:
        cards += (
            '<a class="perfil-card" href="/perfis/' + p["slug"] + '/">'
            '<span class="tag">' + p["tag"] + "</span>"
            "<" + nivel + ">" + p["nome"] + "</" + nivel + ">"
            "<p>" + p["resumo"] + "</p>"
            '<span class="mais">Ver a situação →</span></a>'
        )
    return '<div class="perfis-grid">' + cards + "</div>"


# ── Cabeçalho e rodapé ──────────────────────────────────────────────────────

def _nav():
    temas = "".join('<a href="' + u + '">' + n + "</a>" for u, n in TEMAS)
    perfis = "".join('<a href="/perfis/' + p["slug"] + '/">' + p["nome"] + "</a>" for p in PERFIS)
    perfis += '<a href="/perfis/">Todas as situações</a>'
    return (
        '<nav class="site-nav" aria-label="Navegação principal">'
        '<div class="nav-item"><a href="/#atuacao">Atuação <span class="caret" aria-hidden="true">▾</span></a>'
        '<div class="nav-drop">' + temas + "</div></div>"
        '<div class="nav-item"><a href="/perfis/">Para quem é <span class="caret" aria-hidden="true">▾</span></a>'
        '<div class="nav-drop">' + perfis + "</div></div>"
        '<a href="/como-funciona/">Como funciona</a>'
        '<a href="/escritorio/">O escritório</a>'
        '<a href="/perguntas-frequentes/">Dúvidas</a>'
        "</nav>"
    )


def _mobile():
    temas = "".join('<a class="sub" href="' + u + '">' + n + "</a>" for u, n in TEMAS)
    perfis = "".join('<a class="sub" href="/perfis/' + p["slug"] + '/">' + p["nome"] + "</a>" for p in PERFIS)
    return (
        '<div class="mobile-menu" id="mobileMenu">'
        '<a href="/">Início</a>'
        '<span class="mobile-group">Atuação</span>' + temas
        + '<span class="mobile-group">Para quem é</span>' + perfis
        + '<span class="mobile-group">O escritório</span>'
        '<a class="sub" href="/como-funciona/">Como funciona</a>'
        '<a class="sub" href="/escritorio/">Quem somos</a>'
        '<a class="sub" href="/perguntas-frequentes/">Perguntas frequentes</a>'
        '<a class="btn btn-solid-light" href="/contato/">Fale conosco</a>'
        "</div>"
    )


def header():
    return (
        '<a class="skip" href="#conteudo">Pular para o conteúdo</a>'
        '<header class="site-header" id="header">'
        '<a class="brand" href="/" aria-label="PGM Advogados — página inicial">'
        '<img class="brand-mark" src="/pgm-logo.png" alt="PGM Advogados">'
        '<span class="brand-text"><strong>Advogados</strong><small>Pessoa · Gomes · Moura</small></span></a>'
        + _nav()
        + '<a class="btn btn-header" href="/contato/">Fale conosco</a>'
        '<button class="nav-toggle" id="navToggle" aria-label="Abrir menu" aria-expanded="false" aria-controls="mobileMenu">'
        "<span></span><span></span><span></span></button>"
        "</header>"
        + _mobile()
    )


def footer():
    col = lambda titulo, links: (
        "<div><h2>" + titulo + "</h2><ul>"
        + "".join('<li><a href="' + u + '">' + n + "</a></li>" for u, n in links)
        + "</ul></div>"
    )
    registro = ""
    if CNPJ or REGISTRO_OAB_SOCIEDADE:
        partes = [x for x in (("CNPJ " + CNPJ) if CNPJ else "", REGISTRO_OAB_SOCIEDADE) if x]
        registro = '<p class="footer-addr">' + " · ".join(partes) + "</p>"
    return (
        '<footer class="site-footer">'
        '<div class="footer-cols">'
        + col("Atuação", TEMAS)
        + col("Para quem é", [("/perfis/" + p["slug"] + "/", p["nome"]) for p in PERFIS])
        + col("O escritório", [("/como-funciona/", "Como funciona"), ("/escritorio/", "Quem somos"),
                               ("/perguntas-frequentes/", "Perguntas frequentes"), ("/contato/", "Contato")])
        + col("Atendimento", [("/advogado-trabalhista-alphaville/", "Alphaville e Barueri"),
                              ("/advogado-trabalhista-sao-paulo/", "São Paulo"),
                              ("/aviso-de-golpe/", "Aviso de golpe"), ("/privacidade/", "Privacidade")])
        + "</div>"
        '<img class="footer-mark" src="/pgm-logo-light.png" alt="PGM Advogados">'
        '<p class="footer-name">Pessoa · Gomes · Moura<br><small>Advogados Associados</small></p>'
        '<p class="footer-addr">' + ENDERECO_1 + " · " + ENDERECO_2 + "<br>"
        '<a href="tel:+5511988292796">' + TELEFONE + '</a> · <a href="mailto:' + EMAIL + '">' + EMAIL + "</a></p>"
        + registro
        + '<p class="footer-golpe">O escritório não pede pagamento por PIX ou transferência para liberar valores de processo. '
        '<a href="/aviso-de-golpe/">Veja como se proteger</a>.</p>'
        '<a class="footer-top" href="#top">Voltar ao topo ↑</a>'
        '<p class="footer-copy">© 2026 PGM Advogados. Todos os direitos reservados.</p>'
        '<p class="footer-legal">' + AVISO_LEGAL + "</p>"
        "</footer>"
        '<a class="whats-float" href="' + whats_link() + '" target="_blank" rel="noopener" aria-label="Conversar no WhatsApp">'
        '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2c-5.46 0-9.9 4.44-9.9 9.9 0 1.75.46 3.45 1.33 4.95L2 22l5.3-1.39c1.45.79 3.08 1.21 4.74 1.21 5.46 0 9.9-4.44 9.9-9.9S17.5 2 12.04 2zm0 18.1c-1.48 0-2.94-.4-4.2-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.26 8.26 0 0 1-1.26-4.38c0-4.54 3.7-8.24 8.25-8.24 4.54 0 8.24 3.7 8.24 8.24 0 4.55-3.7 8.24-8.24 8.24zm4.52-6.16c-.25-.12-1.47-.72-1.7-.81-.22-.08-.39-.12-.55.13-.17.24-.64.8-.78.97-.14.16-.29.18-.54.06-.25-.13-1.05-.39-2-1.23-.73-.66-1.23-1.47-1.38-1.72-.14-.24-.01-.38.11-.5.11-.11.25-.29.37-.43.13-.15.17-.25.25-.41.08-.17.04-.31-.02-.43-.06-.13-.55-1.34-.76-1.84-.2-.48-.4-.42-.55-.42h-.47c-.16 0-.43.06-.66.31-.22.25-.86.85-.86 2.07 0 1.22.89 2.4 1.01 2.56.13.17 1.75 2.67 4.23 3.74.59.26 1.05.41 1.41.52.59.19 1.13.16 1.56.1.48-.07 1.47-.6 1.67-1.18.21-.58.21-1.07.15-1.18-.06-.1-.23-.16-.48-.29z"/></svg></a>'
        '<script src="/script.js?v=' + VERSAO + '"></script>'
    )


def pagina(caminho, titulo, descricao, corpo, jsonld_extra=(), og_titulo=None, indexar=True):
    url = DOMINIO + caminho
    blocos_ld = [org_jsonld()] + list(jsonld_extra)
    ld = "".join(
        '<script type="application/ld+json">' + json.dumps(b, ensure_ascii=False) + "</script>" for b in blocos_ld
    )
    og_titulo = og_titulo or titulo
    robots = "index, follow" if indexar else "noindex, follow"
    return (
        "<!DOCTYPE html>\n"
        '<html lang="pt-BR">\n<head>\n'
        '<meta charset="UTF-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
        "<title>" + escape(titulo) + "</title>\n"
        '<meta name="description" content="' + escape(descricao) + '">\n'
        '<meta name="robots" content="' + robots + '">\n'
        + ('<link rel="canonical" href="' + url + '">\n' if indexar else "")
        + '<meta name="author" content="PGM Advogados">\n'
        '<meta name="theme-color" content="#5C0323">\n'
        '<meta property="og:type" content="website">\n'
        '<meta property="og:site_name" content="PGM Advogados">\n'
        '<meta property="og:locale" content="pt_BR">\n'
        '<meta property="og:url" content="' + url + '">\n'
        '<meta property="og:title" content="' + escape(og_titulo) + '">\n'
        '<meta property="og:description" content="' + escape(descricao) + '">\n'
        '<meta property="og:image" content="' + OG_IMAGE + '">\n'
        '<meta property="og:image:width" content="1200">\n'
        '<meta property="og:image:height" content="630">\n'
        '<meta property="og:image:alt" content="PGM Advogados — A jornada de trabalho deixa rastros.">\n'
        '<meta name="twitter:card" content="summary_large_image">\n'
        '<meta name="twitter:title" content="' + escape(og_titulo) + '">\n'
        '<meta name="twitter:description" content="' + escape(descricao) + '">\n'
        '<meta name="twitter:image" content="' + OG_IMAGE + '">\n'
        '<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
        '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
        '<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">\n'
        '<link rel="stylesheet" href="/style.css?v=' + VERSAO + '">\n'
        + ld + "\n"
        "</head>\n"
        '<body id="top">\n'
        + header()
        + '\n<main id="conteudo">\n' + corpo + "\n</main>\n"
        + footer()
        + "\n</body>\n</html>\n"
    )
