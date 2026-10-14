import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

export default defineConfig({
  output: 'static',
  markdown: { shikiConfig: { theme: 'github-dark' } },
  integrations: [sitemap()],
  trailingSlash: 'always',
  site: 'https://miqueiaspenha.dev',
});
