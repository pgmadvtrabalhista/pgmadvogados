# PGM Advogados — site institucional

Site estático (HTML + CSS + JS), publicado pelo GitHub Pages em https://pgmadvogados.com.br.

## Estrutura

- `index.html` — home
- `atuacao/` — áreas de atuação (hub)
- `cargo-de-confianca/`, `trabalho-externo/`, `teletrabalho/` — os três incisos do art. 62
- `pejotizacao/`, `equiparacao-salarial/`, `acumulo-e-desvio-de-funcao/`, `assedio-moral/`,
  `burnout-e-doenca-ocupacional/`, `rescisao-indireta/`, `plr-bonus-e-comissoes/`, `sobreaviso/` — outros temas
- `perfis/` — "Para quem é" e as seis páginas por cargo (inclui bancário)
- `como-funciona/`, `escritorio/`, `socios/`, `perguntas-frequentes/`, `contato/`
- `img/` — fotos dos sócios (`img/socios/`, formato 4:5) e do escritório (`img/escritorio/`)
- `advogado-trabalhista-sao-paulo/`, `advogado-trabalhista-alphaville/` — páginas locais
- `aviso-de-golpe/`, `privacidade/`, `404.html`
- `artigos/` e `_posts/` — blog (ver abaixo)
- `sitemap.xml`, `robots.txt` — SEO (o sitemap inclui os artigos automaticamente)
- `style.css`, `script.js`, imagens e `CNAME` (não apagar o CNAME: é ele que liga o domínio)
- `_config.yml`, `_layouts/` — configuração do Jekyll, usado pelo blog

## Como publicar um artigo no blog

1. No GitHub, abra a pasta `_posts` e clique em **Add file → Create new file**.
2. Dê o nome no formato `AAAA-MM-DD-palavras-do-titulo.md` (ex.: `2027-01-15-vendedor-externo-tem-hora-extra.md`).
3. Cole o conteúdo de `_fonte/modelo-artigo.md`, troque título, descrição, data e texto.
4. Clique em **Commit changes**. Em um ou dois minutos o artigo aparece em `/artigos/`, na home e no sitemap.

O texto é escrito em Markdown: `## Intertítulo`, `**negrito**`, `- item de lista`, `[texto do link](/endereco/)`.

## Como editar as páginas

As páginas são geradas por `_fonte/gerar_site.py` (textos) e `_fonte/base.py` (cabeçalho, rodapé, SEO).
A pasta `_fonte` não aparece no site publicado.

```
python3 _fonte/gerar_site.py
```

Dados ainda pendentes, em `_fonte/base.py`: `CNPJ` e `REGISTRO_OAB_SOCIEDADE`. Os sócios ficam na lista
`EQUIPE` de `_fonte/gerar_site.py` (formação, minibio, WhatsApp e e-mail individuais aparecem quando preenchidos).

O topo da home (pilha de registros e grade do fundo) e a vitrine de cargos são gerados em `_fonte/visual.py`.

Linha editorial: o site explica a regra geral e os sinais de cada situação. Provas, documentos, prazos do
caso concreto e estratégia ficam para a conversa com o advogado.

## Regras de redação (Provimento 205/2021 da OAB)

- Não usar "especialista" sem título de especialização (art. 3º, III).
- Não mencionar gratuidade, valores ou forma de pagamento (art. 3º, I).
- Não usar superlativos nem comparação com outros escritórios (art. 3º, IV).
- Não citar resultados nem casos do escritório (art. 4º, § 2º).
