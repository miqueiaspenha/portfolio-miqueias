# Site pessoal — Miqueias Penha

Site estático com currículo e blog, feito em Astro. Os artigos ficam em Markdown e o resultado final é publicado no GitHub Pages.

## Requisitos

- Node.js 22.12 ou superior.
- Docker e Docker Compose são opcionais, para servir o site em um container (`docker compose up --build -d`).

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

## Publicar no GitHub Pages

Cada push na `main` gera e publica o site pelo workflow `.github/workflows/deploy.yml`. Também é possível publicar manualmente pela aba **Actions**.

Configuração feita uma única vez no repositório, em **Settings → Pages**:

1. Em **Source**, selecione **GitHub Actions**.
2. Em **Custom domain**, informe `miqueiaspenha.dev`. Não é necessário arquivo `CNAME`.
3. No DNS, aponte os registros `A` do domínio raiz para `185.199.108.153`, `185.199.109.153`, `185.199.110.153` e `185.199.111.153`, e o `CNAME` de `www` para `miqueiaspenha.github.io`.
4. Ative **Enforce HTTPS** quando a opção ficar disponível.

No plano gratuito do GitHub, o repositório precisa ser público.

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

## Atualizar os estudos de caso

Edite `src/data/projects.ts` para atualizar os resumos, contexto, contribuição e tecnologias. O campo `outcome` é opcional: use apenas quando houver um resultado confirmado. Os casos aparecem na seção Projetos da página inicial. Não inclua dados internos, código proprietário ou métricas sem comprovação.

## Currículo para download

A página Currículo oferece `public/curriculo-miqueias-penha.pdf`, uma versão pública sem telefone, endereço completo ou dados pessoais adicionais. O PDF inclui links profissionais clicáveis.

Depois de atualizar `src/data/profile.ts`, gere novamente o PDF antes de publicar:

```bash
python3 -m venv .venv
.venv/bin/pip install reportlab
.venv/bin/python scripts/generate_resume.py
```

O PDF gerado fica versionado no repositório; Python não é necessário para o build Docker.

## Imagem de compartilhamento

`public/images/compartilhamento.png` é a imagem padrão de todas as páginas, configurada em `src/layouts/BaseLayout.astro` para Open Graph e Twitter Cards. O endereço é absoluto e usa o domínio de `astro.config.mjs`. A imagem tem 1732 × 908 pixels.

Gerada com a ferramenta integrada imagegen. Prompt utilizado:

> Use case: ads-marketing. Create a polished Portuguese developer portfolio social sharing image, wide landscape 1.91:1 aspect ratio ideally 1200x630. Flat graphic design matching an existing dark portfolio: solid graphite #111518 backdrop, off-white #edf2ef type, mint green #6dd6a7 accents. Generous margins. Left two thirds: small mint MP. monogram, very large clearly readable name 'Miqueias Penha', subtitle exactly 'Desenvolvedor .NET', small footer exactly 'miqueiaspenha.dev'. Right third: elegant abstract layered dark code cards with simple mint code strokes, thin elliptical orbital outlines, subtle restrained green glow. Typography crisp contemporary sans serif, sophisticated minimal editorial layout. Only the specified four text strings, no extra text, no photo, no devices, no watermark. This is the final sharing card, not a mockup or screenshot.
