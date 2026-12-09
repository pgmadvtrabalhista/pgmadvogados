# PGM Advogados — site institucional

Site estático (HTML + CSS + JS), publicado pelo GitHub Pages em https://pgmadvogados.com.br.

## Estrutura

- `index.html` — home
- `cargo-de-confianca/`, `trabalho-externo/`, `teletrabalho/` — páginas dos três incisos do art. 62
- `perfis/` — "Para quem é" e as seis páginas por cargo (inclui bancário)
- `como-funciona/`, `escritorio/`, `perguntas-frequentes/`, `contato/`
- `advogado-trabalhista-alphaville/`, `advogado-trabalhista-sao-paulo/` — páginas locais
- `aviso-de-golpe/`, `privacidade/`, `404.html`
- `sitemap.xml`, `robots.txt` — SEO
- `style.css`, `script.js`, imagens e `CNAME` (não apagar o CNAME: é ele que liga o domínio)

## Como editar

As páginas são geradas por `_fonte/gerar_site.py` (textos) e `_fonte/base.py` (cabeçalho, rodapé, SEO).
A pasta `_fonte` não aparece no site publicado.

```
python3 _fonte/gerar_site.py
```

Dados ainda pendentes, em `_fonte/base.py`: `CNPJ` e `REGISTRO_OAB_SOCIEDADE`. A formação de cada
advogado vai na lista `EQUIPE` de `_fonte/gerar_site.py`. Depois de preencher, regerar e subir de novo.

## Regras de redação (Provimento 205/2021 da OAB)

- Não usar "especialista" sem título de especialização (art. 3º, III).
- Não mencionar gratuidade, valores ou forma de pagamento (art. 3º, I).
- Não usar superlativos nem comparação com outros escritórios (art. 3º, IV).
- Não citar resultados nem casos do escritório (art. 4º, § 2º).
