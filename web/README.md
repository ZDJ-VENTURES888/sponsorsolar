# SponsorSolar.com — PROSPER Sponsorship Landing

Production Node.js / Express web app for **SponsorSolar.com**. Built for Hostinger Node.js hosting (also runs on Vercel, Render, Railway, Fly.io).

## Structure

```
web/
├── server.js              # Express server (helmet + compression + static)
├── package.json
├── .gitignore
└── public/
    ├── index.html         # Landing page (Tailwind CDN, all sections)
    └── assets/
        ├── hero-crozet-sponsor.jpg
        ├── powur-flag-festival.jpg
        ├── team-install-selfie.jpg
        ├── consultant-booth.jpg
        ├── drone-aerial-install.jpg
        ├── crozet-festival-wide.jpg
        └── pay-qr.png
```

## Local dev

```bash
cd web
npm install
npm start
# → http://localhost:3000
```

## Deploy to Hostinger (Node.js hosting)

1. **hPanel → Hosting → Manage → Node.js**
2. Click **Create Application**
   - Application root: `web`
   - Application URL: `sponsorsolar.com`
   - Application startup file: `server.js`
   - Node.js version: 18 or higher
3. **Upload Files** (the upload-files option you screenshot-ed):
   - Zip the entire `web/` folder (excluding `node_modules`)
   - Upload via the Hostinger file manager OR Git
4. SSH/Terminal in hPanel:
   ```bash
   cd ~/domains/sponsorsolar.com/public_html/web
   npm install --production
   ```
5. Click **Restart** in the Node.js app panel.
6. Point DNS for `sponsorsolar.com` → Hostinger nameservers (already done if domain is registered there).

## Deploy via GitHub (recommended)

1. Push `web/` to a new GitHub repo: `sponsorsolar`
2. In Hostinger Node.js app → **Git Integration** → connect repo
3. Auto-deploys on every push to `main`

## Updating images

Drop new files into `public/assets/` with the same filenames — they'll replace automatically. To add new ones, edit `public/index.html` and reference `/assets/your-file.jpg`.

## Pay link

QuickBooks pay link is hardcoded in 5 places in `index.html`. Search for `connect.intuit.com` to update if it ever changes.

---

© 2026 PROSPER · Powered by Solar-Fi Guy + ZDJ Ventures
