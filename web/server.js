// SponsorSolar.com — PROSPER Sponsorship landing page
// Production-grade Node.js / Express server
// Run: npm start  → http://localhost:3000

const express = require('express');
const path = require('path');
const compression = require('compression');
const helmet = require('helmet');

const app = express();
const PORT = process.env.PORT || 3000;

// Security headers (CSP relaxed for inline Tailwind CDN + Google Fonts)
app.use(helmet({
  contentSecurityPolicy: {
    useDefaults: true,
    directives: {
      "default-src": ["'self'"],
      "script-src": ["'self'", "'unsafe-inline'", "https://cdn.tailwindcss.com"],
      "style-src": ["'self'", "'unsafe-inline'", "https://fonts.googleapis.com"],
      "font-src": ["'self'", "https://fonts.gstatic.com", "data:"],
      "img-src": ["'self'", "data:", "https:"],
      "connect-src": ["'self'", "https://connect.intuit.com"],
      "frame-ancestors": ["'none'"]
    }
  },
  crossOriginEmbedderPolicy: false
}));

app.use(compression());

// Static assets with long-cache for /assets
app.use('/assets', express.static(path.join(__dirname, 'public/assets'), {
  maxAge: '30d',
  immutable: true
}));
app.use(express.static(path.join(__dirname, 'public'), { maxAge: '1h' }));

// Health check for Hostinger / uptime monitors
app.get('/healthz', (_req, res) => res.json({ ok: true, service: 'sponsorsolar', ts: Date.now() }));

// Catch-all → serve landing page
app.get('*', (_req, res) => {
  res.sendFile(path.join(__dirname, 'public/index.html'));
});

app.listen(PORT, () => {
  console.log(`☀️  SponsorSolar.com running on http://localhost:${PORT}`);
});
