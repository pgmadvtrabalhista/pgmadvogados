# -*- coding: utf-8 -*-
"""
Gera todas as páginas do site do PGM a partir de base.py.
Uso (na raiz do repositório):  python3 _fonte/gerar_site.py

Regras de redação (Provimento 205/2021): sem "especialista" (art. 3º, III, enquanto não houver
título informado), sem gratuidade ou valores (art. 3º, I), sem superlativos ou comparação
(art. 3º, IV), sem resultados ou casos do escritório (art. 4º, § 2º).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import (  # noqa: E402
    DOMINIO, PERFIS, SITUACOES, TEMAS, ENDERECO_1, ENDERECO_2, TELEFONE, EMAIL,
    pagina, page_hero, lei, faq_html, faq_jsonld, breadcrumb_jsonld, aside_cta, aside_links,
    cta_band, perfis_cards, whats_link,
)

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GERADAS = []  # (caminho, prioridade) para o sitemap


def salvar(caminho, html, prioridade="0.7", sitemap=True):
    if caminho == "/":
        destino = os.path.join(RAIZ, "index.html")
    elif caminho.endswith(".html"):
        destino = os.path.join(RAIZ, caminho.lstrip("/"))
    else:
        destino = os.path.join(RAIZ, caminho.strip("/"), "index.html")
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w", encoding="utf-8") as f:
        f.write(html)
    if sitemap:
        GERADAS.append((caminho, prioridade))


INICIO = ("Início", "/")

# ════════════════════════════════════════════════════════════════════════════
# HOME
# ════════════════════════════════════════════════════════════════════════════

FAQ_HOME = [
    ("Tenho cargo de confiança. Posso ter direito a hora extra?",
     "Pode. O art. 62, II da CLT só afasta o controle de jornada quando há poder real de gestão e um padrão "
     "salarial pelo menos 40% acima do cargo efetivo. O nome do cargo na carteira não decide: o que decide é a "
     "rotina."),
    ("Recebo gratificação de função. Isso basta para ser cargo de confiança?",
     "Não. A gratificação é só um dos requisitos. Sem autonomia para decidir e representar a empresa, o "
     "enquadramento não se sustenta, mesmo com a gratificação."),
    ("Trabalho na rua. A empresa diz que meu horário é livre.",
     "A exceção do trabalho externo vale só quando é impossível acompanhar o horário. Roteiro definido, "
     "aplicativo com check-in, metas diárias e reuniões fixas mostram que a jornada podia ser controlada."),
    ("Trabalho em home office. Tenho direito a hora extra?",
     "Depende do tipo de teletrabalho. Desde a Lei 14.442/2022, só o teletrabalho por produção ou tarefa fica "
     "fora do controle de jornada. Quem trabalha por jornada, mesmo em casa, tem direito ao controle de horário."),
    ("Quanto tempo tenho para entrar com uma ação?",
     "Até dois anos depois do fim do contrato. A ação alcança os últimos cinco anos trabalhados. Por isso, a "
     "verificação do prazo é a primeira coisa que o escritório faz."),
    ("Como é a primeira conversa?",
     "Você conta como era a sua rotina e mostra os documentos que tiver. O advogado diz com clareza se há base "
     "para uma ação e quais são os riscos. As condições de contratação são explicadas por escrito antes de "
     "qualquer providência."),
]

TABS = """
<div class="tabs" id="atuacaoTabs">
  <div class="tabs-list" role="tablist" aria-label="Áreas de atuação">
    <button class="tab-trigger is-active" role="tab" id="tab-i" aria-controls="panel-i" aria-selected="true" data-panel="panel-i">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M3 21h18M6 21V9l6-4 6 4v12M10 21v-4h4v4"/></svg>
      Trabalhador externo
    </button>
    <button class="tab-trigger" role="tab" id="tab-ii" aria-controls="panel-ii" aria-selected="false" tabindex="-1" data-panel="panel-ii">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M12 2l7 4v6c0 4-3 7-7 10-4-3-7-6-7-10V6l7-4z"/></svg>
      Cargo de confiança
    </button>
    <button class="tab-trigger" role="tab" id="tab-iii" aria-controls="panel-iii" aria-selected="false" tabindex="-1" data-panel="panel-iii">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M4 5h16v11H4zM2 20h20M9 16v4M15 16v4"/></svg>
      Home office / Teletrabalho
    </button>
  </div>
  <div class="tabs-panels">
    <div class="tab-panel is-active" role="tabpanel" id="panel-i" aria-labelledby="tab-i">
      <span class="panel-inciso">Art. 62, I</span>
      <h3>Trabalhador externo</h3>
      <p>Trabalhar fora da sede não significa trabalhar sem controle. Roteiros, aplicativos, metas diárias, check-ins e rastreamento revelam fiscalização da jornada, ainda que indireta — e afastam a exceção legal.</p>
      <p class="panel-question">Você estava na rua — mas estava realmente livre?</p>
      <div class="panel-ctas">
        <a class="btn btn-bordo" href="/contato/?situacao=trabalho-externo">Analisar meu caso</a>
        <a class="btn btn-outline" href="/trabalho-externo/">Entender o tema</a>
      </div>
    </div>
    <div class="tab-panel" role="tabpanel" id="panel-ii" aria-labelledby="tab-ii" hidden>
      <span class="panel-inciso">Art. 62, II</span>
      <h3>Cargo de confiança</h3>
      <p>O rótulo de "gerente" ou "coordenador" não basta. Verificamos se havia verdadeiros poderes de mando e gestão, gratificação compatível e autonomia real. Quando o cargo de confiança existe apenas no papel, a jornada extraordinária deve ser paga.</p>
      <p class="panel-question">Seu cargo era de confiança — ou só de responsabilidade?</p>
      <div class="panel-ctas">
        <a class="btn btn-bordo" href="/contato/?situacao=cargo-de-confianca">Analisar meu caso</a>
        <a class="btn btn-outline" href="/cargo-de-confianca/">Entender o tema</a>
      </div>
    </div>
    <div class="tab-panel" role="tabpanel" id="panel-iii" aria-labelledby="tab-iii" hidden>
      <span class="panel-inciso">Art. 62, III</span>
      <h3>Home office / Teletrabalho</h3>
      <p>No home office, o controle muitas vezes é ainda mais preciso: logins, sistemas, mensagens e prazos registram cada hora trabalhada. Desde 2022, só o teletrabalho por produção ou tarefa fica fora do controle de jornada.</p>
      <p class="panel-question">Se tudo fica registrado, por que a jornada não contaria?</p>
      <div class="panel-ctas">
        <a class="btn btn-bordo" href="/contato/?situacao=teletrabalho">Analisar meu caso</a>
        <a class="btn btn-outline" href="/teletrabalho/">Entender o tema</a>
      </div>
    </div>
  </div>
</div>
"""


def triagem_html():
    cargos = ["Gerente de loja ou filial", "Coordenador ou supervisor", "Vendedor ou gerente comercial",
              "Promotor ou representante", "Profissional em home office", "Bancário", "Outro cargo"]
    perguntas = [
        ("Havia horário cobrado, mesmo sem ponto?",
         "Mensagens de cobrança, reuniões em horário fixo, abertura e fechamento."),
        ("Suas decisões dependiam de aprovação de alguém acima?",
         "Contratar, demitir, dar desconto, mudar a escala, aprovar despesas."),
        ("Você era acionado fora do horário?",
         "Mensagens, ligações ou sistemas à noite, nos fins de semana ou nas folgas."),
        ("A empresa sabia onde você estava ao longo do dia?",
         "Aplicativo com check-in, rota definida, GPS, login em sistema."),
    ]
    opts = "".join('<option value="' + c + '">' + c + "</option>" for c in cargos)
    fs = ""
    for i, (q, hint) in enumerate(perguntas, start=1):
        fs += (
            '<fieldset data-pergunta="' + q + '"><legend>' + str(i) + ". " + q + "</legend>"
            '<p class="hint">' + hint + "</p>"
            '<div class="opcoes">'
            '<label><input type="radio" name="p' + str(i) + '" value="Sim"> Sim</label>'
            '<label><input type="radio" name="p' + str(i) + '" value="Não"> Não</label>'
            '<label><input type="radio" name="p' + str(i) + '" value="Às vezes"> Às vezes</label>'
            "</div></fieldset>"
        )
    return (
        '<form class="triagem" id="triagem" novalidate>'
        '<fieldset><legend>Qual era o seu cargo?</legend><p class="hint">Escolha o mais próximo.</p>'
        '<select name="cargo" aria-label="Cargo"><option value="">Selecione</option>' + opts + "</select></fieldset>"
        + fs
        + '<div class="triagem-acoes"><button class="btn btn-bordo" type="submit">Ver o próximo passo</button>'
        '<p class="form-erro" id="triagemErro" hidden>Responda todas as perguntas para continuar.</p></div>'
        '<div class="triagem-resultado" id="triagemResultado" hidden role="status">'
        "<p><strong>Obrigado pelas respostas.</strong> Elas ajudam o advogado a entender a sua rotina, mas não "
        "decidem nada sozinhas: o enquadramento depende dos detalhes de cada caso. Envie as respostas e um "
        "advogado do escritório retorna para marcar a conversa.</p>"
        '<a class="btn btn-bordo" id="triagemEnviar" href="#" target="_blank" rel="noopener">Enviar respostas pelo WhatsApp</a>'
        "</div>"
        '<p class="aviso-form">As respostas não ficam guardadas no site: elas só saem daqui se você tocar em enviar. '
        'Veja a <a href="/privacidade/">política de privacidade</a>.</p>'
        "</form>"
    )


RASTROS = [
    ("E-mails e mensagens", "Enviados e recebidos fora do horário, com cobranças e pedidos de retorno."),
    ("Login e VPN", "Horários de acesso a sistemas, e-mail corporativo e redes da empresa."),
    ("Aplicativos de rota", "Check-in, GPS, fotos com horário e roteiros definidos pela empresa."),
    ("Relatórios", "Fechamentos diários, planilhas e indicadores enviados com hora marcada."),
    ("Agenda e reuniões", "Convites, reuniões fixas no início ou no fim do dia, plantões."),
    ("Testemunhas", "Colegas que viviam a mesma rotina e podem contar como ela era."),
]


def home():
    rastros = "".join(
        '<div class="rastro"><span class="num">' + str(i).zfill(2) + "</span><h3>" + t + "</h3><p>" + d + "</p></div>"
        for i, (t, d) in enumerate(RASTROS, start=1)
    )
    equipe = equipe_cards()
    corpo = (
        '<section class="hero" id="inicio">'
        '<canvas id="kineticGrid" aria-hidden="true"></canvas>'
        '<div class="hero-inner">'
        '<p class="eyebrow eyebrow-light">Advocacia trabalhista · Art. 62 da CLT</p>'
        "<h1>A jornada de trabalho deixa rastros.<br><em>Nós sabemos onde encontrá-los.</em></h1>"
        '<p class="hero-sub">Gerentes, coordenadores, vendedores externos e profissionais em home office: o art. 62 '
        "da CLT só afasta a hora extra quando o cargo é de confiança de verdade ou quando a jornada não pode ser "
        "controlada.</p>"
        '<div class="hero-ctas"><a class="btn btn-solid-light" href="/contato/">Enviar meu caso para análise</a>'
        '<a class="btn btn-ghost-light" href="#triagem-sec">Meu cargo se enquadra?</a></div>'
        '<p class="hero-hint" aria-hidden="true">Mova o cursor — todo movimento deixa registro.</p>'
        "</div>"
        '<a class="scroll-cue" href="#credibilidade" aria-label="Rolar para a próxima seção"><span></span>SCROLL</a>'
        "</section>"

        '<section class="cred" id="credibilidade">'
        '<div class="cred-item"><h3>Só pelo trabalhador</h3><p>O escritório atua no polo do reclamante. Não defende empresas.</p></div>'
        '<div class="cred-item"><h3>Foco no art. 62 da CLT</h3><p>Cargo de confiança, trabalho externo e teletrabalho.</p></div>'
        '<div class="cred-item"><h3>Alphaville e videochamada</h3><p>Atendimento presencial em Barueri/SP e a distância.</p></div>'
        "</section>"

        '<section class="section" id="para-quem">'
        '<p class="eyebrow">Para quem é</p>'
        "<h2>Cargos que costumam ficar fora do controle de jornada</h2>"
        '<p class="section-lead">Escolha a situação mais próxima da sua. Cada página explica como costuma ser a rotina, '
        "por que o enquadramento falha e o que observar no seu caso.</p>"
        + perfis_cards()
        + "</section>"

        '<section class="section section-alt" id="atuacao">'
        '<div><p class="eyebrow">Nossa atuação</p>'
        "<h2>Dedicados a uma das teses mais técnicas do Direito do Trabalho</h2>"
        '<p class="section-lead">O artigo 62 da CLT exclui certos empregados do controle de jornada — trabalhadores '
        "externos, cargos de confiança e, em certas condições, quem atua em teletrabalho. Mas o enquadramento nessas "
        "exceções exige realidade, não apenas rótulo. Quando o controle da jornada existe de fato, as horas extras "
        "são devidas. É exatamente aí que atuamos.</p>"
        + TABS + "</div></section>"

        '<section class="section" id="triagem-sec">'
        '<p class="eyebrow">Triagem</p>'
        "<h2>Seu cargo se enquadra?</h2>"
        '<p class="section-lead">Quatro perguntas sobre a sua rotina. Elas não dão um diagnóstico: servem para o '
        "advogado chegar à primeira conversa já sabendo o essencial.</p>"
        + triagem_html()
        + "</section>"

        '<section class="section section-alt" id="rastros">'
        '<div><p class="eyebrow">Onde ficam os rastros</p>'
        "<h2>A jornada real aparece em registros do dia a dia</h2>"
        '<p class="section-lead">Mesmo sem cartão de ponto, o horário de trabalho deixa marcas. São elas que mostram '
        "se a jornada podia ser controlada.</p>"
        '<div class="rastros">' + rastros + "</div>"
        '<p class="rastros-nota">Guarde o que já está com você, como mensagens recebidas no seu celular. Não copie '
        "documentos sigilosos da empresa: em caso de dúvida, pergunte antes ao advogado.</p>"
        "</div></section>"

        '<section class="quote"><blockquote>"Onde há controle de jornada, há direito. Nosso trabalho é provar esse '
        'controle."</blockquote></section>'

        '<section class="section section-alt" id="metodo"><div>'
        '<p class="eyebrow">Método</p>'
        "<h2>Do primeiro contato à decisão final</h2>"
        '<ol class="steps">'
        "<li><h3>Análise do caso</h3><p>Estudo detalhado da relação de trabalho e da documentação.</p></li>"
        "<li><h3>Construção da prova</h3><p>Levantamento de registros, sistemas e testemunhas.</p></li>"
        "<li><h3>Estratégia processual</h3><p>Tese desenhada sob medida para o seu caso.</p></li>"
        "<li><h3>Acompanhamento</h3><p>Você informado, com clareza, em todas as fases.</p></li>"
        "</ol>"
        '<a class="section-link" href="/como-funciona/">Ver como funciona o atendimento →</a>'
        "</div></section>"

        '<section class="section" id="equipe">'
        '<p class="eyebrow">O escritório</p>'
        "<h2>Pessoa, Gomes e Moura Advogados</h2>"
        '<p class="section-lead">Advocacia trabalhista de rigor técnico, com análise minuciosa da prova e uma estratégia '
        "construída caso a caso — porque nenhuma jornada de trabalho é igual à outra.</p>"
        + equipe
        + '<a class="section-link" href="/escritorio/">Conhecer o escritório →</a>'
        "</section>"

        '<section class="section section-alt" id="duvidas">'
        '<div><p class="eyebrow">Dúvidas</p>'
        "<h2>Perguntas frequentes</h2>"
        + faq_html(FAQ_HOME, titulo=None)
        + '<a class="section-link" href="/perguntas-frequentes/">Ver todas as perguntas →</a>'
        "</div></section>"

        '<section class="contato" id="contato">'
        '<p class="eyebrow eyebrow-light">Fale conosco</p>'
        "<h2>Seu caso merece uma análise à altura.</h2>"
        '<p class="contato-sub">Conte como era a sua rotina. Um advogado do escritório responde para marcar a conversa.</p>'
        '<div class="hero-ctas"><a class="btn btn-solid-light btn-lg" href="/contato/">Enviar meu caso para análise</a>'
        '<a class="btn btn-ghost-light btn-lg" href="' + whats_link() + '" target="_blank" rel="noopener">Falar pelo WhatsApp</a></div>'
        '<ul class="contato-list">'
        '<li><span class="contato-label">E-mail</span><a href="mailto:' + EMAIL + '">' + EMAIL + "</a></li>"
        '<li><span class="contato-label">Telefone / WhatsApp</span><a href="tel:+5511988292796">' + TELEFONE + "</a></li>"
        '<li><span class="contato-label">Endereço</span><address>' + ENDERECO_1 + "<br>" + ENDERECO_2 + "</address></li>"
        "</ul></section>"
    )
    html = pagina(
        "/",
        "PGM Advogados — Advocacia trabalhista para cargos de gestão | Art. 62 CLT",
        "Advocacia trabalhista pelo trabalhador em cargo de confiança, trabalho externo e home office. "
        "Onde há controle de jornada, há direito. Alphaville, Barueri/SP.",
        corpo,
        jsonld_extra=[faq_jsonld(FAQ_HOME)],
        og_titulo="PGM Advogados — A jornada de trabalho deixa rastros",
    )
    salvar("/", html, "1.0")


# ════════════════════════════════════════════════════════════════════════════
# EQUIPE
# ════════════════════════════════════════════════════════════════════════════

EQUIPE = [
    # nome, OAB, título exibido, iniciais, linha extra (formação — preencher quando informada)
    # ("Lauro Moura Luiz Junior", "OAB/SP 538.842", "Advogado", "LM", ""),  # retirado por enquanto (09/12/2026)
    ("Beatriz Fernanda Moura Luz", "OAB/SP 422.939", "Advogada", "BM", ""),
    ("Lucas Pessoa Rodrigues", "OAB/SP 537.988", "Advogado", "LP", ""),
]


def equipe_cards():
    cards = ""
    for nome, oab, titulo, ini, extra in EQUIPE:
        cards += (
            '<div class="membro"><div class="iniciais" aria-hidden="true">' + ini + "</div>"
            "<h3>" + nome + "</h3>"
            '<p class="oab">' + titulo + " · " + oab + "</p>"
            + ("<p>" + extra + "</p>" if extra else "")
            + "</div>"
        )
    return '<div class="equipe-grid">' + cards + "</div>"


# ════════════════════════════════════════════════════════════════════════════
# PÁGINAS DE TEMA
# ════════════════════════════════════════════════════════════════════════════

def pagina_tema(caminho, situacao, titulo_tag, descricao, eyebrow, h1, lead, prosa, faq, relacionados):
    crumbs = [INICIO, ("Atuação", "/#atuacao"), (h1, caminho)]
    corpo = (
        page_hero(crumbs, eyebrow, h1, lead, situacao=situacao, cta2=("Meu cargo se enquadra?", "/#triagem-sec"))
        + '<div class="page-body"><article class="prose">' + prosa
        + faq_html(faq)
        + "</article>"
        '<aside class="aside">' + aside_cta(situacao) + aside_links("Situações relacionadas", relacionados)
        + aside_links("Outros temas", [(u, n) for u, n in TEMAS if u != caminho])
        + "</aside></div>"
        + cta_band()
    )
    html = pagina(caminho, titulo_tag, descricao, corpo,
                  jsonld_extra=[breadcrumb_jsonld(crumbs), faq_jsonld(faq)])
    salvar(caminho, html, "0.9")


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
        + "<p>Na prática, a exceção depende de dois requisitos ao mesmo tempo: <strong>poderes de gestão de verdade</strong> "
        "e um <strong>padrão salarial pelo menos 40% acima</strong> do cargo efetivo. Faltando um deles, o empregado volta "
        "ao regime comum de jornada, com direito a horas extras, intervalos e descanso entre jornadas.</p>"
        "<p>Em regra, é a empresa quem precisa demonstrar que o enquadramento é real.</p>"

        "<h2>Sinais de que o cargo existe só no papel</h2>"
        "<ul>"
        "<li>Você não podia admitir, demitir ou punir sem a aprovação de alguém acima.</li>"
        "<li>Metas, prioridades e escalas vinham prontas da diretoria ou da regional.</li>"
        "<li>Havia horário cobrado, mesmo sem ponto: mensagens, reuniões fixas, relatórios com hora marcada.</li>"
        "<li>Um superior no mesmo local tomava as decisões que importavam.</li>"
        "<li>A gratificação não chegava a 40% do salário do cargo efetivo, ou nem existia.</li>"
        "<li>A promoção mudou o nome do cargo, mas não mudou a rotina.</li>"
        "</ul>"

        "<h2>O que costuma servir de prova</h2>"
        "<p>A rotina real aparece em registros que a própria empresa produz:</p>"
        "<ul>"
        "<li>e-mails e mensagens com cobrança de horário ou de presença;</li>"
        "<li>organogramas, descrições de cargo e tabelas de alçada (quem aprovava o quê);</li>"
        "<li>contracheques que mostram a gratificação, ou a falta dela;</li>"
        "<li>convites de reunião e relatórios enviados com hora marcada;</li>"
        "<li>colegas que trabalharam com você e conhecem a rotina.</li>"
        "</ul>"
        '<p class="nota">Guarde o que já está com você, como mensagens recebidas no seu celular. Não copie documentos '
        "sigilosos da empresa: em caso de dúvida, pergunte antes ao advogado.</p>"

        "<h2>Prazo</h2>"
        "<p>A ação pode ser proposta até dois anos depois do fim do contrato e alcança os últimos cinco anos trabalhados. "
        "Quem ainda está na empresa também pode buscar orientação.</p>"
    )
    faq = [
        ("Recebo gratificação de 40%. Então não tenho direito a hora extra?",
         "A gratificação é só um dos requisitos. Sem poderes reais de gestão, o enquadramento no art. 62, II não se "
         "sustenta, mesmo com a gratificação."),
        ("Meu cargo é de gerente na carteira de trabalho. Isso encerra a discussão?",
         "Não. O que vale é a função exercida de fato, não o nome anotado. Em regra, cabe à empresa demonstrar que o "
         "enquadramento é real."),
        ("Tenho subordinados. Isso basta para ser cargo de confiança?",
         "Coordenar uma equipe não é o mesmo que ter poder de gestão. O que pesa é a autonomia para decidir e "
         "representar a empresa, não o número de pessoas abaixo de você."),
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

        "<h2>Formas de controle indireto</h2>"
        "<ul>"
        "<li>roteiro diário de visitas definido pela empresa;</li>"
        "<li>aplicativo com check-in, fotos com horário, GPS ou rastreamento do veículo;</li>"
        "<li>metas diárias com prazo para enviar relatório;</li>"
        "<li>reunião obrigatória no início ou no fim do dia;</li>"
        "<li>ligações e mensagens do supervisor ao longo do dia;</li>"
        "<li>tablet ou sistema de pedidos que registra o horário de cada lançamento.</li>"
        "</ul>"

        "<h2>Onde isso é comum</h2>"
        "<p>Vendedores externos, gerentes comerciais de campo, promotores e repositores, representantes com vínculo de "
        "emprego, técnicos de campo, propagandistas, motoristas e entregadores com rota definida.</p>"

        "<h2>O que costuma servir de prova</h2>"
        "<ul>"
        "<li>relatórios de visita e histórico do aplicativo;</li>"
        "<li>pedidos e notas com horário de emissão;</li>"
        "<li>mensagens do supervisor cobrando posição ou retorno;</li>"
        "<li>registros de rastreamento do carro da empresa;</li>"
        "<li>colegas de equipe que cumpriam o mesmo roteiro.</li>"
        "</ul>"
    )
    faq = [
        ('A carteira diz "trabalho externo". Ainda assim posso ter direito a hora extra?',
         "A anotação é uma exigência da lei, mas não basta. Se o horário podia ser acompanhado, a exceção não se aplica."),
        ("A empresa nunca me pediu para bater ponto. Isso muda alguma coisa?",
         "Não. O que importa é se o controle era possível, não se a empresa escolheu usar o ponto."),
        ("Eu montava o meu próprio roteiro. Ainda vale a pena analisar?",
         "Liberdade real de horário pesa a favor da empresa. Mesmo assim, metas diárias, reuniões fixas e cobranças "
         "por mensagem podem mostrar controle. Cada rotina precisa ser analisada."),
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

        "<h2>Onde o controle digital aparece</h2>"
        "<ul>"
        "<li>login e logout em sistemas, VPN e e-mail corporativo;</li>"
        "<li>status em Teams, Slack ou ferramentas parecidas, com cobrança de estar on-line;</li>"
        "<li>reuniões diárias com horário fixo;</li>"
        "<li>cobranças por mensagem fora do expediente;</li>"
        "<li>prazos curtos de resposta e relatórios de produtividade com horário.</li>"
        "</ul>"

        "<h2>Mensagens fora do horário</h2>"
        "<p>Receber uma mensagem, sozinho, não basta. O que conta é a exigência de resposta, a frequência e o controle "
        "sobre o seu tempo. A Súmula 428 do TST segue a mesma linha: o celular da empresa, por si só, não caracteriza "
        "sobreaviso; ficar à disposição, sob controle da empresa, aguardando chamado no período de descanso, caracteriza.</p>"

        "<h2>O que costuma servir de prova</h2>"
        "<ul>"
        "<li>prints de status e de mensagens com data e hora;</li>"
        "<li>e-mails enviados e recebidos fora do horário;</li>"
        "<li>convites de reunião e agendas compartilhadas;</li>"
        "<li>colegas que trabalhavam na mesma equipe.</li>"
        "</ul>"
    )
    faq = [
        ("Meu contrato diz teletrabalho. Então não tenho hora extra?",
         "Depende do tipo. Se o trabalho era por jornada, há direito ao controle de horário. A exceção só alcança o "
         "teletrabalho por produção ou tarefa."),
        ("Trabalho em modelo híbrido. Como fica?",
         "A lógica é a mesma: dias em casa com horário a cumprir são jornada controlável, assim como os dias no escritório."),
        ("Trabalho em home office desde antes de 2022. A regra nova vale para mim?",
         "A mudança vale a partir de 2022. Períodos anteriores seguem a regra antiga, que tratava o teletrabalho de "
         "forma mais ampla. Isso é analisado caso a caso."),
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


def pagina_perfil(slug, situacao, tema, titulo_tag, descricao, h1, lead, rotina, falha, observar, extra=""):
    perfil = next(p for p in PERFIS if p["slug"] == slug)
    caminho = "/perfis/" + slug + "/"
    crumbs = [INICIO, ("Para quem é", "/perfis/"), (perfil["nome"], caminho)]
    ul = lambda itens: "<ul>" + "".join("<li>" + i + "</li>" for i in itens) + "</ul>"
    prosa = (
        "<h2>Como costuma ser a rotina</h2>" + ul(rotina)
        + "<h2>Por que o enquadramento costuma falhar</h2>" + "".join("<p>" + p + "</p>" for p in falha)
        + extra
        + "<h2>O que observar no seu caso</h2>" + ul(observar)
        + '<p>Para entender a regra por trás, veja a página sobre <a href="' + tema[0] + '">' + tema[1].lower() + "</a>.</p>"
    )
    outros = [("/perfis/" + p["slug"] + "/", p["nome"]) for p in PERFIS if p["slug"] != slug][:4]
    corpo = (
        page_hero(crumbs, perfil["tag"], h1, lead, situacao=situacao)
        + '<div class="page-body"><article class="prose">' + prosa + "</article>"
        '<aside class="aside">' + aside_cta(situacao) + aside_links("O tema na lei", [tema])
        + aside_links("Outras situações", outros) + "</aside></div>"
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
         "visitas de supervisores e auditorias;",
         "grupos de WhatsApp com cobrança de resultado e de presença."],
        ["Decisões de contratação, preço, estoque e escala costumam vir de cima. O gerente executa e responde a um "
         "regional, que é quem decide de fato.",
         "Além disso, a jornada do gerente acompanha a da loja: ele chega antes de abrir e sai depois de fechar. Esse "
         "horário é conhecido pela empresa."],
        ["quem decidia contratações, demissões e advertências;",
         "se havia horário de chegada e saída cobrado;",
         "o valor da gratificação de função em relação ao salário;",
         "trabalho em domingos, feriados, inventários e balanços."],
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
        ["O art. 62, II exige poder de gestão: decidir e representar a empresa. Quem precisa de aprovação para admitir, "
         "demitir, punir ou gastar não tem esse poder, mesmo liderando pessoas.",
         "Também é comum a gratificação ficar abaixo de 40% do salário efetivo, o que por si só afasta a exceção."],
        ["a sua alçada de aprovação, por escrito;",
         "quem assinava advertências e desligamentos;",
         "o horário das reuniões e dos relatórios;",
         "o valor da gratificação no contracheque."],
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
         "pedidos lançados em tablet ou sistema, com horário;",
         "reunião de equipe no início da semana ou do dia;",
         "relatório de visitas no fim do dia;",
         "carro da empresa, às vezes com rastreador."],
        ["O art. 62, I só vale quando o horário é impossível de acompanhar. Um sistema que registra cada pedido, um "
         "supervisor que cobra posição e metas com prazo diário mostram que a empresa sabia da jornada.",
         "No caso do gerente comercial, a discussão pode envolver também o cargo de confiança, se a empresa alegar poder "
         "de gestão."],
        ["se havia aplicativo com check-in ou GPS;",
         "o horário dos primeiros e últimos pedidos do dia;",
         "reuniões e ligações obrigatórias;",
         "uso de carro ou celular da empresa."],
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
         "fotos de gôndola ou de vitrine enviadas com horário;",
         "check-in e check-out no aplicativo;",
         "supervisor regional que acompanha o roteiro."],
        ["Com roteiro e aplicativo, a empresa sabe onde o empregado está e a que horas. Isso é incompatível com a ideia "
         "de horário impossível de fixar, que é o que o art. 62, I exige.",
         "Se você foi contratado como autônomo ou PJ, mas cumpria roteiro e respondia a um supervisor, a discussão "
         "começa pelo reconhecimento do vínculo de emprego."],
        ["o aplicativo usado e o que ele registrava;",
         "o roteiro semanal e o tempo de deslocamento entre os pontos;",
         "trabalho aos sábados, domingos e feriados;",
         "a forma de contratação (CLT, autônomo ou PJ)."],
    )

    pagina_perfil(
        "home-office", "teletrabalho", T_TELE,
        "Trabalho em home office: tenho direito a hora extra? | PGM Advogados",
        "Analistas, especialistas e gestores em home office muitas vezes trabalham mais do que no escritório. Veja "
        "quando o teletrabalho por jornada tem hora extra.",
        "Profissional em home office",
        "Analistas e gestores em home office muitas vezes trabalham mais horas do que trabalhavam no escritório. Se o "
        "trabalho é por jornada, essas horas contam.",
        ["login logo cedo e reuniões encadeadas ao longo do dia;",
         "status on-line cobrado pelo gestor;",
         "mensagens à noite e nos fins de semana;",
         "prazos de resposta curtos, mesmo fora do horário."],
        ["Desde a Lei 14.442/2022, só o teletrabalho por produção ou tarefa fica fora do controle de jornada. Quem tem "
         "horário a cumprir, mesmo em casa, está no regime comum.",
         "E, no home office, o controle costuma ser mais preciso do que no escritório: cada acesso e cada mensagem tem "
         "data e hora."],
        ["o tipo de teletrabalho previsto no contrato ou no aditivo;",
         "o horário das reuniões fixas;",
         "mensagens e e-mails fora do horário, com a cobrança de resposta;",
         "ferramentas que registram atividade ou presença."],
    )

    extra_bancario = (
        "<h2>As três situações do bancário</h2>"
        '<div class="tabela-wrap"><table class="tabela">'
        "<thead><tr><th>Situação</th><th>Regra</th><th>O que se discute</th></tr></thead><tbody>"
        "<tr><td>Bancário em geral</td><td>Art. 224, caput: jornada de 6 horas</td><td>Horas além da 6ª</td></tr>"
        "<tr><td>Cargo de confiança bancário (gerente de contas, coordenador, supervisor)</td>"
        "<td>Art. 224, § 2º: 8 horas, com gratificação de pelo menos 1/3</td>"
        "<td>Se não há fidúcia especial, a 7ª e a 8ª horas são extras</td></tr>"
        "<tr><td>Gerente-geral de agência</td><td>Súmula 287 do TST: presume-se o art. 62, II</td>"
        "<td>A presunção pode ser afastada se não havia poder real de gestão na agência</td></tr>"
        "</tbody></table></div>"
        "<p>Pela Súmula 102 do TST, a função de confiança do art. 224, § 2º depende da prova das atribuições reais, "
        "não do nome do cargo.</p>"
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
         "sistemas com login que registram o início e o fim do expediente."],
        ["Muitos cargos com \"gerente\" no nome não têm poder de decisão: aprovam dentro de limites rígidos e "
         "respondem a comitês. Sem fidúcia especial, a jornada é de seis horas e a 7ª e a 8ª são extras.",
         "No caso do gerente-geral, a Súmula 287 cria uma presunção de cargo de gestão. Ela pode ser afastada quando a "
         "regional decide tudo e o gerente-geral apenas executa."],
        ["as suas alçadas de crédito e quem as definia;",
         "quem assinava contratações e desligamentos na agência;",
         "o horário de login e logout nos sistemas;",
         "o valor da gratificação de função no contracheque."],
        extra=extra_bancario,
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
        "<li><h3>Conversa sobre a rotina</h3><p>Presencial em Alphaville ou por videochamada: horários, cobranças, alçadas e salário.</p></li>"
        "<li><h3>Análise</h3><p>O advogado diz com clareza se há base para uma ação e quais são os riscos.</p></li>"
        "<li><h3>Contratação por escrito</h3><p>As condições são explicadas e assinadas antes de qualquer providência.</p></li>"
        "<li><h3>Ação e acompanhamento</h3><p>Petição, audiência, recursos e execução, com notícias a cada fase.</p></li>"
        "</ol></section>"
        '<div class="page-body"><article class="prose">'
        "<h2>Documentos que ajudam</h2>"
        "<p>Não é preciso ter tudo para a primeira conversa. Traga o que tiver:</p>"
        "<ul>"
        "<li>carteira de trabalho, inclusive a digital;</li>"
        "<li>contracheques, principalmente os que mostram a gratificação de função;</li>"
        "<li>contrato, aditivos e a comunicação de promoção;</li>"
        "<li>termo de rescisão, se você já saiu da empresa;</li>"
        "<li>descrição do cargo ou organograma, se tiver acesso;</li>"
        "<li>mensagens, e-mails e prints que mostrem horário;</li>"
        "<li>nomes de colegas que conhecem a sua rotina.</li>"
        "</ul>"
        "<h2>Prazos</h2>"
        "<p>A ação trabalhista pode ser proposta até dois anos depois do fim do contrato e alcança os últimos cinco anos "
        "trabalhados. Quem ainda está na empresa também pode buscar orientação e decidir com calma.</p>"
        "<h2>Audiências</h2>"
        "<p>Em regra, o processo tem ao menos uma audiência de instrução, hoje muitas vezes por videoconferência. O "
        "escritório prepara você antes de cada uma.</p>"
        "<h2>Quanto tempo leva</h2>"
        "<p>Depende da vara, da prova e dos recursos. Não há como prometer prazo; há como explicar cada etapa e manter "
        "você informado sobre a fase em que o processo está.</p>"
        "</article>"
        '<aside class="aside">' + aside_cta("", "Pronto para começar?",
                                           "Envie uma mensagem com o seu cargo e a sua situação. O escritório retorna para marcar a conversa.")
        + aside_links("Antes de falar com a gente", [("/perguntas-frequentes/", "Perguntas frequentes"),
                                                     ("/#triagem-sec", "Triagem em quatro perguntas")])
        + "</aside></div>"
    )
    salvar("/como-funciona/", pagina("/como-funciona/", "Como funciona o atendimento | PGM Advogados",
                                     "Primeiro contato, conversa sobre a rotina, análise, contratação por escrito e "
                                     "acompanhamento do processo. Veja também os documentos que ajudam e os prazos.",
                                     corpo, jsonld_extra=[breadcrumb_jsonld(crumbs)]), "0.7")


def escritorio():
    crumbs = [INICIO, ("O escritório", "/escritorio/")]
    pessoas = [{
        "@context": "https://schema.org", "@type": "Person", "name": nome, "jobTitle": titulo,
        "identifier": oab, "worksFor": {"@id": DOMINIO + "/#escritorio"},
    } for nome, oab, titulo, _, _ in EQUIPE]
    corpo = (
        page_hero(crumbs, "O escritório", "Pessoa, Gomes e Moura Advogados",
                  "Advocacia trabalhista pelo trabalhador, com foco nas exceções do art. 62 da CLT.", situacao="")
        + '<section class="section"><div class="sobre-grid"><div class="sobre-text">'
        "<p>O PGM Advogados nasceu da união de profissionais dedicados à advocacia trabalhista de rigor técnico. "
        "Combinamos análise minuciosa da prova e uma estratégia processual construída caso a caso — porque nenhuma "
        "jornada de trabalho é igual à outra.</p>"
        "<p>O escritório atua só pelo trabalhador. A maior parte dos casos envolve profissionais que a empresa "
        "enquadrou no art. 62 da CLT: cargos de confiança, trabalho externo e teletrabalho.</p>"
        "<p>Atuamos com transparência e proximidade. Cada cliente acompanha, com clareza e linguagem acessível, todas "
        "as etapas do seu processo — da primeira análise à decisão final.</p>"
        "</div>"
        '<ul class="valores">'
        "<li><h3>Rigor técnico</h3><p>Teses fundamentadas na lei e na jurisprudência atual.</p></li>"
        "<li><h3>Estratégia</h3><p>Cada caso estudado como único, sem soluções de prateleira.</p></li>"
        "<li><h3>Proximidade</h3><p>Comunicação direta, honesta e sem juridiquês.</p></li>"
        "</ul></div></section>"
        '<section class="section section-alt"><div><p class="eyebrow">Equipe</p><h2>Quem conduz o seu caso</h2>'
        + equipe_cards()
        + "</div></section>"
        '<section class="section"><p class="eyebrow">Onde estamos</p><h2>Alphaville, Barueri/SP</h2>'
        '<p class="section-lead">' + ENDERECO_1 + " · " + ENDERECO_2 + ". Atendimento presencial com hora marcada e "
        "por videochamada para quem está em outras cidades.</p>"
        '<a class="section-link" href="https://www.google.com/maps/search/?api=1&query=Alameda+Andr%C3%B4meda+885+Alphaville+Barueri" '
        'target="_blank" rel="noopener">Abrir no mapa →</a></section>'
        + cta_band()
    )
    salvar("/escritorio/", pagina("/escritorio/", "O escritório e a equipe | PGM Advogados",
                                  "Pessoa, Gomes e Moura Advogados: advocacia trabalhista pelo trabalhador, com foco no "
                                  "art. 62 da CLT. Conheça a equipe e o endereço em Alphaville.",
                                  corpo, jsonld_extra=[breadcrumb_jsonld(crumbs)] + pessoas), "0.7")


FAQ_COMPLETO = [
    ("Sobre o seu cargo", [
        FAQ_HOME[0], FAQ_HOME[1],
        ("Tenho subordinados. Isso basta para ser cargo de confiança?",
         "Coordenar uma equipe não é o mesmo que ter poder de gestão. O que pesa é a autonomia para decidir e "
         "representar a empresa."),
        FAQ_HOME[2], FAQ_HOME[3],
        ("Mensagens e ligações fora do horário contam?",
         "Podem contar. O que pesa é a exigência de resposta, a frequência e o controle sobre o seu tempo. Receber "
         "uma mensagem, sozinho, não basta."),
        ("Sou gerente de banco. Minha jornada é de 6 ou de 8 horas?",
         "O bancário tem jornada de 6 horas. Cargos de confiança bancários podem ter 8, mas só com fidúcia real e "
         "gratificação de pelo menos um terço. O gerente-geral de agência tem regra própria, pela Súmula 287 do TST."),
        ("Fui contratado como PJ, mas trabalhava como gerente. Posso discutir isso?",
         "Pode. O que define a relação de emprego são os fatos — pessoalidade, habitualidade, subordinação e "
         "salário —, não a forma do contrato. Nesse caso, a discussão começa pelo vínculo."),
    ]),
    ("Sobre o processo", [
        FAQ_HOME[4],
        ("Ainda trabalho na empresa. Posso procurar o escritório?",
         "Pode. A conversa serve para entender a situação e os riscos. A decisão sobre quando e se entrar com uma ação "
         "é sempre sua."),
        ("Que provas ajudam?",
         "Mensagens e e-mails com horário, registros de sistemas, roteiros, relatórios, contracheques e colegas que "
         "conheçam a rotina. Guarde o que já está com você e não copie documentos sigilosos da empresa."),
        ("Vou precisar comparecer a audiências?",
         "Em regra, sim, ao menos na audiência de instrução, hoje muitas vezes por videoconferência. O escritório "
         "prepara você antes."),
        ("Quanto tempo demora um processo trabalhista?",
         "Depende da vara, da prova e dos recursos. Não há como prometer prazo, mas há como explicar cada etapa e "
         "manter você informado."),
    ]),
    ("Sobre o atendimento", [
        FAQ_HOME[5],
        ("Preciso ir ao escritório?",
         "Não necessariamente. O atendimento pode ser presencial em Alphaville, com hora marcada, ou por videochamada."),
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
                  "e o processo trabalhista.", situacao="")
        + '<div class="page-body"><article class="prose">' + blocos + "</article>"
        '<aside class="aside">' + aside_cta("", "Não achou a sua dúvida?",
                                           "Conte a sua situação. Um advogado do escritório responde.")
        + aside_links("Temas", TEMAS) + "</aside></div>"
    )
    salvar("/perguntas-frequentes/", pagina(
        "/perguntas-frequentes/", "Perguntas frequentes sobre hora extra e art. 62 da CLT | PGM Advogados",
        "Cargo de confiança, trabalho externo, home office, prazos e audiências: respostas curtas para as dúvidas mais "
        "comuns de quem trabalha em cargo de gestão.",
        corpo, jsonld_extra=[breadcrumb_jsonld(crumbs), faq_jsonld(todas)]), "0.8")


def contato():
    crumbs = [INICIO, ("Contato", "/contato/")]
    opts = "".join('<option data-slug="' + s + '" value="' + n + '">' + n + "</option>" for s, n in SITUACOES)
    form = (
        '<form class="form" id="formContato" novalidate>'
        '<div class="linha">'
        '<label class="campo">Nome<input type="text" name="nome" autocomplete="name" required></label>'
        '<label class="campo">Cargo<input type="text" name="cargo" placeholder="Ex.: gerente de loja"></label>'
        "</div>"
        '<div class="linha">'
        '<label class="campo">Situação<select name="situacao" required><option value="">Selecione</option>' + opts + "</select></label>"
        '<label class="campo">Cidade<input type="text" name="cidade" autocomplete="address-level2"></label>'
        "</div>"
        '<label class="campo">Você ainda trabalha na empresa?<select name="vinculo">'
        '<option value="Não informado">Selecione</option>'
        '<option value="Ainda trabalho na empresa">Sim, ainda trabalho lá</option>'
        '<option value="Saí há menos de 2 anos">Não, saí há menos de dois anos</option>'
        '<option value="Saí há mais de 2 anos">Não, saí há mais de dois anos</option>'
        "</select></label>"
        '<label class="campo">Conte um pouco da sua rotina<textarea name="mensagem" '
        'placeholder="Horário de chegada e saída, quem aprovava suas decisões, cobranças fora do horário..."></textarea></label>'
        '<label class="consent"><input type="checkbox" name="consentimento" required> '
        '<span>Li a <a href="/privacidade/">política de privacidade</a> e concordo em enviar estas informações ao escritório.</span></label>'
        '<p class="form-erro" id="formErro" hidden>Preencha o nome, a situação e marque a concordância para continuar.</p>'
        '<div class="acoes"><button class="btn btn-bordo" type="submit">Enviar pelo WhatsApp</button>'
        '<a class="btn btn-outline" id="formEmail" href="mailto:' + EMAIL + '">Prefiro enviar por e-mail</a></div>'
        '<p class="aviso-form">O formulário não guarda seus dados no site: ele só monta a mensagem e abre o WhatsApp ou o '
        "seu e-mail. O envio acontece quando você confirmar.</p>"
        "</form>"
    )
    corpo = (
        page_hero(crumbs, "Fale conosco", "Fale com o escritório",
                  "Conte um pouco da sua rotina. Um advogado do escritório responde para marcar a conversa.")
        + '<div class="page-body"><div>' + form + "</div>"
        '<aside class="aside">'
        '<div class="aside-card"><h2>Canais oficiais</h2><ul>'
        '<li><a href="' + whats_link() + '" target="_blank" rel="noopener">WhatsApp ' + TELEFONE + "</a></li>"
        '<li><a href="tel:+5511988292796">Telefone ' + TELEFONE + "</a></li>"
        '<li><a href="mailto:' + EMAIL + '">' + EMAIL + "</a></li>"
        "</ul></div>"
        '<div class="aside-card"><h2>Endereço</h2><p>' + ENDERECO_1 + "<br>" + ENDERECO_2 + "</p>"
        "<p>Atendimento presencial com hora marcada e por videochamada.</p>"
        '<ul><li><a href="https://www.google.com/maps/search/?api=1&query=Alameda+Andr%C3%B4meda+885+Alphaville+Barueri" '
        'target="_blank" rel="noopener">Abrir no mapa</a></li></ul></div>'
        + aside_links("Antes de enviar", [("/#triagem-sec", "Triagem em quatro perguntas"),
                                          ("/perguntas-frequentes/", "Perguntas frequentes"),
                                          ("/aviso-de-golpe/", "Aviso de golpe")])
        + "</aside></div>"
    )
    salvar("/contato/", pagina("/contato/", "Contato | PGM Advogados — Alphaville, Barueri/SP",
                               "Fale com o PGM Advogados pelo WhatsApp, telefone ou e-mail. Atendimento presencial em "
                               "Alphaville, Barueri/SP, e por videochamada.",
                               corpo, jsonld_extra=[breadcrumb_jsonld(crumbs)]), "0.8")


def local(caminho, titulo_tag, descricao, h1, lead, paragrafos):
    crumbs = [INICIO, (h1, caminho)]
    corpo = (
        page_hero(crumbs, "Atendimento", h1, lead, situacao="")
        + '<div class="page-body"><article class="prose">' + "".join(paragrafos)
        + "<h2>Temas em que o escritório atua</h2><ul>"
        + "".join('<li><a href="' + u + '">' + n + "</a></li>" for u, n in TEMAS)
        + '<li><a href="/perfis/bancario/">Gerente e cargo de confiança bancário</a></li></ul>'
        "<h2>Endereço</h2><p>" + ENDERECO_1 + "<br>" + ENDERECO_2 + "</p>"
        "</article>"
        '<aside class="aside">' + aside_cta("") + aside_links("Para quem é", [("/perfis/" + p["slug"] + "/", p["nome"]) for p in PERFIS])
        + "</aside></div>"
        + cta_band()
    )
    salvar(caminho, pagina(caminho, titulo_tag, descricao, corpo, jsonld_extra=[breadcrumb_jsonld(crumbs)]), "0.6")


def locais():
    local(
        "/advogado-trabalhista-alphaville/",
        "Advogado trabalhista em Alphaville e Barueri | PGM Advogados",
        "Escritório de advocacia trabalhista em Alphaville, Barueri/SP, para gerentes, coordenadores, vendedores "
        "externos e profissionais em home office.",
        "Advogado trabalhista em Alphaville e Barueri",
        "O PGM fica no Condomínio Brascan, em Alphaville, e atende profissionais de Barueri e região presencialmente, "
        "com hora marcada, ou por videochamada.",
        ["<h2>Para quem trabalha na região</h2>"
         "<p>Alphaville reúne sedes administrativas, centros de distribuição e equipes comerciais. São ambientes em que "
         "muitos profissionais são enquadrados como cargo de confiança ou trabalho externo — e em que a rotina nem "
         "sempre confirma esse enquadramento.</p>"
         "<p>O escritório atua só pelo trabalhador, com foco nas exceções do art. 62 da CLT.</p>"],
    )
    local(
        "/advogado-trabalhista-sao-paulo/",
        "Advogado trabalhista para profissionais de São Paulo | PGM Advogados",
        "Advocacia trabalhista para gerentes, coordenadores, vendedores externos e profissionais em home office da "
        "cidade de São Paulo, por videochamada ou em Alphaville.",
        "Advogado trabalhista para profissionais de São Paulo",
        "O escritório atende profissionais da capital por videochamada ou presencialmente em Alphaville, na Grande "
        "São Paulo.",
        ["<h2>Atendimento a distância, do começo ao fim</h2>"
         "<p>A primeira conversa, o envio de documentos e o acompanhamento do processo podem ser feitos a distância. "
         "As audiências trabalhistas, hoje, também acontecem muitas vezes por videoconferência.</p>"
         "<p>Quem prefere conversar pessoalmente pode marcar um horário no escritório, em Alphaville.</p>"],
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
        + '<section class="section">' + perfis_cards() + "</section>"
    )
    salvar("/404.html", pagina("/404.html", "Página não encontrada | PGM Advogados",
                               "A página procurada não existe no site do PGM Advogados.", corpo, indexar=False),
           sitemap=False)


# ════════════════════════════════════════════════════════════════════════════
# SEO: sitemap e robots
# ════════════════════════════════════════════════════════════════════════════

def sitemap_e_robots(data="2026-12-09"):
    urls = "".join(
        "  <url><loc>" + DOMINIO + c + "</loc><lastmod>" + data + "</lastmod><priority>" + p + "</priority></url>\n"
        for c, p in GERADAS
    )
    with open(os.path.join(RAIZ, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    with open(os.path.join(RAIZ, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *\nAllow: /\n\nSitemap: " + DOMINIO + "/sitemap.xml\n")


if __name__ == "__main__":
    home()
    cargo_de_confianca()
    trabalho_externo()
    teletrabalho()
    perfis()
    como_funciona()
    escritorio()
    perguntas_frequentes()
    contato()
    locais()
    aviso_golpe()
    privacidade()
    pagina_404()
    sitemap_e_robots()
    print(str(len(GERADAS)) + " páginas no sitemap + 404")
