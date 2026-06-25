import { defineConfig } from 'vite';
import { resolve } from 'node:path';

export default defineConfig({
  server: {
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api/, ''),
      },
    },
  },
  build: {
    rollupOptions: {
      input: {
        main: resolve(__dirname, 'index.html'),
        services: resolve(__dirname, 'services.html'),
        portfolio: resolve(__dirname, 'portfolio.html'),
        about: resolve(__dirname, 'about.html'),
        contact: resolve(__dirname, 'contact.html'),
        privacy: resolve(__dirname, 'privacy-policy.html'),
        notFound: resolve(__dirname, '404.html'),
        whatsappAi: resolve(__dirname, 'portfolio/whatsapp-ai-assistant.html'),
        flutterApp: resolve(__dirname, 'portfolio/flutter-mobile-app.html'),
        agencyWeb: resolve(__dirname, 'portfolio/agency-website.html'),
        saasDash: resolve(__dirname, 'portfolio/saas-dashboard.html'),
      },
    },
  },
});
