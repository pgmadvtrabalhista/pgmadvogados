# -*- coding: utf-8 -*-
"""
Gera todas as páginas do site do PGM a partir de base.py.
Uso (na raiz do repositório):  python3 _fonte/gerar_site.py

Regras de redação (Provimento 205/2021): sem "especialista" (art. 3º, III, enquanto não houver
título informado), sem gratuidade ou valores (art. 3º, I), sem superlativos ou comparação
(art. 3º, IV), sem resultados ou casos do escritório (art. 4º, § 2º).

Linha editorial (dez/2026): o site explica a regra geral e os sinais de cada situação, sem virar
um manual. Provas, documentos, prazos do caso concreto e estratégia ficam para a conversa com o
advogado.

Blog: os artigos ficam em _posts/ (Markdown) e são montados pelo Jekyll do GitHub Pages com o
layout _layouts/artigo.html, que este script gera. Páginas com Liquid (início, lista de artigos,
sitemap) recebem front matter ("---") para o Jekyll processá-las.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import (  # noqa: E402
    DOMINIO, WHATS, PERFIS, SITUACOES, TEMAS, OUTROS_TEMAS, ENDERECO_1, ENDERECO_2, TELEFONE, EMAIL,
    pagina, page_hero, lei, faq_html, faq_jsonld, breadcrumb_jsonld, aside_cta, aside_links,
    cta_band, perfis_cards, temas_cards, outros_cards, whats_link,
)
from visual import pilha, chao, vitrine  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GERADAS = []  # (caminho, prioridade) para o sitemap
FRONT_MATTER = "---\nlayout: null\n---\n"
ANOS = "8 anos"  # experiência na área trabalhista


def salvar(caminho, html, prioridade="0.7", sitemap=True, liquid=False):
    if caminho == "/":
        destino = os.path.join(RAIZ, "index.html")
    elif caminho.endswith(".html"):
        destino = os.path.join(RAIZ, caminho.lstrip("/"))
    else:
        destino = os.path.join(RAIZ, caminho.strip("/"), "index.html")
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w", encoding="utf-8") as f:
        f.write((FRONT_MATTER if liquid else "") + html)
    if sitemap:
        GERADAS.append((caminho, prioridade))


INICIO = ("Início", "/")
ATUACAO = ("Atuação", "/atuacao/")


def fecho(texto=None):
    """Fechamento padrão das páginas de tema: a regra geral está aqui; o caso, na conversa."""
    texto = texto or ("Este texto explica a regra geral. Se ela se aplica ao seu caso depende de detalhes da sua "
                      "rotina e dos registros que existem — e é isso que o advogado analisa com você na primeira "
                      "conversa.")
    return "<h2>Cada caso depende da rotina</h2><p>" + texto + "</p>"


def ul(itens):
    return "<ul>" + "".join("<li>" + i + "</li>" for i in itens) + "</ul>"


def outro(url):
    t = next(t for t in OUTROS_TEMAS if t["url"] == url)
    return (t["url"], t["nome"])


# ════════════════════════════════════════════════════════════════════════════
# HOME
# ════════════════════════════════════════════════════════════════════════════

FAQ_CARGO = ("Tenho cargo de confiança. Posso ter direito a hora extra?",
             "Pode. O art. 62, II da CLT só afasta o controle de jornada quando há poder real de gestão e um padrão "
             "salarial pelo menos 40% acima do cargo efetivo. O nome do cargo na carteira não decide: o que decide é "
             "a rotina.")
FAQ_GRATIFICACAO = ("Recebo gratificação de função. Isso basta para ser cargo de confiança?",
                    "Não. A gratificação é só um dos requisitos. Sem autonomia para decidir e representar a empresa, o "
                    "enquadramento não se sustenta, mesmo com a gratificação.")
FAQ_RUA = ("Trabalho na rua. A empresa diz que meu horário é livre.",
           "A exceção do trabalho externo vale só quando é impossível acompanhar o horário. Roteiro definido, "
           "aplicativo com check-in e metas diárias costumam mostrar que a jornada podia ser controlada.")
FAQ_HOME_OFFICE = ("Trabalho em home office. Tenho direito a hora extra?",
                   "Depende do tipo de teletrabalho. Desde a Lei 14.442/2022, só o teletrabalho por produção ou tarefa "
                   "fica fora do controle de jornada. Quem trabalha por jornada, mesmo em casa, tem direito ao controle "
                   "de horário.")
FAQ_PJ = ("Fui contratado como PJ, mas trabalhava como empregado. Posso discutir isso?",
          "Pode. O que define a relação de emprego são os fatos — trabalho pessoal, contínuo, subordinado e pago —, não "
          "a forma do contrato. O tema também está em discussão no STF, o que é considerado na análise de cada caso.")
FAQ_PRAZO = ("Existe prazo para entrar com uma ação?",
             "Existe. Em regra, a ação pode ser proposta até dois anos depois da saída da empresa, e quanto mais o tempo "
             "passa, menos períodos ela alcança. Por isso vale conversar com um advogado o quanto antes.")
FAQ_CONVERSA = ("Como é a primeira conversa?",
                "Você conta como era a sua rotina. O advogado explica se há base para uma ação, quais são os riscos e o "
                "que pode ajudar no seu caso. As condições de contratação são apresentadas por escrito antes de "
                "qualquer providência.")

FAQ_HOME = [FAQ_CARGO, FAQ_PJ, FAQ_PRAZO, FAQ_CONVERSA]

def chip(nome, valor, rotulo, extra=""):
    return ('<label class="chip"><input type="radio" name="' + nome + '" value="' + valor + '"' + extra + ">"
            "<span>" + rotulo + "</span></label>")


# ── Formulário em etapas (adaptado do "Magic Link OTP Login", 21st.dev) ─────────
# Um cartão que mostra uma pergunta por vez: cabeçalho, etapa atual, botões e a trilha de etapas.
# O script.js cuida da troca de etapas; sem JavaScript, todas as etapas aparecem empilhadas.

CHECK = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" '
         'stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>')

ENVELOPE = (
    '<div class="envelope" aria-hidden="true">'
    '<span class="envelope-fundo"></span><span class="envelope-aba"></span>'
    '<span class="envelope-papel"><span class="envelope-check">' + CHECK + "</span><i></i><i></i></span>"
    '<svg class="envelope-frente" viewBox="0 0 74 50"><path d="M1 2 37 26 73 2v39a8 8 0 0 1-8 8H9a8 8 0 0 1-8-8Z"/>'
    '<path d="m1 2 36 24L73 2M1 40l24-17m48 17L49 23" fill="none"/></svg>'
    "</div>"
)


def passo(ident, rotulo, titulo, corpo, ajuda="", exige="", erro="", nivel="h3", extra=""):
    """Uma etapa. "exige" é o nome do campo que precisa estar preenchido para avançar."""
    return (
        '<div class="passo" data-rotulo="' + rotulo + '"'
        + (' data-exige="' + exige + '" data-erro="' + erro + '"' if exige else "") + extra + ">"
        "<" + nivel + ' class="passo-titulo" id="' + ident + '" tabindex="-1">' + titulo + "</" + nivel + ">"
        + ('<p class="passo-ajuda">' + ajuda + "</p>" if ajuda else "")
        + corpo
        + '<p class="passo-erro" role="alert" hidden></p>'
        "</div>"
    )


def passo_ok(texto, recomecar, nivel="h3"):
    """Tela final, depois que o WhatsApp abre. O envio só acontece quando a pessoa confirma lá."""
    return (
        '<div class="passo passo-ok">'
        '<div class="carimbo" aria-hidden="true">' + CHECK + "</div>"
        "<" + nivel + ' class="passo-titulo" tabindex="-1">Falta só confirmar no WhatsApp</' + nivel + ">"
        '<p class="passo-ajuda">' + texto + "</p>"
        '<div class="acoes"><a class="btn btn-bordo passos-reabrir" href="#" target="_blank" rel="noopener">'
        "Abrir o WhatsApp de novo</a>"
        '<button class="btn btn-outline passos-recomecar" type="button">' + recomecar + "</button></div>"
        "</div>"
    )


def passos_form(ident, titulo, selo, conteudo):
    return (
        '<form class="passos" id="' + ident + '" novalidate>'
        '<div class="passos-topo"><span class="passos-marca">'
        '<img src="/pgm-logo.png" alt="" width="175" height="85">' + titulo + "</span>"
        '<span class="passos-selo">' + selo + "</span></div>"
        '<div class="passos-corpo">' + conteudo + "</div>"
        '<div class="passos-nav"><button class="passos-voltar" type="button" hidden>Voltar</button>'
        '<button class="btn btn-bordo passos-avancar" type="button">Continuar</button></div>'
        '<ol class="passos-progresso" aria-label="Etapas"></ol>'
        '<p class="sr passos-status" role="status" aria-live="polite"></p>'
        "</form>"
    )


def triagem_html():
    cargos = ["Gerente de loja ou filial", "Coordenador ou supervisor", "Vendedor ou gerente comercial",
              "Promotor ou representante", "Profissional em home office", "Bancário", "Outro cargo"]
    perguntas = [
        ("Horário", "Havia horário cobrado, mesmo sem ponto?",
         "Mensagens de cobrança, reuniões em horário fixo, abertura e fechamento."),
        ("Decisões", "Suas decisões dependiam de aprovação de alguém acima?",
         "Contratar, demitir, dar desconto, mudar a escala, aprovar despesas."),
        ("Folgas", "Você era acionado fora do horário?",
         "Mensagens, ligações ou sistemas à noite, nos fins de semana ou nas folgas."),
        ("Rota", "A empresa sabia onde você estava ao longo do dia?",
         "Aplicativo com check-in, rota definida, GPS, login em sistema."),
    ]
    grupo = lambda ident, chips: '<div class="chips" role="radiogroup" aria-labelledby="' + ident + '">' + chips + "</div>"
    etapas = passo("tri-cargo", "Cargo", "Qual era o seu cargo?",
                   grupo("tri-cargo", "".join(chip("cargo", c, c) for c in cargos)),
                   ajuda="Escolha o mais próximo.", exige="cargo", erro="Escolha um cargo para continuar.")
    for i, (rotulo, q, hint) in enumerate(perguntas, start=1):
        etapas += passo("tri-p" + str(i), rotulo, q,
                        grupo("tri-p" + str(i), "".join(chip("p" + str(i), r, r) for r in ("Sim", "Não", "Às vezes"))),
                        ajuda=hint, exige="p" + str(i), erro="Escolha uma resposta para continuar.",
                        extra=' data-pergunta="' + q + '"')
    final = (
        '<div class="passo passo-final" data-rotulo="Enviar">' + ENVELOPE
        + '<h3 class="passo-titulo" tabindex="-1">Respostas prontas</h3>'
        '<p class="passo-ajuda">Elas ajudam o advogado a entender a sua rotina, mas não decidem nada sozinhas: o '
        "enquadramento depende dos detalhes de cada caso.</p>"
        '<dl class="resumo perguntas" id="triagemResumo"></dl>'
        '<div class="acoes"><a class="btn btn-bordo" id="triagemEnviar" href="/contato/" target="_blank" rel="noopener">'
        "Enviar respostas pelo WhatsApp</a></div>"
        '<p class="aviso-form">As respostas não ficam guardadas no site: elas só saem daqui se você tocar em enviar. '
        'Veja a <a href="/privacidade/">política de privacidade</a>.</p>'
        "</div>"
    )
    ok = passo_ok("A conversa com o escritório abriu em outra aba, com as suas respostas já escritas. Toque em enviar "
                  "por lá e um advogado retorna para marcar a conversa.", "Refazer a triagem")
    return passos_form("triagem", "Triagem", "Menos de 1 minuto", etapas + final + ok)


# Artigos mais recentes na página inicial (Liquid, processado pelo Jekyll).
ARTIGOS_HOME = (
    "{% if site.posts.size > 0 %}"
    '<section class="section section-alt" id="artigos"><div>'
    "<h2>Artigos</h2>"
    '<p class="section-lead">Textos curtos sobre jornada, cargos de gestão e outros temas do Direito do Trabalho.</p>'
    '<ul class="indice indice-artigos">'
    "{% for post in site.posts limit:3 %}"
    '<li><a href="{{ post.url }}">'
    '<span class="indice-ref">{{ post.date | date: "%d/%m/%Y" }}</span>'
    '<span class="indice-texto"><h3 class="indice-nome">{{ post.title | escape }}</h3>'
    '<span class="indice-resumo">{{ post.description | escape }}</span></span></a></li>'
    "{% endfor %}"
    "</ul>"
    '<a class="section-link" href="/artigos/">Ver todos os artigos</a>'
    "</div></section>"
    "{% endif %}"
)


def retratos():
    itens = "".join(
        '<li class="retrato"><a href="/socios/#' + p["slug"] + '">'
        '<img src="' + p["foto"] + '" alt="Foto de ' + p["nome"] + '" width="720" height="900">'
        '<span class="retrato-nome">' + p["nome"] + "</span>"
        '<span class="retrato-oab">' + p["papel"] + ", " + p["oab"] + "</span>"
        + ('<span class="retrato-foco">' + p["foco"] + "</span>" if p.get("foco") else "")
        + "</a></li>"
        for p in EQUIPE
    )
    return '<ul class="retratos sobe" style="--atraso:.2s">' + itens + "</ul>"


def home():
    corpo = (
        '<section class="abertura" id="inicio">'
        '<div class="abertura-fundo" aria-hidden="true"><img src="/img/escritorio/recepcao.jpg" alt="" '
        'width="1344" height="756"></div>'
        '<div class="abertura-inner">'
        '<div class="abertura-texto">'
        '<h1 class="sobe" style="--atraso:.05s">Pessoa, Gomes e Moura Advogados</h1>'
        '<p class="abertura-sub sobe" style="--atraso:.12s">Advocacia trabalhista pelo trabalhador, com foco nas '
        "exceções do art. 62 da CLT. Atendimento presencial em São Paulo e por videochamada.</p>"
        '<div class="hero-ctas sobe" style="--atraso:.2s">'
        '<a class="btn btn-bordo" href="/contato/">Enviar meu caso para análise</a>'
        '<a class="btn btn-outline" href="/socios/">Conhecer os sócios</a></div>'
        '<ul class="fatos sobe" style="--atraso:.3s">'
        "<li>" + ANOS + " na área trabalhista</li>"
        "<li>Só pelo trabalhador</li>"
        "<li>Foco no art. 62 da CLT</li>"
        "<li>Presencial em São Paulo ou por vídeo</li>"
        "</ul>"
        "</div>"
        + (retratos() if EQUIPE else "")
        + "</div>"
        "</section>"

        '<section class="hero" id="rastros">'
        + chao("chao-home")
        + '<div class="hero-inner">'
        '<div class="hero-texto">'
        '<h2 class="hero-titulo">A jornada de trabalho deixa rastros. Nós sabemos onde encontrá-los.</h2>'
        '<p class="hero-sub">Gerentes, coordenadores, vendedores externos e profissionais em home office: o art. 62 '
        "da CLT só afasta a hora extra quando o cargo é de confiança de verdade ou quando a jornada não pode ser "
        "controlada.</p>"
        '<div class="hero-ctas">'
        '<a class="btn btn-bordo" href="#triagem-sec">Meu cargo se enquadra?</a>'
        '<a class="btn btn-outline" href="/atuacao/">Ver as áreas de atuação</a></div>'
        "</div>"
        '<div class="hero-visual">' + pilha() + "</div>"
        "</div>"
        "</section>"

        '<section class="section" id="para-quem">'
        "<h2>Como o art. 62 aparece na rotina</h2>"
        '<p class="section-lead">Escolha um cargo e veja um exemplo de como a jornada fica registrada, mesmo sem '
        "cartão de ponto. As páginas de cada situação explicam a regra em detalhe.</p>"
        + vitrine()
        + '<a class="section-link" href="/atuacao/">Entender as regras do art. 62</a>'
        "</section>"

        '<section class="section" id="outros-temas">'
        "<h2>O que costuma vir junto</h2>"
        '<p class="section-lead">Quem ocupa cargo de gestão ou trabalha com metas raramente enfrenta um problema só. '
        "Estes temas também fazem parte da atuação do escritório.</p>"
        + outros_cards()
        + '<a class="section-link" href="/atuacao/">Ver todas as áreas de atuação</a>'
        "</section>"

        '<section class="section section-alt" id="triagem-sec">'
        '<div class="triagem-grid"><div class="triagem-texto"><h2>Seu cargo se enquadra?</h2>'
        '<p class="section-lead">Quatro perguntas sobre a sua rotina. Elas não dão um diagnóstico: servem para o '
        "advogado chegar à primeira conversa já sabendo o essencial.</p>"
        '<ul class="triagem-pontos">'
        "<li>Uma pergunta por vez, é só tocar na resposta</li>"
        "<li>Nada fica guardado no site</li>"
        "<li>No fim, você decide se envia as respostas pelo WhatsApp</li>"
        "</ul></div>"
        + triagem_html()
        + "</div></section>"

        '<section class="quote"><blockquote><p>Onde há controle de jornada, há direito. Nosso trabalho é provar esse '
        "controle.</p></blockquote></section>"

        '<section class="section section-alt" id="metodo"><div>'
        "<h2>Do primeiro contato à decisão final</h2>"
        '<ol class="steps">'
        "<li><h3>Análise do caso</h3><p>Estudo detalhado da relação de trabalho e da documentação.</p></li>"
        "<li><h3>Construção da prova</h3><p>Levantamento de registros, sistemas e testemunhas.</p></li>"
        "<li><h3>Estratégia processual</h3><p>Tese desenhada sob medida para o seu caso.</p></li>"
        "<li><h3>Acompanhamento</h3><p>Você informado, com clareza, em todas as fases.</p></li>"
        "</ol>"
        '<a class="section-link" href="/como-funciona/">Ver como funciona o atendimento</a>'
        "</div></section>"

        + ARTIGOS_HOME +

        '<section class="section" id="duvidas">'
        "<h2>Perguntas frequentes</h2>"
        + faq_html(FAQ_HOME, titulo=None)
        + '<a class="section-link" href="/perguntas-frequentes/">Ver todas as perguntas</a>'
        "</section>"

        '<section class="contato" id="contato">'
        "<h2>Conte como era a sua rotina.</h2>"
        '<p class="contato-sub">Um advogado do escritório responde para marcar a conversa.</p>'
        '<div class="hero-ctas"><a class="btn btn-solid-light btn-lg" href="/contato/">Enviar meu caso para análise</a>'
        '<a class="btn btn-ghost-light btn-lg" href="' + whats_link() + '" target="_blank" rel="noopener">Falar pelo WhatsApp</a></div>'
        '<dl class="contato-list">'
        "<div><dt>E-mail</dt><dd><a href=\"mailto:" + EMAIL + "\">" + EMAIL + "</a></dd></div>"
        "<div><dt>Telefone e WhatsApp</dt><dd><a href=\"tel:+5511988292796\">" + TELEFONE + "</a></dd></div>"
        "<div><dt>Endereço</dt><dd>" + ENDERECO_1 + "<br>" + ENDERECO_2 + "</dd></div>"
        "</dl></section>"
    )
    html = pagina(
        "/",
        "PGM Advogados — Advocacia trabalhista para cargos de gestão | Art. 62 CLT",
        "Advocacia trabalhista pelo trabalhador: cargo de confiança, trabalho externo, home office, pejotização e "
        "outros temas. Atendimento presencial em São Paulo e por videochamada.",
        corpo,
        jsonld_extra=[faq_jsonld(FAQ_HOME)],
        og_titulo="PGM Advogados — A jornada de trabalho deixa rastros",
    )
    salvar("/", html, "1.0", liquid=True)


# ════════════════════════════════════════════════════════════════════════════
# EQUIPE (fora do site por enquanto; preencher e regerar para voltar a exibir)
# ════════════════════════════════════════════════════════════════════════════

EQUIPE = [
    # Fonte: perfis do LinkedIn (consultados em 09/12/2026). Para incluir alguém: foto 4:5 em img/socios/.
    # "whats" e "email" individuais são opcionais: sem eles, o botão usa o WhatsApp do escritório com uma
    # mensagem já dizendo com quem a pessoa quer falar.
    {"nome": "Beatriz F. de Moura Luz", "curto": "Beatriz", "tratamento": "a Dra. Beatriz", "slug": "beatriz",
     "papel": "Sócia", "oab": "OAB/SP 422.939", "foto": "/img/socios/beatriz-fernanda-moura-luz.jpg",
     "foco": "Trabalhista bancário",
     "destaques": ["8 anos de advocacia trabalhista", "Trabalhador bancário", "Audiências e demandas estratégicas"],
     "formacao": ["Graduada em Direito pela Universidade de Mogi das Cruzes"],
     "bio": "Advoga na área trabalhista desde 2018, com atuação voltada à elaboração e à preparação de audiências "
            "e a demandas estratégicas, em especial de trabalhadores bancários. Antes da advocacia, passou pela "
            "Defensoria Pública do Estado de São Paulo e pelo Tribunal Regional Eleitoral de São Paulo.",
     "linkedin": "https://www.linkedin.com/in/beatriz-luz-a578ab167/",
     "alumni": ["Universidade de Mogi das Cruzes"],
     "whats": "", "email": ""},
    {"nome": "Lucas G. Pessoa Rodrigues", "curto": "Lucas", "tratamento": "o Dr. Lucas", "slug": "lucas",
     "papel": "Sócio", "oab": "OAB/SP 537.988", "foto": "/img/socios/lucas-pessoa-rodrigues.jpg",
     "foco": "Cargo de confiança e setor bancário",
     "destaques": ["Cargo de confiança e home office", "Setor bancário", "Mestrando no Mackenzie"],
     "formacao": ["Bacharel em Direito pela Universidade Presbiteriana Mackenzie",
                  "Pós-graduando em Direito e Processo do Trabalho pela Universidade Presbiteriana Mackenzie",
                  "Mestrando em Direito Político e Econômico pela Universidade Presbiteriana Mackenzie"],
     "bio": "Atua no contencioso trabalhista com foco em demandas do setor bancário e em casos de cargo de "
            "confiança, home office e trabalho externo em que a empresa nega o direito à hora extra, da petição "
            "inicial às audiências. Foi concursado da Justiça Federal em São Paulo.",
     "linkedin": "https://www.linkedin.com/in/lucaspessoarodriguesadv/",
     "alumni": ["Universidade Presbiteriana Mackenzie"],
     "whats": "", "email": ""},
    # Lauro Moura Luiz Junior (OAB/SP 538.842): fora do site por enquanto (09/12/2026)
]


def socio_whats(p):
    from urllib.parse import quote
    numero = p["whats"] or WHATS
    texto = "Olá, vim do site do PGM e gostaria de falar com " + p["tratamento"] + "."
    return "https://wa.me/" + numero + "?text=" + quote(texto)


def socios_mini():
    itens = "".join(
        '<li><a href="/socios/#' + p["slug"] + '"><img src="' + p["foto"] + '" alt="" loading="lazy" width="64" '
        'height="64"><span><strong>' + p["nome"] + "</strong><span>" + p["papel"] + ", " + p["oab"]
        + "</span></span></a></li>" for p in EQUIPE
    )
    return '<ul class="socios-mini">' + itens + "</ul>"


def socios_jsonld():
    return [{
        "@context": "https://schema.org", "@type": "Person", "name": p["nome"], "jobTitle": p["papel"],
        "identifier": p["oab"], "image": DOMINIO + p["foto"], "url": DOMINIO + "/socios/#" + p["slug"],
        "description": p["bio"], "sameAs": [p["linkedin"]] if p["linkedin"] else [],
        "alumniOf": [{"@type": "CollegeOrUniversity", "name": n} for n in p["alumni"]],
        "worksFor": {"@id": DOMINIO + "/#escritorio"},
    } for p in EQUIPE]


def socios():
    crumbs = [INICIO, ("Sócios", "/socios/")]
    cards = ""
    for p in EQUIPE:
        cards += (
            '<article class="socio" id="' + p["slug"] + '">'
            '<img class="socio-foto" src="' + p["foto"] + '" alt="Foto de ' + p["nome"] + '" width="720" height="900">'
            '<div class="socio-info">'
            '<h2 class="socio-nome">' + p["nome"] + "</h2>"
            '<p class="socio-oab">' + p["papel"] + ", " + p["oab"] + "</p>"
            + ('<ul class="socio-destaques">' + "".join("<li>" + d + "</li>" for d in p["destaques"]) + "</ul>"
               if p["destaques"] else "")
            + ('<p class="socio-bio">' + p["bio"] + "</p>" if p["bio"] else "")
            + ('<h3 class="socio-rotulo">Formação</h3><ul class="socio-formacao">'
               + "".join("<li>" + f + "</li>" for f in p["formacao"]) + "</ul>" if p["formacao"] else "")
            + '<div class="socio-acoes">'
            '<a class="btn btn-bordo" href="' + socio_whats(p) + '" target="_blank" rel="noopener">Falar com '
            + ("a " if p["papel"] == "Sócia" else "o ") + p["curto"] + "</a>"
            + ('<a class="btn btn-outline" href="' + p["linkedin"] + '" target="_blank" rel="noopener">LinkedIn</a>'
               if p["linkedin"] else "")
            + ('<a class="btn btn-outline" href="mailto:' + p["email"] + '">E-mail</a>' if p["email"] else "")
            + "</div></div></article>"
        )
    corpo = (
        page_hero(crumbs, "Sócios", "Sócios",
                  "Quem conduz os casos do escritório. Escolha com quem quer falar: a mensagem já sai com o nome de "
                  "quem vai atender você.")
        + '<section class="section socios-secao"><div class="socios-grid">' + cards + "</div></section>"
        + cta_band()
    )
    salvar("/socios/", pagina("/socios/", "Sócios | PGM Advogados",
                              "Conheça os sócios do PGM Advogados, com o registro na OAB de cada um, e fale direto "
                              "com quem vai atender você.",
                              corpo, jsonld_extra=[breadcrumb_jsonld(crumbs)] + socios_jsonld()), "0.7")


# ════════════════════════════════════════════════════════════════════════════
# ATUAÇÃO: hub + temas do art. 62 + outros temas
# ════════════════════════════════════════════════════════════════════════════

def atuacao_hub():
    crumbs = [INICIO, ATUACAO]
    corpo = (
        page_hero(crumbs, "Atuação", "Áreas de atuação",
                  "O foco do escritório são as exceções do art. 62 da CLT. Na prática, quem ocupa cargo de gestão ou "
                  "trabalha com metas costuma enfrentar outros problemas junto — e eles também são analisados.",
                  situacao="")
        + '<section class="section"><h2>Art. 62 da CLT</h2>'
        '<p class="section-lead">Quando a empresa diz que o seu cargo não tem controle de jornada.</p>'
        + temas_cards(nivel="h3")
        + '<p class="section-lead">Bancários têm regras próprias: veja a página sobre '
        '<a href="/perfis/bancario/">gerente e cargo de confiança bancário</a>.</p></section>'
        '<section class="section section-alt" id="outros-temas"><div>'
        "<h2>O que costuma vir junto</h2>"
        '<p class="section-lead">Contratos, salário, metas e saúde: situações comuns na rotina de quem ocupa cargo '
        "de gestão.</p>"
        + outros_cards(nivel="h3")
        + "</div></section>"
        + cta_band()
    )
    salvar("/atuacao/", pagina("/atuacao/", "Áreas de atuação em Direito do Trabalho | PGM Advogados",
                               "Cargo de confiança, trabalho externo e teletrabalho (art. 62 da CLT), pejotização, "
                               "equiparação salarial, assédio moral, rescisão indireta e outros temas trabalhistas.",
                               corpo, jsonld_extra=[breadcrumb_jsonld(crumbs)]), "0.9")


def pagina_tema(caminho, situacao, titulo_tag, descricao, eyebrow, h1, lead, prosa, faq, relacionados,
                veja_tambem, prioridade="0.9", outro_tema=False):
    crumbs = [INICIO, ATUACAO, (h1, caminho)]
    lateral_temas = [(u, n) for u, n in TEMAS if u != caminho]
    cta2 = None if outro_tema else ("Meu cargo se enquadra?", "/#triagem-sec")
    corpo = (
        page_hero(crumbs, eyebrow, h1, lead, situacao=situacao, cta2=cta2)
        + '<div class="page-body"><article class="prose">' + prosa
        + faq_html(faq)
        + "</article>"
        '<aside class="aside">' + aside_cta(situacao)
        + aside_links("Relação com o art. 62" if outro_tema else "Situações relacionadas", relacionados)
        + ("" if outro_tema else aside_links("Art. 62 da CLT", lateral_temas))
        + aside_links("Veja também", veja_tambem)
        + "</aside></div>"
        + cta_band()
    )
    html = pagina(caminho, titulo_tag, descricao, corpo,
                  jsonld_extra=[breadcrumb_jsonld(crumbs), faq_jsonld(faq)])
    salvar(caminho, html, prioridade)


def cargo_de_confianca():
    prosa = (
        "<h2>O que a lei diz</h2>"
        + lei("Art. 62. Não são abrangidos pelo regime previsto neste capítulo: […] II – os gerentes, assim "
              "considerados os exercentes de cargos de gestão, aos quais se equiparam, para efeito do disposto neste "
              "artigo, os diretores e chefes de departamento ou filial.<br><br>Parágrafo único. O regime previsto neste "
              "capítulo será aplicável aos empregados mencionados no inciso II deste artigo, quando o salário do cargo "
              "de confiança, compreendendo a gratificação de função, se houver, for inferior ao valor do respectivo "
              "salário efetivo acrescido de 40% (quarenta por cento).",
              "CLT, art. 62, II e parágrafo único")
        + "<p>Na prática, a exceção exige dois requisitos ao mesmo tempo: <strong>poderes de gestão de verdade</strong> "
        "e um <strong>padrão salarial pelo menos 40% acima</strong> do cargo efetivo. Faltando um deles, valem as "
        "regras comuns de jornada, com horas extras, intervalos e descanso.</p>"

        "<h2>Sinais de que o cargo existe só no papel</h2>"
        + ul(["As decisões importantes dependiam da aprovação de alguém acima.",
              "Metas, escalas e prioridades vinham prontas da diretoria ou da regional.",
              "Havia horário cobrado, mesmo sem ponto.",
              "A promoção mudou o nome do cargo, mas não mudou a rotina."])
        + fecho()
    )
    faq = [
        ("Recebo gratificação de 40%. Então não tenho direito a hora extra?",
         "A gratificação é só um dos requisitos. Sem poderes reais de gestão, o enquadramento no art. 62, II não se "
         "sustenta, mesmo com a gratificação."),
        ("Meu cargo é de gerente na carteira de trabalho. Isso encerra a discussão?",
         "Não. O que vale é a função exercida de fato, não o nome anotado."),
    ]
    pagina_tema(
        "/cargo-de-confianca/", "cargo-de-confianca",
        "Cargo de confiança e hora extra: art. 62, II da CLT | PGM Advogados",
        "O cargo de gerente não afasta, sozinho, o direito à hora extra. Veja o que o art. 62, II da CLT exige e "
        "quais sinais mostram um cargo de confiança só no papel.",
        "Art. 62, II da CLT", "Cargo de confiança e hora extra",
        "O nome do cargo não decide nada. O que afasta a hora extra é o poder real de gestão, com gratificação "
        "compatível. Quando isso falta, a jornada volta a ser controlada e as horas extras são devidas.",
        prosa, faq,
        [("/perfis/gerente-de-loja/", "Gerente de loja ou filial"),
         ("/perfis/coordenador-e-supervisor/", "Coordenador e supervisor"),
         ("/perfis/bancario/", "Gerente e cargo de confiança bancário")],
        [outro("/acumulo-e-desvio-de-funcao/"), outro("/equiparacao-salarial/"), outro("/assedio-moral/")],
    )


def trabalho_externo():
    prosa = (
        "<h2>O que a lei diz</h2>"
        + lei("Art. 62. Não são abrangidos pelo regime previsto neste capítulo: I – os empregados que exercem atividade "
              "externa incompatível com a fixação de horário de trabalho, devendo tal condição ser anotada na Carteira "
              "de Trabalho e Previdência Social e no registro de empregados.",
              "CLT, art. 62, I")
        + "<p>A palavra que decide é <strong>incompatível</strong>. Não basta o trabalho ser externo: o horário precisa "
        "ser impossível de acompanhar. Se a empresa sabia onde você estava e a que horas, a jornada era controlável.</p>"

        "<h2>Sinais de controle indireto</h2>"
        + ul(["roteiro de visitas definido pela empresa;",
              "aplicativo com check-in, GPS ou rastreamento do veículo;",
              "metas diárias com relatório no fim do dia;",
              "reuniões obrigatórias no início ou no fim do expediente."])
        + "<h2>Onde isso é comum</h2>"
        "<p>Vendedores externos, gerentes comerciais de campo, promotores e repositores, representantes com vínculo de "
        "emprego, técnicos de campo, propagandistas, motoristas e entregadores com rota definida.</p>"
        + fecho()
    )
    faq = [
        ('A carteira diz "trabalho externo". Ainda assim posso ter direito a hora extra?',
         "A anotação é uma exigência da lei, mas não basta. Se o horário podia ser acompanhado, a exceção não se aplica."),
        ("A empresa nunca me pediu para bater ponto. Isso muda alguma coisa?",
         "Não. O que importa é se o controle era possível, não se a empresa escolheu usar o ponto."),
    ]
    pagina_tema(
        "/trabalho-externo/", "trabalho-externo",
        "Trabalho externo e hora extra: art. 62, I da CLT | PGM Advogados",
        "Trabalhar fora da empresa não afasta a hora extra quando a jornada pode ser acompanhada. Veja quando o "
        "art. 62, I da CLT não se aplica.",
        "Art. 62, I da CLT", "Trabalho externo e hora extra",
        "Trabalhar na rua não significa trabalhar sem controle. A exceção do art. 62, I vale só quando é impossível "
        "acompanhar o horário — e roteiros, aplicativos e metas diárias costumam mostrar o contrário.",
        prosa, faq,
        [("/perfis/vendedor-externo/", "Vendedor e gerente comercial"),
         ("/perfis/representante-e-promotor/", "Promotor e representante em rota")],
        [outro("/pejotizacao/"), outro("/plr-bonus-e-comissoes/"), outro("/sobreaviso/")],
    )


def teletrabalho():
    prosa = (
        "<h2>O que a lei diz</h2>"
        + lei("Art. 62. Não são abrangidos pelo regime previsto neste capítulo: […] III – os empregados em regime de "
              "teletrabalho que prestam serviço por produção ou tarefa.",
              "CLT, art. 62, III, com a redação da Lei nº 14.442/2022")
        + "<p>Desde 2022, a lei separa dois tipos de teletrabalho. No <strong>teletrabalho por produção ou tarefa</strong>, "
        "o empregado é pago pelo que entrega e organiza o próprio tempo — esse fica fora do controle de jornada. "
        "No <strong>teletrabalho por jornada</strong>, há horário a cumprir, ainda que em casa — e as regras de jornada "
        "se aplicam. A forma do contrato importa, mas o que decide é a rotina.</p>"

        "<h2>Sinais de controle no home office</h2>"
        + ul(["login e logout em sistemas, VPN e e-mail corporativo;",
              "status on-line cobrado pelo gestor;",
              "reuniões diárias com horário fixo;",
              "cobranças por mensagem fora do expediente."])
        + '<p>Mensagens fora do horário também podem pesar, conforme a frequência e a exigência de resposta. Veja a '
        'página sobre <a href="/sobreaviso/">sobreaviso e plantão</a>.</p>'
        + fecho()
    )
    faq = [
        ("Meu contrato diz teletrabalho. Então não tenho hora extra?",
         "Depende do tipo. Se o trabalho era por jornada, há direito ao controle de horário. A exceção só alcança o "
         "teletrabalho por produção ou tarefa."),
        ("Trabalho em modelo híbrido. Como fica?",
         "A lógica é a mesma: dias em casa com horário a cumprir são jornada controlável, assim como os dias no escritório."),
    ]
    pagina_tema(
        "/teletrabalho/", "teletrabalho",
        "Home office e hora extra: teletrabalho e o art. 62, III da CLT | PGM Advogados",
        "Desde a Lei 14.442/2022, só o teletrabalho por produção ou tarefa fica fora do controle de jornada. "
        "Entenda quando o home office tem hora extra.",
        "Art. 62, III da CLT", "Home office e hora extra",
        "Desde 2022, a lei separa dois tipos de teletrabalho. Quem trabalha por jornada continua com direito ao "
        "controle de horário. Só o teletrabalho por produção ou tarefa fica fora dele.",
        prosa, faq,
        [("/perfis/home-office/", "Profissional em home office")],
        [outro("/sobreaviso/"), outro("/burnout-e-doenca-ocupacional/"), outro("/assedio-moral/")],
    )


# ── Outros temas ────────────────────────────────────────────────────────────

def pagina_outro(url, titulo_tag, descricao, h1, lead, prosa, faq, art62, veja_tambem):
    t = next(t for t in OUTROS_TEMAS if t["url"] == url)
    situacao = url.strip("/")
    pagina_tema(url, situacao, titulo_tag, descricao, t["tag"], h1, lead, prosa, faq,
                art62, veja_tambem, prioridade="0.8", outro_tema=True)


def outros_temas():
    # Pejotização ─────────────────────────────────────────────────────────────
    pagina_outro(
        "/pejotizacao/",
        "Pejotização: contratado como PJ, tratado como empregado | PGM Advogados",
        "Contratado por CNPJ, mas com chefe, horário e exclusividade? Entenda quando a pejotização pode levar ao "
        "reconhecimento do vínculo de emprego e o que está em discussão no STF.",
        "Pejotização e vínculo de emprego",
        "Quando a empresa contrata por CNPJ, mas cobra horário, dá ordens e exige exclusividade, a relação pode ser de "
        "emprego. O que decide são os fatos, não o contrato.",
        "<h2>O que a lei diz</h2>"
        + lei("Art. 3º Considera-se empregado toda pessoa física que prestar serviços de natureza não eventual a "
              "empregador, sob a dependência deste e mediante salário.", "CLT, art. 3º")
        + "<p>Quando esses elementos estão presentes — trabalho pessoal, contínuo, subordinado e pago —, a forma do "
        "contrato não afasta a relação de emprego. O art. 9º da CLT considera nulos os atos praticados para "
        "desvirtuar, impedir ou fraudar a aplicação da lei trabalhista.</p>"
        "<h2>Sinais comuns</h2>"
        + ul(["horário definido e cobrado pela empresa;",
              "um gestor que dá ordens e avalia o seu trabalho;",
              "impossibilidade de mandar outra pessoa no seu lugar;",
              "valor fixo todo mês, pago contra nota fiscal;",
              "a mesma função de quem é registrado — ou a mesma que você tinha antes, como CLT."])
        + "<h2>Gerentes e comerciais contratados como PJ</h2>"
        "<p>A prática é comum em cargos de gestão e na área comercial. Quando o vínculo é reconhecido, entram em "
        "discussão os direitos de qualquer empregado — e, conforme a rotina, também a jornada e as horas extras, pelas "
        'regras do <a href="/cargo-de-confianca/">art. 62 da CLT</a>.</p>'
        "<h2>O tema no STF</h2>"
        "<p>O Supremo Tribunal Federal discute a validade desses contratos e qual Justiça deve julgá-los no Tema 1.389 "
        "de repercussão geral. Até dezembro de 2026, o julgamento não havia terminado, e a discussão afeta o andamento "
        "de parte dos processos sobre o assunto. Isso é considerado na análise de cada caso.</p>"
        + fecho(),
        [("Abri uma empresa ou um MEI a pedido do contratante. Isso impede o reconhecimento do vínculo?",
          "Não necessariamente. O que se analisa é como o trabalho era feito no dia a dia, não o tipo de contrato ou de "
          "empresa aberta."),
         ("Ainda presto serviços como PJ. Posso buscar orientação?",
          "Pode. A conversa serve para entender a situação e os riscos. A decisão sobre o que fazer, e quando, é "
          "sempre sua.")],
        [("/cargo-de-confianca/", "Cargo de confiança"), ("/trabalho-externo/", "Trabalho externo")],
        [outro("/rescisao-indireta/"), outro("/plr-bonus-e-comissoes/"), ("/perfis/representante-e-promotor/",
                                                                          "Promotor e representante em rota")],
    )

    # Financiário e bancário ─────────────────────────────────────────────────
    pagina_outro(
        "/financiario-e-bancario/",
        "Financiário e enquadramento como bancário: jornada de 6 horas | PGM Advogados",
        "Quem trabalha em financeira ou em empresa ligada a um banco pode ter direito às regras dos bancários, como a "
        "jornada de seis horas. Veja o que dizem a CLT e o TST.",
        "Financiário e enquadramento como bancário",
        "Quem trabalha em financeira, empresa de crédito ou empresa do grupo de um banco pode ter direito às mesmas "
        "regras dos bancários, como a jornada de seis horas.",
        "<h2>O que diz a jurisprudência</h2>"
        + lei("As empresas de crédito, financiamento ou investimento, também denominadas financeiras, equiparam-se aos "
              "estabelecimentos bancários para os efeitos do art. 224 da CLT.", "Súmula 55 do TST")
        + "<p>O art. 224 da CLT fixa a jornada do bancário em seis horas por dia. Quando o empregado de uma financeira "
        "cumpre oito horas sem exercer cargo de confiança, a 7ª e a 8ª horas podem ser discutidas como extras. "
        "O enquadramento também pode trazer os direitos das normas coletivas da categoria.</p>"
        "<h2>Situações comuns</h2>"
        + ul(["empregado de financeira contratado com jornada de oito horas;",
              "empresa do mesmo grupo de um banco que presta serviços típicos de banco — a Súmula 239 do TST trata, "
              "por exemplo, das empresas de processamento de dados;",
              "vendas de crédito e financiamento com metas e sistemas do próprio banco;",
              "“analista” ou “consultor” que, na prática, faz o trabalho de um bancário."])
        + "<p>Nem toda empresa ligada ao setor financeiro gera o enquadramento. Cooperativas de crédito, por exemplo, "
        "não se equiparam aos bancos (OJ 379 da SDI-1 do TST), e o trabalho em correspondentes bancários depende "
        "muito de como a relação funcionava.</p>"
        "<h2>Relação com o art. 62</h2>"
        "<p>Gerentes de financeiras e de empresas do grupo costumam ser tratados como cargo de confiança. A regra é a "
        'mesma dos bancos: o que vale são as atribuições reais. Veja a página sobre <a href="/perfis/bancario/">'
        "gerente e cargo de confiança bancário</a>.</p>"
        + fecho(),
        [("Trabalho em uma financeira. Minha jornada é de seis horas?",
          "Pela Súmula 55 do TST, as financeiras se equiparam aos bancos para a jornada do art. 224 da CLT. Cargos de "
          "confiança têm regra própria, e cada contrato precisa ser analisado."),
         ("Trabalho em correspondente bancário. Sou bancário?",
          "Nem sempre. Depende de quem era o empregador, das atividades e da relação com o banco.")],
        [("/perfis/bancario/", "Gerente e cargo de confiança bancário"), ("/cargo-de-confianca/", "Cargo de confiança")],
        [outro("/plr-bonus-e-comissoes/"), outro("/equiparacao-salarial/"), outro("/assedio-moral/")],
    )

    # Equiparação salarial ─────────────────────────────────────────────────────
    pagina_outro(
        "/equiparacao-salarial/",
        "Equiparação salarial: mesmo trabalho, salário diferente | PGM Advogados",
        "Quem faz o mesmo trabalho, para a mesma empresa, no mesmo estabelecimento, pode ter direito ao mesmo salário. "
        "Veja o que diz o art. 461 da CLT.",
        "Equiparação salarial",
        "Quem faz o mesmo trabalho, para a mesma empresa, no mesmo estabelecimento, pode ter direito ao mesmo salário. "
        "A lei traz condições, e a rotina mostra se elas estão presentes.",
        "<h2>O que a lei diz</h2>"
        + lei("Art. 461. Sendo idêntica a função, a todo trabalho de igual valor, prestado ao mesmo empregador, no "
              "mesmo estabelecimento empresarial, corresponderá igual salário, sem distinção de sexo, etnia, "
              "nacionalidade ou idade.", "CLT, art. 461, caput")
        + "<p>A lei considera, entre outros pontos, a produtividade, a qualidade do trabalho e o tempo na empresa e na "
        "função. A comparação é feita com um colega específico, e o que importa são as tarefas reais, não o nome do "
        "cargo. A Lei 14.611/2023 reforçou a igualdade salarial entre mulheres e homens na mesma função.</p>"
        "<h2>Situações comuns</h2>"
        + ul(["gerentes de lojas parecidas, na mesma cidade, com salários muito diferentes;",
              "colega com o mesmo cargo e as mesmas tarefas ganhando mais;",
              "diferença salarial entre mulheres e homens na mesma função;",
              'promoção de fato sem o salário do cargo — veja <a href="/acumulo-e-desvio-de-funcao/">acúmulo e desvio '
              "de função</a>."])
        + "<h2>Em cargos de gestão</h2>"
        "<p>A diferença costuma aparecer na gratificação de função. Ela também pesa na análise do "
        '<a href="/cargo-de-confianca/">cargo de confiança</a>, que exige um padrão salarial pelo menos 40% acima do '
        "cargo efetivo.</p>"
        + fecho(),
        [("Meu colega tem o mesmo cargo na carteira. Isso basta?",
          "Não. O que se compara são as tarefas e a forma de trabalhar, não o nome do cargo. Os demais requisitos da lei "
          "também precisam estar presentes."),
         ("Posso pedir equiparação com alguém de outra cidade?",
          "Em regra, a lei exige o mesmo estabelecimento. Cada situação precisa ser analisada.")],
        [("/cargo-de-confianca/", "Cargo de confiança")],
        [outro("/acumulo-e-desvio-de-funcao/"), outro("/plr-bonus-e-comissoes/"), outro("/rescisao-indireta/")],
    )

    # Acúmulo e desvio de função ────────────────────────────────────────────────
    pagina_outro(
        "/acumulo-e-desvio-de-funcao/",
        "Acúmulo e desvio de função: quando cabe diferença salarial | PGM Advogados",
        "Assumiu as tarefas de outro cargo sem receber a mais por isso? Entenda a diferença entre acúmulo e desvio de "
        "função e quando a diferença salarial pode ser discutida.",
        "Acúmulo e desvio de função",
        "Assumiu as tarefas de outro cargo — ou de outra pessoa — sem receber a mais por isso? Em algumas situações, a "
        "diferença salarial pode ser discutida.",
        "<h2>Qual é a diferença</h2>"
        "<p>No <strong>desvio de função</strong>, o empregado é contratado para um cargo, mas passa a exercer outro, em "
        "geral mais bem pago. No <strong>acúmulo</strong>, ele continua no seu cargo e passa a fazer também as tarefas "
        "de outro.</p>"
        "<h2>O que a lei diz</h2>"
        + lei("Art. 456. […] Parágrafo único. À falta de prova ou inexistindo cláusula expressa a tal respeito, "
              "entender-se-á que o empregado se obrigou a todo e qualquer serviço compatível com a sua condição pessoal.",
              "CLT, art. 456, parágrafo único")
        + "<p>Por isso, nem todo acréscimo de tarefas gera diferença salarial. A discussão ganha força quando as novas "
        "atribuições pertencem a outro cargo, com mais responsabilidade, ou quando há plano de cargos ou norma coletiva "
        "sobre o assunto.</p>"
        "<h2>Situações comuns</h2>"
        + ul(["subgerente ou coordenador que responde pela loja ou pela área sem o salário de gerente;",
              "o “interino” que nunca é efetivado;",
              "vendedor que também faz cobrança, entrega ou gestão de equipe;",
              "analista que assume a coordenação depois da saída de alguém."])
        + "<h2>Relação com o cargo de confiança</h2>"
        "<p>Quando a empresa dá o título de gerente sem o salário correspondente, a gratificação pode não atingir o "
        'padrão exigido para o <a href="/cargo-de-confianca/">cargo de confiança</a> — e a jornada volta a ser '
        "discutida.</p>"
        + fecho(),
        [("Assumi a vaga de um colega que saiu. Tenho direito a mais?",
          "Depende das tarefas, do tempo e das regras da empresa. Pela Súmula 159 do TST, a substituição que não é "
          "meramente eventual dá direito ao salário do substituído enquanto durar."),
         ("A empresa diz que as novas tarefas fazem parte do meu cargo.",
          "É o argumento mais comum. O que se analisa é se as tarefas são compatíveis com o cargo contratado ou se "
          "pertencem, de fato, a outra função.")],
        [("/cargo-de-confianca/", "Cargo de confiança"),
         ("/perfis/coordenador-e-supervisor/", "Coordenador e supervisor")],
        [outro("/equiparacao-salarial/"), outro("/plr-bonus-e-comissoes/"), outro("/rescisao-indireta/")],
    )

    # Assédio moral ───────────────────────────────────────────────────────────
    pagina_outro(
        "/assedio-moral/",
        "Assédio moral e metas abusivas no trabalho | PGM Advogados",
        "Cobrar resultado faz parte do trabalho; humilhar, ameaçar e expor, não. Entenda quando a cobrança de metas "
        "passa do limite e pode gerar indenização.",
        "Assédio moral e metas abusivas",
        "Cobrar resultado faz parte do trabalho. Humilhar, ameaçar e expor não faz. Quando a cobrança passa do limite, "
        "pode haver direito a indenização.",
        "<h2>O que costuma caracterizar</h2>"
        "<p>O assédio moral é uma conduta abusiva e repetida, que expõe o empregado a situações humilhantes ou "
        "constrangedoras. Um episódio isolado pode ter outro tratamento; o que pesa, em geral, é a repetição e o "
        "contexto.</p>"
        + ul(["cobrança de metas com gritos, xingamentos ou ameaças de demissão;",
              "rankings expostos com ofensas ou “castigos” para quem não bate a meta;",
              "cobranças humilhantes em grupos de WhatsApp;",
              "isolamento, retirada de funções ou metas impossíveis de propósito."])
        + "<h2>O que a lei diz</h2>"
        "<p>A Constituição protege a honra e a imagem (art. 5º, X), e a CLT trata do dano extrapatrimonial nos "
        "arts. 223-A e seguintes. A Lei 14.457/2022 passou a exigir das empresas com CIPA medidas de prevenção e "
        "combate ao assédio sexual e a outras formas de violência no trabalho.</p>"
        "<h2>Gestores dos dois lados</h2>"
        "<p>Gerentes e coordenadores costumam receber a pressão de cima e ser cobrados a repassá-la à equipe. A pressão "
        "excessiva sobre quem ocupa cargo de gestão também pode ser analisada — muitas vezes junto com jornadas longas "
        'e sem controle e com o <a href="/burnout-e-doenca-ocupacional/">adoecimento</a> que elas provocam.</p>'
        + fecho(),
        [("Cobrança de meta é assédio?",
          "Não por si só. A meta faz parte do trabalho; o problema está na forma da cobrança e no seu efeito: "
          "humilhação, ameaça, exposição."),
         ("Ainda trabalho na empresa. O que posso fazer?",
          "Vale conversar com um advogado para entender a situação e as alternativas, inclusive os canais internos da "
          "empresa. A decisão sobre os próximos passos é sempre sua.")],
        [("/cargo-de-confianca/", "Cargo de confiança"), ("/perfis/gerente-de-loja/", "Gerente de loja ou filial")],
        [outro("/burnout-e-doenca-ocupacional/"), outro("/rescisao-indireta/"), outro("/plr-bonus-e-comissoes/")],
    )

    # Burnout e doença ocupacional ───────────────────────────────────────────────
    pagina_outro(
        "/burnout-e-doenca-ocupacional/",
        "Burnout e doença ocupacional: direitos do trabalhador | PGM Advogados",
        "Jornadas longas, metas e disponibilidade constante podem adoecer. Entenda quando a doença tem relação com o "
        "trabalho e quais proteções a lei prevê.",
        "Burnout e doença ocupacional",
        "Jornadas longas, metas e disponibilidade constante podem adoecer. Quando a doença tem relação com o trabalho, "
        "a lei prevê proteções específicas.",
        '<p class="nota">Antes de qualquer coisa, cuide da saúde e procure atendimento médico.</p>'
        "<h2>Quando a doença tem relação com o trabalho</h2>"
        "<p>A Lei 8.213/1991 equipara a acidente de trabalho a doença adquirida ou desencadeada pelas condições em que "
        "o trabalho é realizado (art. 20). Conforme o caso, isso pode ter reflexos como a estabilidade provisória "
        "depois do afastamento e a indenização por danos.</p>"
        "<h2>Burnout</h2>"
        "<p>A Organização Mundial da Saúde passou a tratar o burnout como fenômeno ligado ao trabalho na CID-11, em "
        "vigor desde 2022. No Brasil, a síndrome consta da lista de doenças relacionadas ao trabalho do Ministério da "
        "Saúde.</p>"
        "<h2>Situações comuns</h2>"
        + ul(["jornadas longas, sem controle e sem pausa;",
              "metas inalcançáveis e cobrança constante;",
              "acionamento à noite, nos fins de semana e nas férias;",
              'ambiente de <a href="/assedio-moral/">assédio moral</a>.'])
        + "<h2>Relação com o art. 62</h2>"
        "<p>Quem é enquadrado como cargo de confiança ou trabalho externo costuma ter as jornadas mais longas — "
        "justamente porque o horário não é controlado. A jornada real pode pesar tanto na discussão das horas extras "
        "quanto na da doença.</p>"
        + fecho(),
        [("Estou afastado pelo INSS. Posso procurar um advogado trabalhista?",
          "Pode. A conversa ajuda a entender a relação entre a doença e o trabalho e quais caminhos existem."),
         ("Preciso de laudo médico para conversar com o escritório?",
          "Não. Na conversa, o advogado explica o que é relevante no seu caso.")],
        [("/cargo-de-confianca/", "Cargo de confiança"), ("/teletrabalho/", "Home office e teletrabalho")],
        [outro("/assedio-moral/"), outro("/sobreaviso/"), outro("/rescisao-indireta/")],
    )

    # Rescisão indireta ─────────────────────────────────────────────────────────
    pagina_outro(
        "/rescisao-indireta/",
        "Rescisão indireta: a justa causa do empregador | PGM Advogados",
        "Quando a empresa comete falta grave, o empregado pode pedir o fim do contrato por culpa dela. Veja o que diz "
        "o art. 483 da CLT e por que conversar com um advogado antes de pedir demissão.",
        "Rescisão indireta",
        "Quando a empresa comete uma falta grave, o empregado pode pedir o fim do contrato por culpa dela — a chamada "
        "“justa causa do empregador”.",
        "<h2>O que a lei diz</h2>"
        + lei("Art. 483. O empregado poderá considerar rescindido o contrato e pleitear a devida indenização quando: "
              "[…] b) for tratado pelo empregador ou por seus superiores hierárquicos com rigor excessivo; […] "
              "d) não cumprir o empregador as obrigações do contrato; […]", "CLT, art. 483")
        + "<p>Reconhecida a rescisão indireta, o empregado recebe as verbas como se tivesse sido dispensado sem justa "
        "causa.</p>"
        "<h2>Situações que costumam ser discutidas</h2>"
        + ul(["salário ou FGTS atrasados ou não depositados;",
              "verbas do contrato que deixam de ser pagas, como horas extras habituais;",
              'rigor excessivo e <a href="/assedio-moral/">assédio moral</a>;',
              "exigência de tarefas alheias ao contrato ou acima das forças do empregado."])
        + "<h2>Antes de pedir demissão</h2>"
        "<p>Pedir demissão e pedir a rescisão indireta têm efeitos muito diferentes. Por isso, vale conversar com um "
        "advogado antes de tomar qualquer decisão sobre a saída. Para quem está em cargo de gestão, a falta de "
        "pagamento de horas extras e a pressão excessiva costumam aparecer juntas.</p>"
        + fecho(),
        [("Qual a diferença para o pedido de demissão?",
          "No pedido de demissão, o empregado deixa de receber verbas como a multa do FGTS e o seguro-desemprego. Na "
          "rescisão indireta, a saída é por culpa da empresa, e essas verbas são devidas."),
         ("Preciso continuar trabalhando enquanto o processo corre?",
          "Depende da situação. Em alguns casos, a lei permite que o empregado continue trabalhando até a decisão. O "
          "advogado avalia o que é mais seguro no seu caso.")],
        [("/cargo-de-confianca/", "Cargo de confiança")],
        [outro("/assedio-moral/"), outro("/pejotizacao/"), outro("/burnout-e-doenca-ocupacional/")],
    )

    # PLR, bônus e comissões ──────────────────────────────────────────────────
    pagina_outro(
        "/plr-bonus-e-comissoes/",
        "PLR, bônus e comissões não pagos | PGM Advogados",
        "PLR não paga na saída, metas alteradas, comissões estornadas e valores por fora: entenda quando a "
        "remuneração variável pode ser discutida.",
        "PLR, bônus e comissões",
        "Para gerentes e vendedores, boa parte da remuneração depende de metas. Quando as regras mudam no meio do "
        "caminho ou o pagamento não acontece, a diferença pode ser discutida.",
        "<h2>Situações comuns</h2>"
        + ul(["PLR não paga a quem saiu antes da data de distribuição;",
              "metas alteradas durante o período de apuração;",
              "comissões estornadas ou calculadas de forma diferente da combinada;",
              "bônus prometido e não pago;",
              "valores pagos “por fora”, sem aparecer no contracheque."])
        + "<h2>O que costuma pesar</h2>"
        "<p>Cada parcela tem regras próprias. As comissões integram o salário (art. 457, § 1º, da CLT) e refletem em "
        "outras verbas. Na PLR, quem sai antes da data de pagamento pode ter direito ao valor proporcional (Súmula 451 "
        "do TST), mas o acordo ou a convenção coletiva precisa ser analisado. Prêmios e bônus dependem de como foram "
        "prometidos e pagos.</p>"
        "<h2>Relação com as horas extras</h2>"
        '<p>Quando o enquadramento no <a href="/cargo-de-confianca/">art. 62</a> é afastado, a remuneração variável '
        "também entra no cálculo das horas extras, conforme as regras de cada parcela.</p>"
        + fecho(),
        [("Fui desligado antes do pagamento da PLR. Perdi o direito?",
          "Não necessariamente. Em regra, a jurisprudência admite o pagamento proporcional aos meses trabalhados, mas as "
          "regras do acordo ou da convenção precisam ser analisadas."),
         ("Recebia parte do salário por fora. Isso pode ser discutido?",
          "Pode. Valores pagos com habitualidade e sem registro podem integrar o salário, com reflexos em outras "
          "verbas.")],
        [("/perfis/vendedor-externo/", "Vendedor e gerente comercial"), ("/perfis/bancario/", "Bancários")],
        [outro("/equiparacao-salarial/"), outro("/acumulo-e-desvio-de-funcao/"), outro("/rescisao-indireta/")],
    )

    # Sobreaviso ───────────────────────────────────────────────────────────────
    pagina_outro(
        "/sobreaviso/",
        "Sobreaviso e plantão: celular ligado no descanso | PGM Advogados",
        "Ficar à disposição da empresa no descanso, com o celular ligado e a obrigação de atender, pode ser "
        "remunerado. Veja o que diz a Súmula 428 do TST.",
        "Sobreaviso e plantão",
        "Ficar à disposição da empresa no descanso, com o celular ligado e a obrigação de atender, pode ser "
        "remunerado. O que importa é o controle sobre o seu tempo.",
        "<h2>O que diz a jurisprudência</h2>"
        + lei("I – O uso de instrumentos telemáticos ou informatizados fornecidos pela empresa ao empregado, por si só, "
              "não caracteriza o regime de sobreaviso.<br>II – Considera-se em sobreaviso o empregado que, à distância e "
              "submetido a controle patronal por instrumentos telemáticos ou informatizados, permanecer em regime de "
              "plantão ou equivalente, aguardando a qualquer momento o chamado para o serviço durante o período de "
              "descanso.", "Súmula 428 do TST")
        + "<p>As horas de sobreaviso são pagas à razão de um terço do salário-hora normal, por aplicação do art. 244, "
        "§ 2º, da CLT. Se o empregado é chamado e trabalha, aquele tempo passa a ser jornada.</p>"
        "<h2>Situações comuns</h2>"
        + ul(["escalas de plantão com celular da empresa;",
              "gestores que precisam responder a qualquer hora;",
              "técnicos e supervisores acionados à noite e nos fins de semana;",
              "home office com exigência de resposta fora do expediente."])
        + "<h2>Relação com o art. 62</h2>"
        "<p>Muitos cargos de gestão vêm com a expectativa de estar sempre disponível. Mesmo quando a discussão principal "
        "é o enquadramento no art. 62, a disponibilidade fora do horário é um dos pontos analisados.</p>"
        + fecho(),
        [("Recebo mensagens do chefe à noite. Isso já é sobreaviso?",
          "Receber mensagens, sozinho, não basta. O que se analisa é se havia escala ou obrigação de ficar disponível e "
          "atender, sob controle da empresa."),
         ("Fui chamado durante o plantão. Como fica esse tempo?",
          "O tempo em que você efetivamente trabalhou conta como jornada e pode gerar horas extras.")],
        [("/teletrabalho/", "Home office e teletrabalho"), ("/cargo-de-confianca/", "Cargo de confiança")],
        [outro("/burnout-e-doenca-ocupacional/"), outro("/assedio-moral/"), outro("/plr-bonus-e-comissoes/")],
    )


# ════════════════════════════════════════════════════════════════════════════
# PERFIS
# ════════════════════════════════════════════════════════════════════════════

def perfis_hub():
    crumbs = [INICIO, ("Para quem é", "/perfis/")]
    corpo = (
        page_hero(crumbs, "Para quem é", "Cargos que costumam ficar fora do controle de jornada",
                  "O escritório atende profissionais em cargos que as empresas costumam enquadrar no art. 62 da CLT. "
                  "Escolha a situação mais próxima da sua.", situacao="")
        + '<section class="section">' + perfis_cards(nivel="h2")
        + '<p class="section-lead">Não encontrou o seu cargo? O que importa é a rotina, não o nome. '
        '<a href="/contato/">Conte como era o seu dia de trabalho</a>.</p></section>'
        + cta_band()
    )
    salvar("/perfis/", pagina("/perfis/", "Para quem é: cargos de gestão, externos e home office | PGM Advogados",
                              "Gerentes de loja, coordenadores, vendedores externos, promotores, profissionais em home "
                              "office e bancários: veja quando o art. 62 da CLT não afasta a hora extra.",
                              corpo, jsonld_extra=[breadcrumb_jsonld(crumbs)]), "0.8")


def pagina_perfil(slug, situacao, tema, titulo_tag, descricao, h1, lead, rotina, falha, veja_tambem):
    perfil = next(p for p in PERFIS if p["slug"] == slug)
    caminho = "/perfis/" + slug + "/"
    crumbs = [INICIO, ("Para quem é", "/perfis/"), (perfil["nome"], caminho)]
    prosa = (
        "<h2>Como costuma ser a rotina</h2>" + ul(rotina)
        + "<h2>Por que o enquadramento costuma falhar</h2><p>" + falha + "</p>"
        + fecho("Cada rotina tem detalhes próprios: quem decidia, como o horário era cobrado, o que mostram os "
                "contracheques. É isso que o advogado analisa com você na primeira conversa.")
        + '<p>Para entender a regra por trás, veja a página sobre <a href="' + tema[0] + '">' + tema[1].lower() + "</a>.</p>"
    )
    outros = [("/perfis/" + p["slug"] + "/", p["nome"]) for p in PERFIS if p["slug"] != slug][:4]
    corpo = (
        page_hero(crumbs, perfil["tag"], h1, lead, situacao=situacao)
        + '<div class="page-body"><article class="prose">' + prosa + "</article>"
        '<aside class="aside">' + aside_cta(situacao) + aside_links("O tema na lei", [tema])
        + aside_links("Outras situações", outros) + aside_links("Veja também", veja_tambem) + "</aside></div>"
        + cta_band()
    )
    salvar(caminho, pagina(caminho, titulo_tag, descricao, corpo, jsonld_extra=[breadcrumb_jsonld(crumbs)]), "0.8")


T_CARGO = ("/cargo-de-confianca/", "Cargo de confiança")
T_EXTERNO = ("/trabalho-externo/", "Trabalho externo")
T_TELE = ("/teletrabalho/", "Home office e teletrabalho")


def perfis():
    perfis_hub()

    pagina_perfil(
        "gerente-de-loja", "cargo-de-confianca", T_CARGO,
        "Gerente de loja tem direito a hora extra? | PGM Advogados",
        "Gerentes de loja e de filial costumam ser enquadrados como cargo de confiança. Veja quando a rotina mostra "
        "outra coisa e a hora extra é devida.",
        "Gerente de loja ou filial",
        "Gerentes de loja e de filial costumam ser enquadrados como cargo de confiança. Muitas vezes, a rotina mostra "
        "outra coisa: horário de abertura e fechamento, metas da regional e pouca autonomia.",
        ["abre e fecha a loja, com horário definido pela empresa;",
         "a escala da equipe segue regras da regional;",
         "metas diárias e semanais chegam prontas;",
         "grupos de WhatsApp com cobrança de resultado e de presença."],
        "Decisões de contratação, preço, estoque e escala costumam vir de cima: o gerente executa e responde a um "
        "regional. E a jornada do gerente acompanha a da loja, que a empresa conhece.",
        [outro("/assedio-moral/"), outro("/acumulo-e-desvio-de-funcao/")],
    )

    pagina_perfil(
        "coordenador-e-supervisor", "cargo-de-confianca", T_CARGO,
        "Coordenador e supervisor têm direito a hora extra? | PGM Advogados",
        "Coordenar uma equipe não transforma o cargo em cargo de confiança. Veja quando coordenadores e supervisores "
        "têm direito a horas extras.",
        "Coordenador e supervisor",
        "Coordenar uma equipe não transforma o cargo em cargo de confiança. Coordenadores e supervisores costumam "
        "executar e repassar decisões tomadas acima deles.",
        ["distribui tarefas e acompanha indicadores da equipe;",
         "reporta a um gerente, que aprova o que importa;",
         "participa de reuniões em horário fixo;",
         "cobre faltas e fica disponível no celular."],
        "O art. 62, II exige poder de gestão: decidir e representar a empresa. Quem precisa de aprovação para admitir, "
        "demitir ou punir não tem esse poder, mesmo liderando pessoas.",
        [outro("/acumulo-e-desvio-de-funcao/"), outro("/equiparacao-salarial/")],
    )

    pagina_perfil(
        "vendedor-externo", "trabalho-externo", T_EXTERNO,
        "Vendedor externo tem direito a hora extra? | PGM Advogados",
        "Vendedores e gerentes comerciais de campo costumam ser enquadrados como trabalho externo. Veja quando rota, "
        "metas e sistema de pedidos mostram controle de jornada.",
        "Vendedor e gerente comercial",
        "Vendedores e gerentes comerciais de campo costumam ser enquadrados como trabalho externo. Quando há rota, "
        "metas diárias e sistema de pedidos, a jornada pode ser acompanhada.",
        ["carteira de clientes com visitas planejadas;",
         "pedidos lançados em tablet ou sistema;",
         "reunião de equipe no início da semana ou do dia;",
         "relatório de visitas no fim do dia."],
        "O art. 62, I só vale quando o horário é impossível de acompanhar. Sistema que registra cada pedido, supervisor "
        "que cobra posição e metas com prazo diário mostram que a empresa sabia da jornada.",
        [outro("/plr-bonus-e-comissoes/"), outro("/pejotizacao/")],
    )

    pagina_perfil(
        "representante-e-promotor", "trabalho-externo", T_EXTERNO,
        "Promotor de vendas e representante em rota: hora extra | PGM Advogados",
        "Promotores, repositores e representantes com vínculo de emprego cumprem roteiros definidos pela empresa. "
        "Veja quando o trabalho externo tem hora extra.",
        "Promotor e representante em rota",
        "Promotores, repositores e representantes com vínculo de emprego cumprem roteiros definidos pela empresa. O "
        "roteiro, por si só, já indica que o horário podia ser acompanhado.",
        ["lojas e clientes do dia definidos pela empresa;",
         "fotos de gôndola ou de vitrine enviadas pelo aplicativo;",
         "check-in e check-out no aplicativo;",
         "supervisor regional que acompanha o roteiro."],
        "Com roteiro e aplicativo, a empresa sabe onde o empregado está e a que horas. Quem foi contratado como "
        "autônomo ou PJ, mas cumpria roteiro e respondia a um supervisor, pode discutir também o "
        '<a href="/pejotizacao/">vínculo de emprego</a>.',
        [outro("/pejotizacao/"), outro("/plr-bonus-e-comissoes/")],
    )

    pagina_perfil(
        "home-office", "teletrabalho", T_TELE,
        "Trabalho em home office: tenho direito a hora extra? | PGM Advogados",
        "Analistas, coordenadores e gestores em home office muitas vezes trabalham mais do que no escritório. Veja "
        "quando o teletrabalho por jornada tem hora extra.",
        "Profissional em home office",
        "Analistas e gestores em home office muitas vezes trabalham mais horas do que trabalhavam no escritório. Se o "
        "trabalho é por jornada, essas horas contam.",
        ["login logo cedo e reuniões encadeadas ao longo do dia;",
         "status on-line cobrado pelo gestor;",
         "mensagens à noite e nos fins de semana;",
         "prazos de resposta curtos, mesmo fora do horário."],
        "Desde a Lei 14.442/2022, só o teletrabalho por produção ou tarefa fica fora do controle de jornada. Quem tem "
        "horário a cumprir, mesmo em casa, está no regime comum — e, no home office, cada acesso e cada mensagem tem "
        "data e hora.",
        [outro("/sobreaviso/"), outro("/burnout-e-doenca-ocupacional/")],
    )

    pagina_perfil(
        "bancario", "bancario", T_CARGO,
        "Gerente de banco tem direito a hora extra? Art. 62 e art. 224 da CLT | PGM Advogados",
        "Bancário tem jornada de 6 horas. Gerentes e cargos de confiança podem ter 8, mas só com fidúcia real. Veja "
        "quando a 7ª e a 8ª horas e o art. 62 entram em discussão.",
        "Gerente e cargo de confiança bancário",
        "O bancário tem jornada de seis horas. Gerentes e cargos de confiança podem ter jornada de oito, mas só com "
        "fidúcia real. Já o gerente-geral de agência é tratado pelo art. 62, II.",
        ["metas individuais e da agência, com ranking;",
         "alçadas de crédito definidas pela regional ou pela superintendência;",
         "abertura e fechamento da agência e reuniões diárias;",
         "sistemas com login que registram o expediente."],
        "O bancário tem jornada de seis horas (art. 224 da CLT). Cargos de confiança bancários podem ter oito, mas só "
        "com fidúcia especial e gratificação de pelo menos um terço; sem isso, a 7ª e a 8ª horas são extras. O "
        "gerente-geral de agência é tratado pelo art. 62, II. Em todos os casos, o que vale são as atribuições reais, "
        "não o nome do cargo.",
        [outro("/plr-bonus-e-comissoes/"), outro("/assedio-moral/")],
    )


# ════════════════════════════════════════════════════════════════════════════
# INSTITUCIONAIS
# ════════════════════════════════════════════════════════════════════════════

def como_funciona():
    crumbs = [INICIO, ("Como funciona", "/como-funciona/")]
    corpo = (
        page_hero(crumbs, "Como funciona", "Como funciona o atendimento",
                  "Do primeiro contato ao fim do processo, você sabe em que etapa está e o que vem depois.", situacao="")
        + '<section class="section"><ol class="steps cinco">'
        "<li><h3>Primeiro contato</h3><p>Pelo WhatsApp ou pelo formulário. Um advogado retorna para marcar a conversa.</p></li>"
        "<li><h3>Conversa sobre a rotina</h3><p>Presencial em São Paulo ou por videochamada: você conta como era o seu dia de trabalho.</p></li>"
        "<li><h3>Análise</h3><p>O advogado diz com clareza se há base para uma ação e quais são os riscos.</p></li>"
        "<li><h3>Contratação por escrito</h3><p>As condições são explicadas e assinadas antes de qualquer providência.</p></li>"
        "<li><h3>Ação e acompanhamento</h3><p>Você é informado a cada fase do processo.</p></li>"
        "</ol></section>"
        '<div class="page-body"><article class="prose">'
        "<h2>O que levar para a primeira conversa</h2>"
        "<p>Não é preciso ter nada organizado. Traga o que tiver à mão: na conversa, o advogado diz quais documentos "
        "fazem diferença no seu caso e qual prazo se aplica a você.</p>"
        "<h2>Transparência do começo ao fim</h2>"
        "<p>As condições de contratação são apresentadas por escrito antes de qualquer providência. Durante o processo, "
        "você sabe em que fase ele está e o que vem depois. Não há como prometer prazo ou resultado; há como explicar "
        "cada etapa com clareza.</p>"
        "</article>"
        '<aside class="aside">' + aside_cta("", "Pronto para começar?",
                                           "Envie uma mensagem com o seu cargo e a sua situação. O escritório retorna para marcar a conversa.")
        + aside_links("Antes de falar com a gente", [("/perguntas-frequentes/", "Perguntas frequentes"),
                                                     ("/#triagem-sec", "Triagem em quatro perguntas")])
        + "</aside></div>"
    )
    salvar("/como-funciona/", pagina("/como-funciona/", "Como funciona o atendimento | PGM Advogados",
                                     "Primeiro contato, conversa sobre a rotina, análise, contratação por escrito e "
                                     "acompanhamento do processo. Atendimento presencial em São Paulo ou por videochamada.",
                                     corpo, jsonld_extra=[breadcrumb_jsonld(crumbs)]), "0.7")


def escritorio():
    crumbs = [INICIO, ("O escritório", "/escritorio/")]
    secao_equipe = ""
    if EQUIPE:
        secao_equipe = (
            '<section class="section section-alt"><div><h2>Sócios</h2>'
            '<p class="section-lead">Quem conduz os casos do escritório.</p>'
            + socios_mini() + '<a class="section-link" href="/socios/">Ver os sócios</a></div></section>'
        )
    corpo = (
        page_hero(crumbs, "O escritório", "Pessoa, Gomes e Moura Advogados",
                  "Advocacia trabalhista pelo trabalhador, com foco nas exceções do art. 62 da CLT.", situacao="",
                  foto="/img/escritorio/estacoes.jpg")
        + '<section class="section"><div class="sobre-grid"><div class="sobre-text">'
        "<p>São " + ANOS + " de experiência na área trabalhista. O trabalho combina análise minuciosa da prova e uma "
        "estratégia processual construída caso a caso — porque nenhuma jornada de trabalho é igual à outra.</p>"
        "<p>O escritório atua só pelo trabalhador. A maior parte dos casos envolve profissionais que a empresa "
        "enquadrou no art. 62 da CLT — cargos de confiança, trabalho externo e teletrabalho — e temas que costumam vir "
        'junto, como <a href="/pejotizacao/">pejotização</a>, <a href="/assedio-moral/">metas abusivas</a> e '
        '<a href="/plr-bonus-e-comissoes/">remuneração variável</a>.</p>'
        "<p>Atuamos com transparência e proximidade. Cada cliente acompanha, com clareza e linguagem acessível, todas "
        "as etapas do seu processo — da primeira análise à decisão final.</p>"
        "</div>"
        '<ul class="valores">'
        "<li><h3>" + ANOS + " na área trabalhista</h3><p>Experiência dedicada ao Direito do Trabalho.</p></li>"
        "<li><h3>Rigor técnico</h3><p>Teses fundamentadas na lei e na jurisprudência atual.</p></li>"
        "<li><h3>Estratégia</h3><p>Cada caso estudado como único, sem soluções de prateleira.</p></li>"
        "<li><h3>Proximidade</h3><p>Comunicação direta, honesta e sem juridiquês.</p></li>"
        "</ul></div></section>"
        + secao_equipe
        + '<section class="section"><div>'
        "<h2>Atendimento em São Paulo e a distância</h2>"
        '<p class="section-lead">Atendimento presencial em São Paulo, com hora marcada, e por videochamada para quem '
        "está em outras cidades. Endereço: " + ENDERECO_1 + " · " + ENDERECO_2 + ".</p>"
        '<a class="section-link" href="https://www.google.com/maps/search/?api=1&query=Alameda+Andr%C3%B4meda+885+Alphaville+Barueri" '
        'target="_blank" rel="noopener">Abrir no mapa</a></div></section>'
        + cta_band()
    )
    salvar("/escritorio/", pagina("/escritorio/", "O escritório | PGM Advogados",
                                  "Pessoa, Gomes e Moura Advogados: " + ANOS + " de experiência na área trabalhista, "
                                  "pelo trabalhador, com foco no art. 62 da CLT. Atendimento em São Paulo e por "
                                  "videochamada.",
                                  corpo, jsonld_extra=[breadcrumb_jsonld(crumbs)] + socios_jsonld()), "0.7")


FAQ_COMPLETO = [
    ("Sobre o seu cargo", [FAQ_CARGO, FAQ_GRATIFICACAO, FAQ_RUA, FAQ_HOME_OFFICE, FAQ_PJ]),
    ("Sobre o atendimento", [
        FAQ_PRAZO,
        ("Ainda trabalho na empresa. Posso procurar o escritório?",
         "Pode. A conversa serve para entender a situação e os riscos. A decisão sobre quando e se entrar com uma ação "
         "é sempre sua."),
        FAQ_CONVERSA,
        ("Preciso ir ao escritório?",
         "Não necessariamente. O atendimento pode ser presencial em São Paulo, com hora marcada, ou por videochamada."),
        ("O escritório pede pagamento por WhatsApp para liberar valores?",
         "Não. O escritório não pede pagamento por PIX ou transferência para liberar alvará ou valores de processo. "
         "Se receber esse tipo de mensagem, confirme pelos canais oficiais antes de qualquer coisa."),
    ]),
]


def perguntas_frequentes():
    crumbs = [INICIO, ("Perguntas frequentes", "/perguntas-frequentes/")]
    todas = [qa for _, grupo in FAQ_COMPLETO for qa in grupo]
    blocos = "".join('<h2 class="faq-grupo">' + g + "</h2>" + faq_html(qs, titulo=None) for g, qs in FAQ_COMPLETO)
    corpo = (
        page_hero(crumbs, "Dúvidas", "Perguntas frequentes",
                  "Respostas curtas para as dúvidas mais comuns sobre cargo de confiança, trabalho externo, home office "
                  "e o atendimento do escritório.", situacao="")
        + '<div class="page-body"><article class="prose">' + blocos + "</article>"
        '<aside class="aside">' + aside_cta("", "Não achou a sua dúvida?",
                                           "Conte a sua situação. Um advogado do escritório responde.")
        + aside_links("Art. 62 da CLT", TEMAS)
        + aside_links("Outros temas", [(t["url"], t["nome"]) for t in OUTROS_TEMAS[:5]] + [("/atuacao/", "Todas as áreas")])
        + "</aside></div>"
    )
    salvar("/perguntas-frequentes/", pagina(
        "/perguntas-frequentes/", "Perguntas frequentes sobre hora extra e art. 62 da CLT | PGM Advogados",
        "Cargo de confiança, trabalho externo, home office, pejotização e atendimento: respostas curtas para as dúvidas "
        "mais comuns de quem trabalha em cargo de gestão.",
        corpo, jsonld_extra=[breadcrumb_jsonld(crumbs), faq_jsonld(todas)]), "0.8")


def contato():
    crumbs = [INICIO, ("Contato", "/contato/")]
    curtos = {
        "cargo-de-confianca": "Cargo de confiança", "trabalho-externo": "Trabalho externo",
        "teletrabalho": "Home office", "bancario": "Gerente bancário", "pejotizacao": "Contratado como PJ",
        "financiario-e-bancario": "Financiário", "equiparacao-salarial": "Equiparação salarial",
        "acumulo-e-desvio-de-funcao": "Acúmulo ou desvio de função", "assedio-moral": "Assédio ou metas abusivas",
        "burnout-e-doenca-ocupacional": "Burnout ou doença", "rescisao-indireta": "Rescisão indireta",
        "plr-bonus-e-comissoes": "PLR, bônus ou comissões", "sobreaviso": "Sobreaviso ou plantão",
        "outra": "Outra situação",
    }
    art62 = ("cargo-de-confianca", "trabalho-externo", "teletrabalho", "bancario")
    chips_sit = lambda grupo: "".join(
        chip("situacao", n, curtos.get(sl, n), ' data-slug="' + sl + '"') for sl, n in SITUACOES if grupo(sl)
    )
    etapas = (
        passo("ct-situacao", "Situação", "Qual é a sua situação?",
              '<div role="radiogroup" aria-labelledby="ct-situacao">'
              '<p class="grupo-chips">Jornada e horas extras</p>'
              '<div class="chips">' + chips_sit(lambda sl: sl in art62) + "</div>"
              '<p class="grupo-chips">Outros temas</p>'
              '<div class="chips">' + chips_sit(lambda sl: sl not in art62) + "</div></div>",
              ajuda="Escolha a mais próxima. Se nenhuma servir, marque “Outra situação”.",
              exige="situacao", erro="Escolha uma situação para continuar.", nivel="h2")
        + passo("ct-vinculo", "Vínculo", "Você ainda trabalha na empresa?",
                '<div class="chips" role="radiogroup" aria-labelledby="ct-vinculo">'
                + chip("vinculo", "Ainda trabalho na empresa", "Sim, ainda trabalho lá")
                + chip("vinculo", "Saí há menos de 2 anos", "Saí há menos de dois anos")
                + chip("vinculo", "Saí há mais de 2 anos", "Saí há mais de dois anos")
                + "</div>",
                ajuda="Ajuda o advogado a preparar a conversa.", nivel="h2")
        + passo("ct-rotina", "Rotina", "Como era a sua rotina?",
                '<label class="campo"><span class="sr">Como era a sua rotina</span><textarea name="mensagem" '
                'placeholder="Horário de chegada e saída, quem aprovava suas decisões, cobranças fora do horário...">'
                "</textarea></label>",
                ajuda="Opcional. Algumas linhas já ajudam.", nivel="h2")
        + passo("ct-voce", "Você", "Sobre você",
                '<div class="campos"><label class="campo"><span>Nome</span>'
                '<input type="text" name="nome" autocomplete="name" required></label>'
                '<div class="linha">'
                '<label class="campo"><span>Cargo</span><input type="text" name="cargo" placeholder="Ex.: gerente de loja"></label>'
                '<label class="campo"><span>Cidade</span><input type="text" name="cidade" autocomplete="address-level2"></label>'
                "</div></div>",
                ajuda="Só o nome é obrigatório.", exige="nome", erro="Escreva o seu nome para continuar.", nivel="h2")
    )
    final = (
        '<div class="passo passo-final" data-rotulo="Enviar">' + ENVELOPE
        + '<h2 class="passo-titulo" tabindex="-1">Sua mensagem está pronta</h2>'
        '<p class="passo-ajuda">Confira o resumo. Ela abre no WhatsApp e só é enviada quando você confirmar por lá.</p>'
        '<dl class="resumo" id="contatoResumo"></dl>'
        '<label class="consent"><input type="checkbox" name="consentimento" required> '
        '<span>Li a <a href="/privacidade/">política de privacidade</a> e concordo em enviar estas informações ao escritório.</span></label>'
        '<p class="passo-erro" role="alert" hidden></p>'
        '<div class="acoes"><button class="btn btn-bordo" type="submit">Enviar pelo WhatsApp</button>'
        '<a class="btn btn-outline" id="formEmail" href="mailto:' + EMAIL + '">Prefiro enviar por e-mail</a></div>'
        '<p class="aviso-form">O formulário não guarda seus dados no site: ele só monta a mensagem e abre o WhatsApp ou o '
        "seu e-mail.</p>"
        "</div>"
    )
    ok = passo_ok("A conversa com o escritório abriu em outra aba, com a sua mensagem já escrita. Toque em enviar por "
                  "lá e um advogado responde para marcar a conversa.", "Começar de novo", nivel="h2")
    form = passos_form("formContato", "Conte o seu caso", "Sem cadastro", etapas + final + ok)
    corpo = (
        page_hero(crumbs, "Fale conosco", "Fale com o escritório",
                  "Conte um pouco da sua rotina. Um advogado do escritório responde para marcar a conversa.",
                  foto="/img/escritorio/recepcao.jpg")
        + '<div class="page-body"><div>' + form + "</div>"
        '<aside class="aside">'
        + ('<div class="aside-card"><h2>Quem responde</h2>' + socios_mini() + "</div>" if EQUIPE else "")
        + '<div class="aside-card"><h2>Canais oficiais</h2><ul>'
        '<li><a href="' + whats_link() + '" target="_blank" rel="noopener">WhatsApp ' + TELEFONE + "</a></li>"
        '<li><a href="tel:+5511988292796">Telefone ' + TELEFONE + "</a></li>"
        '<li><a href="mailto:' + EMAIL + '">' + EMAIL + "</a></li>"
        "</ul></div>"
        '<div class="aside-card"><h2>Atendimento</h2>'
        "<p>Presencial em São Paulo, com hora marcada, e por videochamada.</p>"
        "<p>" + ENDERECO_1 + "<br>" + ENDERECO_2 + "</p>"
        '<ul><li><a href="https://www.google.com/maps/search/?api=1&query=Alameda+Andr%C3%B4meda+885+Alphaville+Barueri" '
        'target="_blank" rel="noopener">Abrir no mapa</a></li></ul></div>'
        + aside_links("Antes de enviar", [("/#triagem-sec", "Triagem em quatro perguntas"),
                                          ("/perguntas-frequentes/", "Perguntas frequentes"),
                                          ("/aviso-de-golpe/", "Aviso de golpe")])
        + "</aside></div>"
    )
    salvar("/contato/", pagina("/contato/", "Contato | PGM Advogados — São Paulo/SP",
                               "Fale com o PGM Advogados pelo WhatsApp, telefone ou e-mail. Atendimento presencial em "
                               "São Paulo e por videochamada.",
                               corpo, jsonld_extra=[breadcrumb_jsonld(crumbs)]), "0.8")


def local(caminho, titulo_tag, descricao, h1, lead, paragrafos):
    crumbs = [INICIO, (h1, caminho)]
    corpo = (
        page_hero(crumbs, "Atendimento", h1, lead, situacao="")
        + '<div class="page-body"><article class="prose">' + "".join(paragrafos)
        + "<h2>Temas em que o escritório atua</h2>"
        + ul(['<a href="' + u + '">' + n + "</a>" for u, n in TEMAS]
             + ['<a href="/perfis/bancario/">Gerente e cargo de confiança bancário</a>']
             + ['<a href="' + t["url"] + '">' + t["nome"] + "</a>" for t in OUTROS_TEMAS])
        + "<h2>Endereço</h2><p>" + ENDERECO_1 + "<br>" + ENDERECO_2 + "</p>"
        "</article>"
        '<aside class="aside">' + aside_cta("") + aside_links("Para quem é", [("/perfis/" + p["slug"] + "/", p["nome"]) for p in PERFIS])
        + "</aside></div>"
        + cta_band()
    )
    salvar(caminho, pagina(caminho, titulo_tag, descricao, corpo, jsonld_extra=[breadcrumb_jsonld(crumbs)]), "0.6")


def locais():
    local(
        "/advogado-trabalhista-sao-paulo/",
        "Advogado trabalhista em São Paulo | PGM Advogados",
        "Advocacia trabalhista para gerentes, coordenadores, vendedores externos e profissionais em home office em "
        "São Paulo, com atendimento presencial ou por videochamada.",
        "Advogado trabalhista em São Paulo",
        "O escritório atende profissionais de São Paulo presencialmente, com hora marcada, ou por videochamada.",
        ["<h2>Atendimento presencial ou a distância</h2>"
         "<p>A primeira conversa pode ser presencial em São Paulo ou por videochamada. O envio de documentos e o "
         "acompanhamento do processo também podem ser feitos a distância, e as audiências trabalhistas, hoje, muitas "
         "vezes acontecem por videoconferência.</p>"
         "<p>O escritório atua só pelo trabalhador, com foco nas exceções do art. 62 da CLT.</p>"],
    )
    local(
        "/advogado-trabalhista-alphaville/",
        "Advogado trabalhista em Alphaville e Barueri | PGM Advogados",
        "Escritório de advocacia trabalhista em Alphaville, Barueri/SP, para gerentes, coordenadores, vendedores "
        "externos e profissionais em home office.",
        "Advogado trabalhista em Alphaville e Barueri",
        "O PGM fica no Condomínio Brascan, em Alphaville, e atende profissionais de Barueri e região com hora marcada "
        "ou por videochamada.",
        ["<h2>Para quem trabalha na região</h2>"
         "<p>Alphaville reúne sedes administrativas, centros de distribuição e equipes comerciais. São ambientes em que "
         "muitos profissionais são enquadrados como cargo de confiança ou trabalho externo — e em que a rotina nem "
         "sempre confirma esse enquadramento.</p>"
         "<p>O escritório atua só pelo trabalhador, com foco nas exceções do art. 62 da CLT.</p>"],
    )


def aviso_golpe():
    crumbs = [INICIO, ("Aviso de golpe", "/aviso-de-golpe/")]
    corpo = (
        page_hero(crumbs, "Segurança", "Aviso sobre golpes",
                  "Há golpes em que alguém se passa por advogado e pede pagamento para liberar valores de processo. "
                  "Veja como se proteger.")
        + '<div class="page-body single"><article class="prose">'
        "<h2>O que o escritório não faz</h2>"
        "<ul>"
        "<li>Não pede pagamento por PIX, boleto ou transferência para liberar alvará ou valores de processo.</li>"
        "<li>Não pede senhas, códigos recebidos por SMS ou dados bancários por mensagem.</li>"
        "<li>Não muda de número de WhatsApp sem avisar por um canal oficial.</li>"
        "</ul>"
        "<h2>Se você receber uma mensagem suspeita</h2>"
        "<ul>"
        "<li>Não pague nada e não clique em links.</li>"
        "<li>Confirme pelos canais oficiais abaixo antes de qualquer coisa.</li>"
        "<li>Guarde os prints: eles ajudam a registrar a ocorrência.</li>"
        "</ul>"
        "<h2>Canais oficiais</h2>"
        "<p>WhatsApp e telefone: " + TELEFONE + "<br>E-mail: " + EMAIL + "<br>Site: pgmadvogados.com.br</p>"
        "</article></div>"
    )
    salvar("/aviso-de-golpe/", pagina("/aviso-de-golpe/", "Aviso de golpe | PGM Advogados",
                                      "O PGM Advogados não pede pagamento por PIX ou transferência para liberar valores "
                                      "de processo. Veja como confirmar uma mensagem pelos canais oficiais.",
                                      corpo, jsonld_extra=[breadcrumb_jsonld(crumbs)]), "0.4")


def privacidade():
    crumbs = [INICIO, ("Privacidade", "/privacidade/")]
    corpo = (
        page_hero(crumbs, "LGPD", "Política de privacidade",
                  "Como o site do PGM Advogados trata as informações de quem o visita. Atualizada em 9 de dezembro de 2026.")
        + '<div class="page-body single"><article class="prose">'
        "<h2>Quem é o responsável</h2>"
        "<p>Pessoa, Gomes e Moura Advogados Associados (PGM Advogados), " + ENDERECO_1 + ", " + ENDERECO_2 + ". "
        "Contato: " + EMAIL + ".</p>"
        "<h2>O que o site coleta</h2>"
        "<p>O site não tem cadastro, não grava formulários e não usa cookies de publicidade nem ferramentas de "
        "análise de navegação.</p>"
        "<p>A triagem e o formulário de contato apenas montam uma mensagem no seu aparelho. Nada é enviado ao "
        "escritório enquanto você não confirmar o envio no WhatsApp ou no seu e-mail.</p>"
        "<h2>Quando você envia uma mensagem</h2>"
        "<p>As informações que você enviar (nome, cargo, cidade, relato da rotina) são usadas só para responder ao "
        "contato e avaliar o seu caso. Elas são guardadas pelo tempo necessário para isso e para cumprir obrigações "
        "legais e profissionais, inclusive o sigilo profissional do advogado.</p>"
        "<p>A troca de mensagens acontece no WhatsApp ou no serviço de e-mail, que têm políticas de privacidade próprias.</p>"
        "<h2>Serviços de terceiros</h2>"
        "<p>O site é hospedado no GitHub Pages, que registra dados técnicos de acesso, como endereço IP, por motivos de "
        "segurança. As fontes do site são carregadas do Google Fonts.</p>"
        "<h2>Seus direitos</h2>"
        "<p>Você pode pedir acesso, correção ou exclusão das suas informações, entre outros direitos previstos no art. 18 "
        "da Lei nº 13.709/2018 (LGPD), pelo e-mail " + EMAIL + ".</p>"
        "</article></div>"
    )
    salvar("/privacidade/", pagina("/privacidade/", "Política de privacidade | PGM Advogados",
                                   "Como o site do PGM Advogados trata informações: sem cadastro, sem cookies de "
                                   "publicidade, e mensagens enviadas só quando você confirma.",
                                   corpo, jsonld_extra=[breadcrumb_jsonld(crumbs)]), "0.3")


def pagina_404():
    corpo = (
        page_hero([INICIO, ("Página não encontrada", "/404.html")], "Erro 404", "Esta página não existe",
                  "O endereço pode ter mudado. Escolha um dos caminhos abaixo.")
        + '<section class="section">' + perfis_cards()
        + '<a class="section-link" href="/atuacao/">Ver todas as áreas de atuação</a></section>'
    )
    salvar("/404.html", pagina("/404.html", "Página não encontrada | PGM Advogados",
                               "A página procurada não existe no site do PGM Advogados.", corpo, indexar=False),
           sitemap=False)


# ════════════════════════════════════════════════════════════════════════════
# BLOG (Jekyll): layout dos artigos e página com a lista
# ════════════════════════════════════════════════════════════════════════════

def blog_layout():
    """Gera _layouts/artigo.html. Os artigos em _posts/*.md usam este layout (definido em _config.yml)."""
    crumbs = [INICIO, ("Artigos", "/artigos/"), ("{{ page.title | escape }}", "{{ page.url }}")]
    meta = ('<p class="artigo-meta">Publicado em {{ page.date | date: "%d/%m/%Y" }}'
            "{% if page.atualizado %}, atualizado em {{ page.atualizado | date: \"%d/%m/%Y\" }}{% endif %}"
            ', por {{ page.autor | default: "Equipe PGM Advogados" }}</p>')
    situacao_href = '/contato/{% if page.tema %}?situacao={{ page.tema }}{% endif %}'
    aside = (
        '<aside class="aside">'
        '<div class="aside-card aside-dark"><h2>Sua rotina parece com essa?</h2>'
        "<p>Conte como era o seu dia de trabalho. Um advogado do escritório responde para marcar a conversa.</p>"
        '<a class="btn btn-solid-light" href="' + situacao_href + '">Enviar meu caso para análise</a></div>'
        '<div class="aside-card"><h3>Mais artigos</h3><ul>'
        "{% for p in site.posts limit:6 %}{% if p.url != page.url %}"
        '<li><a href="{{ p.url }}">{{ p.title | escape }}</a></li>'
        "{% endif %}{% endfor %}"
        '<li><a href="/artigos/">Todos os artigos</a></li></ul></div>'
        + aside_links("Áreas de atuação", TEMAS + [("/atuacao/", "Todas as áreas")])
        + "</aside>"
    )
    corpo = (
        page_hero(crumbs, "Artigo", "{{ page.title | escape }}", "{{ page.description | escape }}", extra=meta)
        + '<div class="page-body"><article class="prose artigo">\n{{ content }}\n'
        '<p class="nota">Texto informativo, sem caráter de consulta. A análise de cada caso depende dos fatos e dos '
        "documentos, e é feita em conversa com um advogado.</p>"
        "</article>" + aside + "</div>"
        + cta_band()
    )
    ld = (
        '<script type="application/ld+json">{"@context":"https://schema.org","@type":"BlogPosting",'
        '"headline":{{ page.title | jsonify }},"description":{{ page.description | jsonify }},'
        '"datePublished":"{{ page.date | date_to_xmlstring }}",'
        '"dateModified":"{% if page.atualizado %}{{ page.atualizado | date_to_xmlstring }}{% else %}{{ page.date | date_to_xmlstring }}{% endif %}",'
        '"author":{"@type":"Organization","name":"PGM Advogados","url":"' + DOMINIO + '/"},'
        '"publisher":{"@type":"Organization","name":"PGM Advogados","url":"' + DOMINIO + '/",'
        '"logo":{"@type":"ImageObject","url":"' + DOMINIO + '/pgm-logo.png"}},'
        '"mainEntityOfPage":"' + DOMINIO + '{{ page.url }}","image":"' + DOMINIO + '/og-image.jpg","inLanguage":"pt-BR"}'
        "</script>"
        '<script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
        '{"@type":"ListItem","position":1,"name":"Início","item":"' + DOMINIO + '/"},'
        '{"@type":"ListItem","position":2,"name":"Artigos","item":"' + DOMINIO + '/artigos/"},'
        '{"@type":"ListItem","position":3,"name":{{ page.title | jsonify }},"item":"' + DOMINIO + '{{ page.url }}"}]}'
        "</script>"
    )
    html = pagina("{{ page.url }}", "{{ page.title | escape }} | PGM Advogados", "{{ page.description | escape }}",
                  corpo, og_titulo="{{ page.title | escape }}", og_tipo="article", liquid=True, ld_bruto=ld)
    destino = os.path.join(RAIZ, "_layouts", "artigo.html")
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w", encoding="utf-8") as f:
        f.write("{% comment %}Gerado por _fonte/gerar_site.py. Para mudar, edite o gerador e rode de novo."
                "{% endcomment %}" + html)


def artigos_index():
    crumbs = [INICIO, ("Artigos", "/artigos/")]
    lista = (
        "{% if site.posts.size > 0 %}"
        '<ul class="indice indice-artigos">'
        "{% for post in site.posts %}"
        '<li><a href="{{ post.url }}">'
        '<span class="indice-ref">{{ post.date | date: "%d/%m/%Y" }}</span>'
        '<span class="indice-texto"><h2 class="indice-nome">{{ post.title | escape }}</h2>'
        '<span class="indice-resumo">{{ post.description | escape }}</span></span></a></li>'
        "{% endfor %}"
        "</ul>"
        "{% else %}"
        '<p class="section-lead">Os primeiros artigos estão a caminho.</p>'
        "{% endif %}"
    )
    corpo = (
        page_hero(crumbs, "Artigos", "Artigos sobre direitos trabalhistas",
                  "Textos curtos sobre jornada, cargos de gestão, home office, pejotização e outros temas do Direito do "
                  "Trabalho. São informativos: não substituem a análise de um caso.", situacao="")
        + '<section class="section">' + lista + "</section>"
        + cta_band()
    )
    salvar("/artigos/", pagina("/artigos/", "Artigos sobre direitos trabalhistas | PGM Advogados",
                               "Artigos sobre hora extra, cargo de confiança, trabalho externo, home office, "
                               "pejotização e outros temas do Direito do Trabalho.",
                               corpo, jsonld_extra=[breadcrumb_jsonld(crumbs)]), "0.7", liquid=True)


# ════════════════════════════════════════════════════════════════════════════
# SEO: sitemap (com os artigos, via Liquid) e robots
# ════════════════════════════════════════════════════════════════════════════

def sitemap_e_robots(data="2026-12-09"):
    urls = "".join(
        "  <url><loc>" + DOMINIO + c + "</loc><lastmod>" + data + "</lastmod><priority>" + p + "</priority></url>\n"
        for c, p in GERADAS
    )
    posts = (
        "{% for post in site.posts %}"
        "  <url><loc>" + DOMINIO + "{{ post.url }}</loc>"
        "<lastmod>{% if post.atualizado %}{{ post.atualizado | date: \"%Y-%m-%d\" }}{% else %}{{ post.date | date: \"%Y-%m-%d\" }}{% endif %}</lastmod>"
        "<priority>0.6</priority></url>\n"
        "{% endfor %}"
    )
    with open(os.path.join(RAIZ, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(FRONT_MATTER + '<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + posts + "</urlset>\n")
    with open(os.path.join(RAIZ, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *\nAllow: /\n\nSitemap: " + DOMINIO + "/sitemap.xml\n")


if __name__ == "__main__":
    home()
    atuacao_hub()
    cargo_de_confianca()
    trabalho_externo()
    teletrabalho()
    outros_temas()
    perfis()
    como_funciona()
    escritorio()
    socios()
    perguntas_frequentes()
    contato()
    locais()
    aviso_golpe()
    privacidade()
    artigos_index()
    blog_layout()
    pagina_404()
    sitemap_e_robots()
    print(str(len(GERADAS)) + " páginas no sitemap (+ artigos) + 404 + layout do blog")
