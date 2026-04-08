# SponsorSolar.com — GitHub → Hostinger Push-to-Deploy

Production repo for **SponsorSolar.com** — the PROSPER community sponsorship landing page.
App lives in [`web/`](./web). CI deploys on every push to `main`.

- **Linear Project:** [Solar Sponsorships](https://linear.app/zdj-ventures/project/solar-sponsorships-c3de2c67c266)
- **Kickoff Issue:** [ZDJ-12](https://linear.app/zdj-ventures/issue/ZDJ-12/solar-sponsorships-build-and-activate)

## Repo layout

```
.
├── .github/workflows/deploy.yml   # Push-to-deploy CI
├── web/                           # Node.js / Express app (Hostinger root)
│   ├── server.js
│   ├── package.json
│   ├── public/
│   └── README.md                  # App + Hostinger deploy details
└── README.md                      # (this file)
```

## One-time setup

### 1. Push to GitHub

```bash
cd "Sponsors Solar"
git init
git add .
git commit -m "Initial SponsorSolar build"
git branch -M main
git remote add origin git@github.com:<you>/sponsorsolar.git
git push -u origin main
```

### 2. Add GitHub Secrets

Repo → **Settings → Secrets and variables → Actions → New repository secret**:

| Secret | Value |
|---|---|
| `HOSTINGER_FTP_HOST` | e.g. `ftp.sponsorsolar.com` |
| `HOSTINGER_FTP_USER` | FTP username from hPanel → FTP Accounts |
| `HOSTINGER_FTP_PASS` | FTP password |
| `HOSTINGER_FTP_PATH` | e.g. `/domains/sponsorsolar.com/public_html/web/` |
| `HOSTINGER_RESTART_WEBHOOK` | *(optional)* webhook URL to restart Node app |

### 3. Hostinger Node.js app

hPanel → **Hosting → Manage → Node.js**:

- Application root: `web`
- Startup file: `server.js`
- Node version: 20
- Application URL: `sponsorsolar.com`

After first deploy, SSH in once:

```bash
cd ~/domains/sponsorsolar.com/public_html/web
npm install --production
```

Then click **Restart** in the Node.js panel.

## Deploy

Every `git push origin main` triggers `.github/workflows/deploy.yml`, which:

1. Installs production deps
2. FTP-syncs `web/` → Hostinger
3. (Optional) Hits a restart webhook

Manual deploy: **Actions → Deploy SponsorSolar to Hostinger → Run workflow**.

## Local dev

```bash
cd web
npm install
npm start
# → http://localhost:3000
```

## Goals

- 2–3 sponsored events per quarter
- 2–3 quarterly solar deals closed
- Launch Prosper SHIELD 360 capture program

---

© 2026 PROSPER · Powered by Solar-Fi Guy + ZDJ Ventures
