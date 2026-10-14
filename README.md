# Site pessoal — Miqueias Penha

Site estático com currículo e blog, feito em Astro. Os artigos ficam em Markdown e o resultado final é servido pelo Nginx dentro de um container.

## Requisitos

- Node.js 22.12 ou superior.
- Docker e Docker Compose para executar a versão de produção.

## Rodar localmente

```bash
npm ci
npm run dev
```

## Validar e formatar

```bash
npm run check
npm run format:check
```

Use `npm run format` para formatar os arquivos.

## Gerar o site

```bash
npm run build
```

O diretório pronto para publicação é `dist/`. Use `npm run preview` para revisar o resultado localmente.

O sitemap fica em `/sitemap-index.xml`. Canonical e metadados de compartilhamento usam o domínio definido em `astro.config.mjs`.

## Publicar no VPS com Portainer

1. Ajuste `src/data/profile.ts` e o domínio em `astro.config.mjs`.
2. Envie o projeto ao VPS (ou ao repositório Git usado pelo Portainer).
3. Em um ambiente Docker Standalone, use o Compose em uma pasta com o código e o Dockerfile disponíveis. No Portainer, confirme que o método escolhido permite construir a imagem; para stacks em Swarm, publique a imagem em um registry e use `image:` no lugar de `build:`.
4. O Compose publica o container em `127.0.0.1:8084`. No Nginx do host, encaminhe o subdomínio escolhido para `http://127.0.0.1:8084` e emita o certificado TLS.

Para testar a publicação localmente:

```bash
docker compose up --build -d
```

Abra `http://127.0.0.1:8084`. Após alterar conteúdo ou código, repita o comando para reconstruir a imagem.

O container compila o conteúdo durante o build da imagem e serve apenas os arquivos estáticos. Não há banco de dados nem serviço Node ativo em produção.

## Escrever um artigo

Crie um `.md` em `src/content/posts/`:

```markdown
---
title: 'Título do artigo'
description: 'Resumo curto para a listagem e mecanismos de busca.'
pubDate: 2026-10-14
tags: ['.NET', 'Aprendizado']
draft: false
---

O texto começa aqui.
```

Você pode usar subpastas: `src/content/posts/dotnet/meu-artigo.md` gera `/blog/dotnet/meu-artigo/`. As datas são exibidas em UTC para preservar o dia informado no Markdown.

Defina `draft: true` para manter um rascunho fora do site publicado. O feed RSS fica em `/rss.xml`.

## Antes de publicar

- Confira o e-mail e os links profissionais em `src/data/profile.ts`.
- Revise o texto e a experiência profissional para refletirem exatamente o que deseja tornar público.
- Defina o domínio em `astro.config.mjs` para que os metadados e o feed apontem para o endereço certo.
