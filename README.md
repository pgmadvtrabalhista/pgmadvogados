# PGM Advogados — Site institucional

Site estático (HTML + CSS + JS puro), pronto para o GitHub Pages. Sem build, sem dependências.

## Arquivos

- `index.html` — página única com todas as seções (Início, Atuação, Método, Sobre, Contato)
- `style.css` — estilos (paleta bordô #5C0323, tipografia Fraunces + IBM Plex)
- `script.js` — grade cinética do hero + menu mobile
- `favicon.svg` — ícone da aba do navegador

## Como publicar no GitHub Pages

1. No repositório do GitHub, clique em **Add file → Upload files**.
2. Arraste estes 5 arquivos (incluindo este README) e clique em **Commit changes**.
3. Vá em **Settings → Pages**. Em *Source*, escolha a branch **main** e a pasta **/ (root)**. Salve.
4. Em poucos minutos o site estará no ar em `seu-usuario.github.io/nome-do-repositorio`.

## Domínio próprio

Em **Settings → Pages → Custom domain**, digite seu domínio (ex.: `pgmadvogados.com.br`)
e cadastre no seu registrador o registro DNS que o GitHub indicar
(normalmente um CNAME apontando para `seu-usuario.github.io`).
Marque **Enforce HTTPS** quando a opção ficar disponível.

## Observações

- A animação do hero desliga automaticamente para quem usa "reduzir movimento" no sistema
  e entra em modo autônomo suave no celular (onde não há cursor).
- O aviso do Provimento nº 205/2021 da OAB está no rodapé — não remover.
