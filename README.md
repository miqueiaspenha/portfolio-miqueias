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

O ambiente de produção usa Docker Standalone e Nginx no host. O container fica acessível apenas em `127.0.0.1:8084`.

### Construir a imagem no VPS

Use um acesso GitHub autorizado ao repositório privado (por exemplo, uma chave SSH cadastrada). Não coloque tokens no endereço do repositório.

```bash
git clone git@github.com:miqueiaspenha/portfolio-miqueias.git
cd portfolio-miqueias
docker build -t portfolio-miqueias:local .
```

### Criar a stack no Portainer

No ambiente Docker do mesmo VPS, abra **Stacks → Add stack**, use o nome `portfolio-miqueias` e selecione **Web editor**. Cole o conteúdo de `docker-compose.portainer.yml` e publique a stack. A imagem deve ter sido construída nesse mesmo Docker Engine. Mantenha desativada a opção de baixar novamente a imagem, pois ela é local.

Antes, confirme que a porta 8084 e o nome do container estão livres. Não execute também `docker compose up` para o mesmo projeto: escolha a stack gerenciada pelo Portainer.

Teste no VPS:

```bash
curl -I http://127.0.0.1:8084/
```

### Encaminhar o domínio no Nginx

Aponte o DNS de `miqueiaspenha.dev` para o VPS. O arquivo `deploy/nginx-site.conf` contém o proxy HTTP inicial. Se já existir um bloco para esse domínio, ajuste-o em vez de criar outro.

Em instalações com `sites-available` e `sites-enabled`, e sem configuração anterior para o domínio:

```bash
sudo cp deploy/nginx-site.conf /etc/nginx/sites-available/portfolio-miqueias
sudo ln -s /etc/nginx/sites-available/portfolio-miqueias /etc/nginx/sites-enabled/portfolio-miqueias
sudo nginx -t
```

Somente se o teste passar, recarregue o Nginx:

```bash
sudo systemctl reload nginx
```

Configure HTTPS pelo procedimento que você já usa no servidor. Se usa Certbot com o plugin Nginx, execute após o DNS e o proxy HTTP funcionarem:

```bash
sudo certbot --nginx -d miqueiaspenha.dev
```

### Atualizar o site

```bash
cd portfolio-miqueias
git pull --ff-only
docker build -t portfolio-miqueias:local .
```

No Portainer, atualize/reimplante a stack para recriar o container usando a imagem local atualizada, sem baixar a imagem de um registry.

O container serve apenas os arquivos estáticos. Não há banco de dados nem serviço Node ativo em produção. `docker-compose.yml` continua disponível para execução direta com `docker compose up --build -d`, caso você escolha administrar fora do Portainer.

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
