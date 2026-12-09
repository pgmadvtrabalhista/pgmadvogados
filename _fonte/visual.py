# -*- coding: utf-8 -*-
"""
Peças visuais do topo do site, desenhadas em SVG pelo próprio gerador (sem React, sem build).

- chao(): a grade isométrica que fica atrás do topo das páginas. O script.js acende uma cópia
  bordô da grade por onde o mouse passa ("todo movimento deixa registro").
- pilha(): a pilha de registros da home. Parada, é um bloco fechado com o logo em cima; ao passar
  o mouse (ou tocar), se abre nas cinco camadas onde a jornada deixa rastros.

Geometria em projeção isométrica (30°), numa prancheta de 1000 x 1000.
Inspirado no hero "Syntra" (21st.dev), redesenhado para o PGM.
"""
from math import cos, sin, radians
from html import escape

ISO_X, ISO_Y = 0.866, 0.5
CX = 500
METADE, RAIO, ESPESSURA, FOLGA = 124, 14, 13, 5

# Camadas, de baixo para cima: título, horário de exemplo, trecho, lado do cartão.
CAMADAS = [
    ("Colegas de trabalho", "", "“Ele chegava antes de todo mundo e saía por último.”", "direita"),
    ("Agenda e reuniões", "07:30", "Reunião diária com a regional", "esquerda"),
    ("Sistemas e logins", "07:12", "Entrada no sistema; saída às 20:38", "direita"),
    ("Aplicativos e rotas", "08:03", "Check-in na primeira loja do roteiro", "esquerda"),
    ("Mensagens e e-mails", "22:47", "“Consegue me mandar o fechamento ainda hoje?”", "direita"),
]

N = len(CAMADAS)
TOPO_REPOUSO = [590 - i * (ESPESSURA + FOLGA) for i in range(N)]
TOPO_ABERTO = [470 + (2 - i) * 86 for i in range(N)]
DESLOCA = [a - r for a, r in zip(TOPO_ABERTO, TOPO_REPOUSO)]


def _f(n):
    return ("%.2f" % n).rstrip("0").rstrip(".")


def projeta(x, y, topo):
    return (CX + (x - y) * ISO_X, topo + (x + y) * ISO_Y)


def contorno(metade, raio, passos=10):
    r = min(raio, metade)
    c = metade - r
    pts = []
    for ox, oy, ini in ((c, c, 0), (-c, c, 90), (-c, -c, 180), (c, -c, 270)):
        for i in range(passos + 1):
            a = radians(ini + 90 * i / passos)
            pts.append((ox + r * cos(a), oy + r * sin(a)))
    return pts


def caminho(pts):
    return "M" + "L".join(_f(x) + " " + _f(y) for x, y in pts) + "Z"


def face_topo(topo, recuo=0):
    return caminho([projeta(x, y, topo) for x, y in contorno(METADE - recuo, max(RAIO - recuo, 1))])


def _casco(pontos):
    pts = sorted(set((round(x, 2), round(y, 2)) for x, y in pontos))

    def cruz(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    def monta(lista):
        out = []
        for p in lista:
            while len(out) >= 2 and cruz(out[-2], out[-1], p) <= 0:
                out.pop()
            out.append(p)
        out.pop()
        return out

    return monta(pts) + monta(list(reversed(pts)))


def corpo(topo, espessura=ESPESSURA):
    linha = contorno(METADE, RAIO)
    cima = [projeta(x, y, topo) for x, y in linha]
    baixo = [projeta(x, y, topo + espessura) for x, y in linha]
    return caminho(_casco(cima + baixo))


def ponto_face(topo, lado, u, v):
    """Ponto numa face lateral visível: u corre ao longo da face, v desce pela espessura."""
    if lado == "esquerda":
        x, y = projeta(-METADE + 2 * METADE * u, METADE, topo)
    else:
        x, y = projeta(METADE, METADE - 2 * METADE * u, topo)
    return x, y + ESPESSURA * v


def linha_no_topo(topo, y_plano, de=-0.62, ate=0.62):
    a = projeta(METADE * de, y_plano, topo)
    b = projeta(METADE * ate, y_plano, topo)
    return "M" + _f(a[0]) + " " + _f(a[1]) + "L" + _f(b[0]) + " " + _f(b[1])


def _defs():
    return (
        "<defs>"
        '<linearGradient id="pl-lado" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0" stop-color="#E9E6E0"/><stop offset="0.5" stop-color="#DCD8D1"/>'
        '<stop offset="0.5001" stop-color="#C9C3BA"/><stop offset="1" stop-color="#B9B2A8"/></linearGradient>'
        '<linearGradient id="pl-topo" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#F1EFEB"/></linearGradient>'
        '<filter id="pl-borra" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="16"/></filter>'
        "</defs>"
    )


def _lamina(i, topo):
    """Uma camada da pilha. O CSS desloca a camada em --dy quando a pilha abre."""
    partes = [
        '<g class="lamina" data-i="' + str(i) + '" style="--dy:' + str(DESLOCA[i]) + "px;--atraso:"
        + str(abs(i - 2) * 45) + 'ms">',
        '<path class="lamina-corpo" d="' + corpo(topo) + '" fill="url(#pl-lado)"/>',
        '<path class="lamina-topo" d="' + face_topo(topo) + '" fill="url(#pl-topo)"/>',
        '<path class="lamina-sulco" d="' + face_topo(topo, 9) + '" fill="none"/>',
    ]
    # Sinal na face esquerda: acende em bordô quando a camada está em destaque.
    (x1, y1), (x2, y2) = ponto_face(topo, "esquerda", 0.16, 0.5), ponto_face(topo, "esquerda", 0.3, 0.5)
    partes.append('<path class="lamina-sinal" d="M' + _f(x1) + " " + _f(y1) + "L" + _f(x2) + " " + _f(y2) + '"/>')
    if i < N - 1:
        # Pautas da ficha, deitadas no plano da camada.
        partes.append('<path class="lamina-pauta" d="' + " ".join(linha_no_topo(topo, y) for y in (-46, -16, 14, 44))
                      + '"/>')
    else:
        # Na camada de cima, o logo deitado no plano (rotate -45 + matriz isométrica).
        partes.append(
            '<image href="/pgm-logo.png" width="150" height="73" x="-75" y="-36.5" '
            'transform="translate(' + str(CX) + " " + str(topo) + ') matrix(0.866 0.5 -0.866 0.5 0 0) rotate(-45)" '
            'opacity="0.92"/>'
        )
    partes.append("</g>")
    return "".join(partes)


def _cartoes():
    """Cartões HTML que aparecem ao lado de cada camada quando a pilha abre, com o fio até a quina."""
    ponta = 0.866 * (2 * METADE - 0.586 * RAIO)
    cartoes, fios = "", ""
    for i, (titulo, hora, trecho, lado) in enumerate(CAMADAS):
        y = (TOPO_ABERTO[i] + ESPESSURA / 2) / 10  # em %
        if lado == "direita":
            x_ponta = (CX + ponta) / 10
            x_cartao = x_ponta + 3.2
            estilo = "left:" + _f(x_cartao) + "%;top:" + _f(y) + "%"
            fios += ('<line class="fio" data-i="' + str(i) + '" x1="' + _f(x_ponta * 10) + '" y1="' + _f(y * 10)
                     + '" x2="' + _f(x_cartao * 10) + '" y2="' + _f(y * 10) + '"/>'
                     + '<circle class="fio-ponto" data-i="' + str(i) + '" cx="' + _f(x_ponta * 10) + '" cy="'
                     + _f(y * 10) + '" r="3.2"/>')
        else:
            x_ponta = (CX - ponta) / 10
            x_cartao = x_ponta - 3.2
            estilo = "right:" + _f(100 - x_cartao) + "%;top:" + _f(y) + "%"
            fios += ('<line class="fio" data-i="' + str(i) + '" x1="' + _f(x_cartao * 10) + '" y1="' + _f(y * 10)
                     + '" x2="' + _f(x_ponta * 10) + '" y2="' + _f(y * 10) + '"/>'
                     + '<circle class="fio-ponto" data-i="' + str(i) + '" cx="' + _f(x_ponta * 10) + '" cy="'
                     + _f(y * 10) + '" r="3.2"/>')
        cartoes += (
            '<div class="cartao cartao-' + lado + '" data-i="' + str(i) + '" style="' + estilo + ";--ordem:"
            + str(N - 1 - i) + '">'
            "<strong>" + escape(titulo) + "</strong>"
            + ('<span class="cartao-linha">' + ('<time>' + hora + "</time> " if hora else "") + escape(trecho) + "</span>")
            + "</div>"
        )
    return cartoes, fios


def pilha():
    laminas = "".join(_lamina(i, TOPO_REPOUSO[i]) for i in range(N))
    sombra_y = TOPO_REPOUSO[0] + ESPESSURA + METADE + 6
    sombra = ('<ellipse class="pilha-sombra" cx="' + str(CX) + '" cy="' + _f(sombra_y) + '" rx="235" ry="72" '
              'fill="#5A4A44" filter="url(#pl-borra)"/>')
    cartoes, fios = _cartoes()
    lista = "".join(
        "<li><strong>" + escape(t) + "</strong><span>" + ("<time>" + h + "</time> " if h else "") + escape(x)
        + "</span></li>" for t, h, x, _ in reversed(CAMADAS)
    )
    return (
        '<div class="pilha" id="pilha">'
        '<div class="pilha-halo" aria-hidden="true"></div>'
        '<div class="pilha-inclina">'
        '<div class="pilha-flutua">'
        '<svg class="pilha-svg" viewBox="0 0 1000 1000" aria-hidden="true">' + _defs() + sombra + laminas + "</svg>"
        "</div>"
        '<svg class="pilha-fios" viewBox="0 0 1000 1000" aria-hidden="true">' + fios + "</svg>"
        '<div class="pilha-cartoes" aria-hidden="true">' + cartoes + "</div>"
        "</div>"
        '<button class="pilha-botao" type="button" aria-expanded="false" aria-controls="pilhaLista">'
        '<span class="sr">Mostrar onde a jornada deixa rastros</span></button>'
        '<p class="pilha-dica" aria-hidden="true"><span class="so-mouse">Passe o mouse sobre a pilha para ver onde '
        'ficam os rastros</span><span class="so-toque">Toque na pilha para ver onde ficam os rastros</span></p>'
        "</div>"
        '<ul class="pilha-lista" id="pilhaLista" aria-label="Onde a jornada deixa rastros">' + lista + "</ul>"
    )


def chao(id_padrao="chao"):
    """Grade isométrica do fundo + a cópia bordô vista pela 'lanterna' que segue o mouse."""
    def grade(ident, cor, espessura):
        return (
            '<svg width="100%" height="100%" aria-hidden="true"><defs>'
            '<pattern id="' + ident + '" width="84" height="48" patternUnits="userSpaceOnUse">'
            '<path d="M0 24L42 0L84 24M0 24L42 48L84 24" fill="none" stroke="' + cor + '" stroke-width="'
            + espessura + '"/></pattern></defs>'
            '<rect width="100%" height="100%" fill="url(#' + ident + ')"/></svg>'
        )
    return (
        '<div class="chao" aria-hidden="true" data-luz="off">'
        '<div class="chao-grade">' + grade(id_padrao, "#CFCAC2", "0.8") + "</div>"
        '<div class="chao-luz"><div class="chao-aceso">' + grade(id_padrao + "-aceso", "#5C0323", "1") + "</div></div>"
        "</div>"
    )


# ════════════════════════════════════════════════════════════════════════════
# Vitrine: cargos do art. 62 com um exemplo ilustrativo de cada um
# (inspirada no "Feature Constellation Showcase" do 21st.dev, sem partículas)
# ════════════════════════════════════════════════════════════════════════════

def _desenho_org():
    caixas = [(300, 62, "Diretoria"), (300, 150, "Regional"), (170, 250, "Loja A"), (300, 250, "Você"),
              (430, 250, "Loja C")]
    linhas = ('<path class="traco" d="M300 84V128M300 172V204H170V228M300 204V228M300 204H430V228"/>')
    blocos = ""
    for x, y, rot in caixas:
        classe = "caixa caixa-voce" if rot == "Você" else "caixa"
        blocos += ('<rect class="' + classe + '" x="' + str(x - 56) + '" y="' + str(y - 20) + '" width="112" height="40" rx="9"/>'
                   '<text x="' + str(x) + '" y="' + str(y + 5) + '">' + rot + "</text>")
    setas = ('<path class="traco traco-forte" d="M236 70C190 90 190 140 236 150M236 158C190 180 200 230 240 246"/>'
             '<text class="nota-desenho" x="168" y="118" text-anchor="end">decide</text>'
             '<text class="nota-desenho" x="176" y="206" text-anchor="end">aprova</text>')
    return '<g class="desenho" data-desenho="org">' + linhas + setas + blocos + "</g>"


def _desenho_rota():
    pontos = [(110, 250, "08:03"), (210, 150, "10:40"), (330, 210, "13:15"), (420, 110, "16:20"), (510, 190, "19:52")]
    d = "M" + " L".join(str(x) + " " + str(y) for x, y, _ in pontos)
    marcas = "".join(
        '<circle class="pino" cx="' + str(x) + '" cy="' + str(y) + '" r="7"/>'
        '<text class="hora-desenho" x="' + str(x) + '" y="' + str(y - 16) + '">' + h + "</text>"
        for x, y, h in pontos
    )
    return '<g class="desenho" data-desenho="rota"><path class="traco traco-forte rota" d="' + d + '"/>' + marcas + "</g>"


def _desenho_tempo(nome, blocos, marca):
    x0, x1, y = 70, 530, 200
    escala = lambda h: x0 + (h - 6) / 18 * (x1 - x0)
    eixo = '<path class="traco" d="M' + str(x0) + " " + str(y) + "H" + str(x1) + '"/>'
    for h in range(6, 25, 3):
        eixo += ('<path class="traco" d="M' + "%.1f" % escala(h) + " " + str(y - 6) + "V" + str(y + 6) + '"/>'
                 '<text class="hora-desenho" x="' + "%.1f" % escala(h) + '" y="' + str(y + 30) + '">' + str(h) + "h</text>")
    faixas = "".join(
        '<rect class="faixa' + (" faixa-alerta" if alerta else "") + '" x="' + "%.1f" % escala(a) + '" y="' + str(y - 34)
        + '" width="' + "%.1f" % (escala(b) - escala(a)) + '" height="22" rx="6"/>'
        for a, b, alerta in blocos
    )
    return '<g class="desenho" data-desenho="' + nome + '">' + eixo + faixas + marca + "</g>"


VITRINE = [
    {"slug": "gerente-de-loja", "nome": "Gerente de loja ou filial", "ref": "Art. 62, II", "desenho": "org",
     "texto": "No papel, cargo de confiança. Na rotina, horário de abertura e fechamento e metas que chegam prontas "
              "da regional.",
     "cartao": ("Regional Sul", "Hoje, 06:48", "“Preciso da loja aberta às 7h. Me manda foto quando abrir.”"),
     "selo": "Horário cobrado por mensagem"},
    {"slug": "coordenador-e-supervisor", "nome": "Coordenador e supervisor", "ref": "Art. 62, II", "desenho": "org",
     "texto": "Lidera a equipe, mas precisa da aprovação de alguém acima para contratar, demitir ou punir.",
     "cartao": ("Pedido de desligamento", "Enviado ao gerente às 09:15", "Aguardando aprovação"),
     "selo": "Sem alçada para decidir"},
    {"slug": "vendedor-externo", "nome": "Vendedor e gerente comercial", "ref": "Art. 62, I", "desenho": "rota",
     "texto": "Trabalha na rua, mas cada visita e cada pedido ficam registrados no sistema, com data e hora.",
     "cartao": ("Pedido nº 4.812", "Lançado às 19:52", "11º pedido do dia"),
     "selo": "Registro automático no sistema"},
    {"slug": "representante-e-promotor", "nome": "Promotor e representante em rota", "ref": "Art. 62, I",
     "desenho": "rota",
     "texto": "Cumpre um roteiro definido pela empresa, com check-in e foto no aplicativo em cada parada.",
     "cartao": ("Check-in na Loja Moema", "08:03, foto da gôndola enviada", "Parada 1 de 9 do roteiro"),
     "selo": "Localização registrada"},
    {"slug": "home-office", "nome": "Profissional em home office", "ref": "Art. 62, III", "desenho": "tempo-casa",
     "texto": "Trabalha de casa por jornada, com login, reuniões em horário fixo e mensagens à noite.",
     "cartao": ("Status: disponível", "On-line desde 07:58", "Última mensagem respondida às 22:47"),
     "selo": "Mensagem fora do horário"},
    {"slug": "bancario", "nome": "Gerente e cargo de confiança bancário", "ref": "Art. 62, II e art. 224",
     "desenho": "tempo-banco",
     "texto": "Jornada de oito horas ou sem controle, com alçadas definidas pela regional ou pela superintendência.",
     "cartao": ("Sistema da agência", "Login às 08:41, logout às 19:26", "Jornada do bancário: 6 horas"),
     "selo": "Registro de login e logout"},
]


def vitrine():
    itens = ""
    for i, v in enumerate(VITRINE):
        ativo = i == 0
        itens += (
            '<div class="vitrine-item' + (" is-ativo" if ativo else "") + '">'
            '<button class="vitrine-aba" type="button" role="tab" id="vt-' + str(i) + '" data-i="' + str(i)
            + '" data-desenho="' + v["desenho"] + '" aria-selected="' + ("true" if ativo else "false")
            + '" aria-controls="vitrinePalco"' + ("" if ativo else ' tabindex="-1"') + ">"
            '<span class="vitrine-nome">' + v["nome"] + "</span>"
            '<span class="vitrine-ref">' + v["ref"] + "</span></button>"
            '<div class="vitrine-desc"><div><p>' + v["texto"] + "</p>"
            '<a href="/perfis/' + v["slug"] + '/">Ver a situação completa</a></div></div>'
            "</div>"
        )
    cartoes = ""
    for i, v in enumerate(VITRINE):
        titulo, sub, corpo_ = v["cartao"]
        cartoes += (
            '<div class="vitrine-cartao' + (" is-ativo" if i == 0 else "") + '" data-i="' + str(i) + '">'
            '<span class="vitrine-selo">' + v["selo"] + "</span>"
            '<div class="vitrine-ficha"><strong>' + titulo + "</strong><span>" + sub + "</span><p>" + corpo_ + "</p></div>"
            "</div>"
        )
    desenhos = (
        _desenho_org() + _desenho_rota()
        + _desenho_tempo("tempo-casa", [(7.97, 12.5, False), (13.5, 19.7, False), (22.6, 23.1, True)],
                         '<text class="nota-desenho" x="487" y="150" text-anchor="middle">22:47</text>')
        + _desenho_tempo("tempo-banco", [(8.68, 12.5, False), (13.5, 19.43, False)],
                         '<path class="traco traco-forte" d="M170 124H323"/>'
                         '<text class="nota-desenho" x="246" y="112" text-anchor="middle">6 horas</text>')
    )
    grade = (
        '<svg class="vitrine-grade" width="100%" height="100%" aria-hidden="true"><defs>'
        '<pattern id="grade-vitrine" width="84" height="48" patternUnits="userSpaceOnUse">'
        '<path d="M0 24L42 0L84 24M0 24L42 48L84 24" fill="none" stroke="#FFFFFF" stroke-opacity="0.07" '
        'stroke-width="1"/></pattern></defs><rect width="100%" height="100%" fill="url(#grade-vitrine)"/></svg>'
    )
    return (
        '<div class="vitrine" id="vitrine">'
        '<div class="vitrine-lista" role="tablist" aria-orientation="vertical" aria-label="Cargos e exemplos">'
        '<span class="vitrine-pilula" aria-hidden="true"></span>' + itens + "</div>"
        '<div class="vitrine-palco" id="vitrinePalco" role="tabpanel" aria-labelledby="vt-0" data-desenho="org">'
        + grade
        + '<svg class="vitrine-desenho" viewBox="0 0 600 320" aria-hidden="true">' + desenhos + "</svg>"
        '<div class="vitrine-cartoes" aria-live="polite">' + cartoes + "</div>"
        '<p class="vitrine-nota">Exemplos ilustrativos, não são casos reais.</p>'
        "</div>"
        "</div>"
    )
