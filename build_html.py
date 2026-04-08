qr = open('/tmp/qr_b64.txt').read().strip()
QR_DATA = f"data:image/png;base64,{qr}"
PAY_URL = "https://connect.intuit.com/portal/app/CommerceNetwork/view/scs-v1-f1f9538dcebf406387130e9924472fd1d810f39fd5994b0d89de5b669d17321a69722926a3074fb5a292a817c9f99fec?locale=EN_US"

# Prosper logo as inline SVG (script-style "Prosper" text with cyan glow) — fallback if no PNG provided
LOGO_SVG = '<img src="prosper-logo.png" alt="PROSPER" class="h-full w-auto drop-shadow-[0_0_18px_rgba(115,209,255,0.55)]" onerror="this.outerHTML=\'<span class=&quot;text-2xl font-black italic text-white tracking-tighter&quot;>PROSPER</span>\'"/>'

html = r"""<!DOCTYPE html>
<html class="dark" lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover"/>
<meta name="theme-color" content="#071426"/>
<meta name="description" content="PROSPER Solar Sponsorship — turn 6,000+ event attendees into funded solar deals. Limited to 4 partners per event. HVAC, Lenders, Installers, Roofers welcome."/>
<title>PROSPER | Solar Sponsorship Opportunity</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@700;800;900&family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;700&display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@24,400,0,0&display=swap" rel="stylesheet"/>
<script>
tailwind.config = {
  darkMode: "class",
  theme: { extend: {
    colors: {
      "on-error":"#690005","surface-container-high":"#1e2a3e","inverse-on-surface":"#253144",
      "secondary-container":"#239bc9","secondary-fixed":"#c1e8ff","on-secondary":"#003548",
      "tertiary-fixed":"#d4e5eb","secondary":"#73d1ff","surface-tint":"#98cbff","tertiary":"#b9c9cf",
      "primary-container":"#117cc1","on-primary-container":"#00060e","surface-bright":"#2e3a4e",
      "surface-variant":"#293549","on-surface":"#d7e3fd","surface-dim":"#071426",
      "surface-container-highest":"#293549","primary-fixed-dim":"#98cbff","primary":"#98cbff",
      "inverse-primary":"#00639c","surface-container":"#142033","surface":"#071426",
      "inverse-surface":"#d7e3fd","on-background":"#d7e3fd","on-surface-variant":"#c0c7d2",
      "surface-container-low":"#0f1c2e","error":"#ffb4ab","on-primary":"#003354",
      "on-error-container":"#ffdad6","primary-fixed":"#cfe5ff","on-primary-fixed":"#001d33",
      "outline":"#8a919c","error-container":"#93000a","background":"#071426",
      "outline-variant":"#404750","surface-container-lowest":"#030e20"
    },
    borderRadius:{ DEFAULT:"0.125rem", lg:"0.25rem", xl:"0.5rem", full:"0.75rem" },
    fontFamily:{ headline:["Plus Jakarta Sans"], body:["Inter"], label:["Space Grotesk"] },
    animation:{ "float":"float 6s ease-in-out infinite", "shimmer":"shimmer 3s linear infinite" },
    keyframes:{
      float:{"0%,100%":{transform:"translateY(0)"},"50%":{transform:"translateY(-8px)"}},
      shimmer:{"0%":{backgroundPosition:"-200% 0"},"100%":{backgroundPosition:"200% 0"}}
    }
  }}
}
</script>
<style>
  html{scroll-behavior:smooth}
  body{min-height:100dvh;background:radial-gradient(ellipse at top,#0c1a2e 0%,#071426 50%,#030e20 100%)}
  .material-symbols-outlined{font-variation-settings:'FILL' 0,'wght' 500,'GRAD' 0,'opsz' 24}
  .glass{background:rgba(7,20,38,.55);backdrop-filter:saturate(180%) blur(18px);-webkit-backdrop-filter:saturate(180%) blur(18px)}
  .text-glow{text-shadow:0 0 24px rgba(115,209,255,.45),0 0 8px rgba(152,203,255,.3)}
  .ring-glow{box-shadow:0 0 0 1px rgba(152,203,255,.25),0 20px 60px -10px rgba(17,124,193,.45),0 0 80px -10px rgba(115,209,255,.25)}
  .grid-bg{background-image:linear-gradient(rgba(152,203,255,.04) 1px,transparent 1px),linear-gradient(90deg,rgba(152,203,255,.04) 1px,transparent 1px);background-size:48px 48px}
  .shimmer{background:linear-gradient(110deg,transparent 30%,rgba(115,209,255,.18) 50%,transparent 70%);background-size:200% 100%;animation:shimmer 3s linear infinite}
  .marquee{display:flex;gap:3rem;animation:marq 35s linear infinite;width:max-content}
  @keyframes marq{0%{transform:translateX(0)}100%{transform:translateX(-50%)}}
  .card-tilt{transition:transform .5s cubic-bezier(.2,.8,.2,1),box-shadow .5s}
  .card-tilt:hover{transform:translateY(-4px)}
  details>summary{list-style:none;cursor:pointer}
  details>summary::-webkit-details-marker{display:none}
  .reveal{opacity:0;transform:translateY(20px);transition:opacity .8s ease,transform .8s ease}
  .reveal.in{opacity:1;transform:none}
  @media (prefers-reduced-motion:reduce){.reveal{opacity:1;transform:none}.marquee{animation:none}}
</style>
</head>
<body class="bg-surface text-on-surface font-body antialiased selection:bg-primary selection:text-on-primary">

<!-- ============ HEADER ============ -->
<header class="fixed top-0 inset-x-0 z-50 glass border-b border-white/5">
  <div class="max-w-7xl mx-auto flex justify-between items-center px-4 sm:px-6 py-3">
    <a href="#top" class="flex items-center gap-3 group">
      <div class="h-10 w-auto flex items-center">__LOGO__</div>
      <span class="hidden sm:flex flex-col leading-none">
        <span class="font-label text-[9px] tracking-[0.25em] text-primary uppercase">Energy Partners</span>
        <span class="text-[10px] text-on-surface-variant">Sponsorship Portal</span>
      </span>
    </a>
    <a href="__PAY_URL__" target="_blank" rel="noopener" class="bg-primary text-on-primary px-5 py-2.5 rounded-full text-xs font-bold font-label tracking-widest hover:brightness-110 active:scale-95 transition shadow-[0_0_24px_rgba(152,203,255,.35)] flex items-center gap-2">SECURE YOUR SPOT <span class="material-symbols-outlined text-sm">bolt</span></a>
  </div>
</header>

<main id="top" class="pt-24 pb-32">

  <!-- ============ HERO ============ -->
  <section class="relative px-4 sm:px-6 mb-20 overflow-hidden">
    <div class="absolute inset-0 grid-bg opacity-40 pointer-events-none"></div>
    <div class="absolute -top-32 -right-32 w-96 h-96 bg-primary/20 rounded-full blur-3xl pointer-events-none"></div>
    <div class="absolute top-40 -left-32 w-96 h-96 bg-secondary/15 rounded-full blur-3xl pointer-events-none"></div>

    <div class="relative max-w-7xl mx-auto grid lg:grid-cols-12 gap-10 items-center">
      <div class="lg:col-span-7">
        <div class="inline-flex items-center gap-2 px-3 py-1.5 rounded-full glass border border-primary/30 mb-6">
          <span class="w-2 h-2 rounded-full bg-primary animate-pulse"></span>
          <span class="text-[10px] font-bold font-label uppercase tracking-[0.22em] text-primary">Official Energy Partner Opportunity</span>
        </div>
        <h1 class="text-5xl sm:text-6xl lg:text-7xl font-headline font-extrabold leading-[1.02] tracking-tight text-white mb-6">
          TURN EVENT FOOT TRAFFIC INTO <span class="text-primary text-glow italic">FUNDED SOLAR DEALS</span>
        </h1>
        <p class="text-lg sm:text-xl text-on-surface-variant mb-8 max-w-2xl">
          6,000+ verified attendees per event. 2–3 funded installs per weekend.
          <span class="text-white font-semibold">A live acquisition channel built for HVAC, Lenders, Installers, and Roofers.</span>
        </p>

        <div class="flex flex-col sm:flex-row gap-4 mb-8">
          <a href="__PAY_URL__" target="_blank" rel="noopener" class="group flex-1 relative overflow-hidden bg-gradient-to-r from-primary via-secondary to-primary-container text-on-primary py-5 px-6 rounded-xl font-bold text-lg shadow-[0_0_40px_rgba(17,124,193,.4)] flex items-center justify-center gap-3 hover:scale-[1.02] active:scale-95 transition">
            <span class="absolute inset-0 shimmer"></span>
            <span class="relative">LOCK IN SPONSORSHIP — $2,000</span>
            <span class="material-symbols-outlined relative">arrow_forward</span>
          </a>
          <a href="#offer" class="flex items-center justify-center gap-2 px-6 py-5 rounded-xl border border-outline-variant/40 text-white font-semibold hover:border-primary/60 hover:bg-white/5 transition">
            See What's Included
          </a>
        </div>

        <div class="flex items-center gap-4 text-sm">
          <div class="flex -space-x-2">
            <div class="w-8 h-8 rounded-full bg-primary/30 border-2 border-surface flex items-center justify-center text-[10px] font-bold text-primary">HV</div>
            <div class="w-8 h-8 rounded-full bg-secondary/30 border-2 border-surface flex items-center justify-center text-[10px] font-bold text-secondary">LN</div>
            <div class="w-8 h-8 rounded-full bg-primary/30 border-2 border-surface flex items-center justify-center text-[10px] font-bold text-primary">IN</div>
            <div class="w-8 h-8 rounded-full bg-secondary/30 border-2 border-surface flex items-center justify-center text-[10px] font-bold text-secondary">RF</div>
          </div>
          <div>
            <span class="text-error font-bold font-label">URGENT:</span>
            <span class="text-white font-semibold ml-1">Only 4 sponsor slots per event</span>
          </div>
        </div>
      </div>

      <!-- Hero Visual + QR -->
      <div class="lg:col-span-5">
        <div class="relative aspect-[4/5] rounded-3xl overflow-hidden ring-glow group">
          <img class="absolute inset-0 w-full h-full object-cover opacity-95 group-hover:scale-105 transition-transform duration-[1.2s]"
               src="crozet-rooster-hero.jpg"
               alt="Crozet Arts &amp; Crafts Festival — PROSPER featured sponsor"/>
          <div class="absolute inset-0 bg-gradient-to-t from-surface via-surface/40 to-transparent"></div>

          <!-- Floating QR card -->
          <div class="absolute bottom-5 left-5 right-5 glass rounded-2xl p-4 border border-primary/30 flex items-center gap-4">
            <div class="bg-white p-2 rounded-xl shrink-0">
              <img src="__QR__" alt="Scan to pay sponsorship via QuickBooks" class="w-24 h-24"/>
            </div>
            <div class="min-w-0">
              <p class="font-label text-[9px] tracking-[0.2em] text-primary uppercase mb-1">Scan to Sponsor</p>
              <p class="text-white font-bold text-lg leading-tight">$2,000</p>
              <p class="text-[11px] text-on-surface-variant truncate">Apple Pay · Visa · Mastercard · Amex · Bank</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ============ PARTNER MARQUEE ============ -->
  <section id="partners" class="mb-24 reveal">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 mb-8 text-center">
      <p class="font-label text-[11px] tracking-[0.3em] uppercase text-primary mb-3">Built For</p>
      <h2 class="text-3xl sm:text-4xl font-headline font-extrabold text-white">A CALL OUT TO OUR <span class="text-primary italic">PARTNERS</span></h2>
      <p class="text-on-surface-variant max-w-2xl mx-auto mt-4">If your customer base owns a home, you belong on this floor. We share the room — never the vertical.</p>
    </div>

    <div class="overflow-hidden border-y border-white/5 py-6 bg-surface-container-low/40">
      <div class="marquee text-2xl sm:text-3xl font-headline font-black text-white/80 uppercase tracking-tight">
        <div class="flex items-center gap-12">
          <span>HVAC</span><span class="text-primary">◆</span>
          <span>LENDERS</span><span class="text-primary">◆</span>
          <span>INSTALLERS</span><span class="text-primary">◆</span>
          <span>ROOFERS</span><span class="text-primary">◆</span>
          <span>WINDOWS</span><span class="text-primary">◆</span>
          <span>BATTERIES</span><span class="text-primary">◆</span>
        </div>
        <div class="flex items-center gap-12" aria-hidden="true">
          <span>HVAC</span><span class="text-primary">◆</span>
          <span>LENDERS</span><span class="text-primary">◆</span>
          <span>INSTALLERS</span><span class="text-primary">◆</span>
          <span>ROOFERS</span><span class="text-primary">◆</span>
          <span>WINDOWS</span><span class="text-primary">◆</span>
          <span>BATTERIES</span><span class="text-primary">◆</span>
        </div>
      </div>
    </div>

    <div class="max-w-7xl mx-auto px-4 sm:px-6 mt-10 grid sm:grid-cols-2 lg:grid-cols-4 gap-4">
      <div class="card-tilt glass border border-white/5 rounded-2xl p-6 hover:border-primary/40">
        <span class="material-symbols-outlined text-primary text-3xl">hvac</span>
        <h3 class="text-white font-headline font-bold text-lg mt-3">HVAC</h3>
        <p class="text-sm text-on-surface-variant mt-1">Pair efficiency upgrades with solar — sell the full envelope.</p>
      </div>
      <div class="card-tilt glass border border-white/5 rounded-2xl p-6 hover:border-primary/40">
        <span class="material-symbols-outlined text-primary text-3xl">account_balance</span>
        <h3 class="text-white font-headline font-bold text-lg mt-3">LENDERS</h3>
        <p class="text-sm text-on-surface-variant mt-1">Pre-qualified homeowners ready for HELOCs, PACE, and green loans.</p>
      </div>
      <div class="card-tilt glass border border-white/5 rounded-2xl p-6 hover:border-primary/40">
        <span class="material-symbols-outlined text-primary text-3xl">construction</span>
        <h3 class="text-white font-headline font-bold text-lg mt-3">INSTALLERS</h3>
        <p class="text-sm text-on-surface-variant mt-1">Capture site audits on the spot — funnel direct to your CRM.</p>
      </div>
      <div class="card-tilt glass border border-white/5 rounded-2xl p-6 hover:border-primary/40">
        <span class="material-symbols-outlined text-primary text-3xl">roofing</span>
        <h3 class="text-white font-headline font-bold text-lg mt-3">ROOFERS</h3>
        <p class="text-sm text-on-surface-variant mt-1">Solar-ready roof replacements — own the upstream conversation.</p>
      </div>
    </div>
  </section>

  <!-- ============ PROOF / METRICS ============ -->
  <section id="proof" class="px-4 sm:px-6 mb-24 reveal">
    <div class="max-w-7xl mx-auto grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
      <div class="card-tilt bg-surface-container-low p-8 rounded-2xl border-l-4 border-primary">
        <div class="flex items-start justify-between mb-6">
          <span class="material-symbols-outlined text-primary text-4xl">groups</span>
          <span class="text-primary font-label text-xs font-bold tracking-widest">METRIC 01</span>
        </div>
        <h3 class="text-5xl font-headline font-black text-white mb-2">6,000+</h3>
        <p class="text-on-surface-variant text-sm">Verified attendees per event with high-intent profile.</p>
      </div>
      <div class="card-tilt bg-surface-container p-8 rounded-2xl border-l-4 border-secondary">
        <div class="flex items-start justify-between mb-6">
          <span class="material-symbols-outlined text-primary text-4xl">verified</span>
          <span class="text-primary font-label text-xs font-bold tracking-widest">METRIC 02</span>
        </div>
        <h3 class="text-5xl font-headline font-black text-white mb-2">2–3</h3>
        <p class="text-on-surface-variant text-sm">Funded installs converted directly from the event floor.</p>
      </div>
      <div class="card-tilt bg-surface-container-high p-8 rounded-2xl border-l-4 border-primary sm:col-span-2 lg:col-span-1">
        <div class="flex items-start justify-between mb-6">
          <span class="material-symbols-outlined text-primary text-4xl">trending_up</span>
          <span class="text-primary font-label text-xs font-bold tracking-widest">METRIC 03</span>
        </div>
        <h3 class="text-5xl font-headline font-black text-white mb-2">6 Wks</h3>
        <p class="text-on-surface-variant text-sm">Average ROI window from sponsorship → first funded job.</p>
      </div>
    </div>
  </section>

  <!-- ============ OFFER ============ -->
  <section id="offer" class="px-4 sm:px-6 mb-24 reveal">
    <div class="max-w-4xl mx-auto">
      <h2 class="text-4xl sm:text-5xl font-headline font-extrabold text-white mb-10 text-center italic tracking-tight">
        SPONSOR ONE. <span class="text-primary text-glow">DOMINATE TWO.</span>
      </h2>
      <div class="relative bg-surface-container-highest p-8 sm:p-12 rounded-[2rem] border border-primary/20 ring-glow overflow-hidden">
        <div class="absolute -top-16 -right-16 w-64 h-64 bg-primary/10 rounded-full blur-3xl"></div>
        <div class="absolute -bottom-16 -left-16 w-64 h-64 bg-secondary/10 rounded-full blur-3xl"></div>

        <div class="relative grid lg:grid-cols-2 gap-10 items-start">
          <div>
            <div class="mb-6 flex justify-between items-start">
              <div>
                <p class="font-label text-xs uppercase tracking-widest text-primary mb-2">Full Partnership</p>
                <h4 class="text-6xl font-headline font-black text-white">$2,000</h4>
                <p class="text-on-surface-variant text-sm mt-1">Per event · all-in</p>
              </div>
              <span class="bg-error text-on-error font-bold text-[10px] px-3 py-1.5 rounded-full uppercase font-label">4 Slots Left</span>
            </div>

            <ul class="space-y-3 mb-8">
              <li class="flex items-start gap-3"><span class="material-symbols-outlined text-primary text-xl mt-0.5">check_circle</span><span class="text-sm text-on-surface">Full tent branding &amp; priority placement</span></li>
              <li class="flex items-start gap-3"><span class="material-symbols-outlined text-primary text-xl mt-0.5">check_circle</span><span class="text-sm text-on-surface">Massive logo exposure on all collateral</span></li>
              <li class="flex items-start gap-3"><span class="material-symbols-outlined text-primary text-xl mt-0.5">check_circle</span><span class="text-sm text-on-surface">Co-branded merch distribution</span></li>
              <li class="flex items-start gap-3"><span class="material-symbols-outlined text-primary text-xl mt-0.5">check_circle</span><span class="text-sm text-on-surface">Direct door-opener authority</span></li>
              <li class="flex items-start gap-3"><span class="material-symbols-outlined text-primary text-xl mt-0.5">check_circle</span><span class="text-sm text-on-surface">QR-funnel routed to your CRM/calendar</span></li>
              <li class="flex items-start gap-3"><span class="material-symbols-outlined text-primary text-xl mt-0.5">check_circle</span><span class="text-sm text-on-surface">Post-event lead manifest delivered</span></li>
            </ul>

            <div class="bg-primary/15 border border-primary/30 p-5 rounded-xl mb-6 relative overflow-hidden">
              <span class="material-symbols-outlined text-primary/40 text-5xl absolute -top-1 -right-1">auto_awesome</span>
              <p class="font-label text-[10px] font-bold text-primary uppercase tracking-[0.2em] mb-1">Unbeatable Bonus</p>
              <p class="text-white font-bold text-lg leading-tight">Sponsor one event → second event included (2026)</p>
            </div>

            <a href="__PAY_URL__" target="_blank" rel="noopener" class="block w-full text-center bg-primary text-on-primary py-4 rounded-xl font-bold text-base hover:brightness-110 active:scale-95 transition">
              SECURE MY SLOT NOW →
            </a>
          </div>

          <!-- QR Pay Card -->
          <div class="bg-white rounded-3xl p-6 sm:p-8 text-slate-900 shadow-2xl">
            <div class="text-center mb-2">
              <p class="text-xs font-bold tracking-widest text-slate-500 uppercase">Pay Link</p>
              <p class="text-4xl font-black text-slate-900 mt-2">$2,000.00</p>
            </div>
            <div class="flex justify-center my-4">
              <img src="__QR__" alt="QuickBooks payment QR" class="w-56 h-56"/>
            </div>
            <p class="text-xs font-semibold text-slate-500 uppercase">Description</p>
            <p class="text-base text-slate-900 font-semibold mb-4">PROSPER SPONSOR — Official Energy Partner</p>
            <a href="__PAY_URL__" target="_blank" rel="noopener" class="block w-full bg-[#2ca01c] hover:brightness-110 text-white text-center py-3 rounded-xl font-bold transition">Open Pay Link</a>
            <p class="text-center text-[10px] text-slate-500 mt-3 uppercase tracking-widest">Apple Pay · Visa · MC · Amex · Discover · Bank</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ============ FLOW ============ -->
  <section class="bg-surface-container-low/60 py-20 px-4 sm:px-6 mb-24 border-y border-white/5 reveal">
    <div class="max-w-5xl mx-auto">
      <h2 class="text-3xl sm:text-4xl font-headline font-bold text-white mb-3 leading-tight">
        A LIVE ACQUISITION CHANNEL — <span class="text-primary italic">NOT JUST EXPOSURE</span>
      </h2>
      <p class="text-on-surface-variant mb-12 max-w-2xl">Stop paying for cold leads. Walk into a room of 6,000+ homeowners already shopping the energy upgrade.</p>

      <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <div class="glass border border-white/5 rounded-2xl p-6">
          <div class="w-12 h-12 rounded-xl bg-primary/15 flex items-center justify-center mb-4"><span class="material-symbols-outlined text-primary">stadium</span></div>
          <p class="font-label text-[10px] text-primary tracking-widest mb-1">STEP 01</p>
          <h5 class="text-white font-bold font-headline">Event Traffic</h5>
          <p class="text-xs text-on-surface-variant mt-1">6,000+ attendees per weekend</p>
        </div>
        <div class="glass border border-white/5 rounded-2xl p-6">
          <div class="w-12 h-12 rounded-xl bg-primary/15 flex items-center justify-center mb-4"><span class="material-symbols-outlined text-primary">filter_alt</span></div>
          <p class="font-label text-[10px] text-primary tracking-widest mb-1">STEP 02</p>
          <h5 class="text-white font-bold font-headline">Qualified Leads</h5>
          <p class="text-xs text-on-surface-variant mt-1">Real-time engagement at your booth</p>
        </div>
        <div class="glass border border-white/5 rounded-2xl p-6">
          <div class="w-12 h-12 rounded-xl bg-primary/15 flex items-center justify-center mb-4"><span class="material-symbols-outlined text-primary">calendar_month</span></div>
          <p class="font-label text-[10px] text-primary tracking-widest mb-1">STEP 03</p>
          <h5 class="text-white font-bold font-headline">Appointments</h5>
          <p class="text-xs text-on-surface-variant mt-1">Site audits booked on the spot</p>
        </div>
        <div class="glass border border-primary/40 bg-primary/10 rounded-2xl p-6">
          <div class="w-12 h-12 rounded-xl bg-primary flex items-center justify-center mb-4"><span class="material-symbols-outlined text-on-primary">payments</span></div>
          <p class="font-label text-[10px] text-primary tracking-widest mb-1">STEP 04</p>
          <h5 class="text-primary font-bold font-headline">Funded Installs</h5>
          <p class="text-xs text-on-surface-variant mt-1">High-ticket revenue generated</p>
        </div>
      </div>
    </div>
  </section>

  <!-- ============ PAST EVENTS GALLERY ============ -->
  <section id="events" class="px-4 sm:px-6 mb-24 reveal">
    <div class="max-w-7xl mx-auto">
      <div class="flex flex-col sm:flex-row justify-between items-start sm:items-end gap-4 mb-10">
        <div>
          <p class="font-label text-[11px] tracking-[0.3em] uppercase text-primary mb-2">Receipts</p>
          <h2 class="text-4xl sm:text-5xl font-headline font-extrabold text-white">PREVIOUS EVENTS</h2>
          <p class="text-on-surface-variant mt-2 max-w-xl">Consultants in the field. Setters working the floor. Festivities that drive foot traffic. The booth that closes.</p>
        </div>
        <a href="#secure" class="hidden sm:inline-flex items-center gap-2 text-primary font-semibold hover:gap-3 transition-all">Become the next feature <span class="material-symbols-outlined">arrow_forward</span></a>
      </div>

      <!-- Real event photos — drop matching files in this folder -->
      <div class="grid grid-cols-2 lg:grid-cols-4 gap-3 sm:gap-4">
        <figure class="relative aspect-[3/4] rounded-2xl overflow-hidden group bg-surface-container-high lg:row-span-2 lg:aspect-[3/5]">
          <img src="powur-booth-festival.jpg" alt="Powur Ask Me About Solar booth at Crozet festival" class="w-full h-full object-cover group-hover:scale-105 transition duration-700"/>
          <figcaption class="absolute bottom-0 inset-x-0 p-4 bg-gradient-to-t from-black/90 via-black/40 to-transparent">
            <p class="font-label text-[9px] text-primary uppercase tracking-widest">Booth Activation</p>
            <p class="text-white text-sm font-bold">Crozet Festival — Ask Me About Solar</p>
          </figcaption>
        </figure>
        <figure class="relative aspect-[3/4] rounded-2xl overflow-hidden group bg-surface-container-high">
          <img src="team-install-selfie.jpg" alt="PROSPER consultants with happy homeowner post-install" class="w-full h-full object-cover group-hover:scale-105 transition duration-700"/>
          <figcaption class="absolute bottom-0 inset-x-0 p-3 bg-gradient-to-t from-black/90 via-black/30 to-transparent">
            <p class="font-label text-[9px] text-primary uppercase tracking-widest">Consultants</p>
            <p class="text-white text-xs font-semibold">Funded install + happy homeowner</p>
          </figcaption>
        </figure>
        <figure class="relative aspect-[3/4] rounded-2xl overflow-hidden group bg-surface-container-high">
          <img src="consultant-booth.jpg" alt="PROSPER consultant working the Powur booth" class="w-full h-full object-cover group-hover:scale-105 transition duration-700"/>
          <figcaption class="absolute bottom-0 inset-x-0 p-3 bg-gradient-to-t from-black/90 via-black/30 to-transparent">
            <p class="font-label text-[9px] text-primary uppercase tracking-widest">Setters</p>
            <p class="text-white text-xs font-semibold">On the festival floor</p>
          </figcaption>
        </figure>
        <figure class="relative aspect-[3/4] rounded-2xl overflow-hidden group bg-surface-container-high">
          <img src="drone-aerial-install.jpg" alt="Drone aerial of completed solar installation" class="w-full h-full object-cover group-hover:scale-105 transition duration-700"/>
          <figcaption class="absolute bottom-0 inset-x-0 p-3 bg-gradient-to-t from-black/90 via-black/30 to-transparent">
            <p class="font-label text-[9px] text-primary uppercase tracking-widest">Funded Install</p>
            <p class="text-white text-xs font-semibold">Drone aerial — finished system</p>
          </figcaption>
        </figure>
        <figure class="relative aspect-[3/4] rounded-2xl overflow-hidden group bg-surface-container-high">
          <img src="crozet-rooster-hero.jpg" alt="Crozet Arts &amp; Crafts Festival sponsor placement" class="w-full h-full object-cover group-hover:scale-105 transition duration-700"/>
          <figcaption class="absolute bottom-0 inset-x-0 p-3 bg-gradient-to-t from-black/90 via-black/30 to-transparent">
            <p class="font-label text-[9px] text-primary uppercase tracking-widest">Sponsor Slot</p>
            <p class="text-white text-xs font-semibold">Crozet Arts &amp; Crafts Festival</p>
          </figcaption>
        </figure>
      </div>

      <p class="text-xs text-on-surface-variant/70 mt-4 italic">Drop your event photos into this folder using these filenames: <code class="text-primary">powur-booth-festival.jpg</code> · <code class="text-primary">team-install-selfie.jpg</code> · <code class="text-primary">consultant-booth.jpg</code> · <code class="text-primary">drone-aerial-install.jpg</code></p>
    </div>
  </section>

  <!-- ============ BRAND + MERCH ============ -->
  <section class="px-4 sm:px-6 mb-24 reveal">
    <div class="max-w-7xl mx-auto bg-surface-container rounded-[2rem] p-8 sm:p-12 border border-white/5">
      <div class="text-center mb-10">
        <p class="font-label text-[11px] tracking-[0.3em] uppercase text-primary mb-2">Co-Branded Gear</p>
        <h3 class="text-3xl sm:text-4xl font-headline font-extrabold text-white">DOMINATE THE PERIPHERY</h3>
      </div>
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 mb-8">
        <div class="aspect-[4/5] rounded-2xl bg-surface-container-high overflow-hidden border border-white/5 group hover:border-primary/50 transition">
          <img alt="Performance Polo" class="w-full h-full object-cover opacity-90 group-hover:scale-105 transition duration-700" src="https://images.unsplash.com/photo-1503341504253-dff4815485f1?auto=format&fit=crop&w=800&q=80"/>
        </div>
        <div class="aspect-[4/5] rounded-2xl bg-surface-container-high overflow-hidden border border-white/5 group hover:border-primary/50 transition">
          <img alt="Branded Apparel" class="w-full h-full object-cover opacity-90 group-hover:scale-105 transition duration-700" src="https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?auto=format&fit=crop&w=800&q=80"/>
        </div>
        <div class="aspect-[4/5] rounded-2xl bg-surface-container-high overflow-hidden border border-white/5 group hover:border-primary/50 transition">
          <img alt="Insulated Bottle" class="w-full h-full object-cover opacity-90 group-hover:scale-105 transition duration-700" src="https://images.unsplash.com/photo-1602143407151-7111542de6e8?auto=format&fit=crop&w=800&q=80"/>
        </div>
      </div>
      <p class="text-on-surface-variant text-sm leading-relaxed max-w-2xl mx-auto text-center">
        High-quality co-branded gear — performance polos, insulated bottles, and totes — all featuring seamless QR-funnel integration. <span class="text-primary font-semibold">Your brand belongs here.</span>
      </p>
    </div>
  </section>

  <!-- ============ FAQ ============ -->
  <section class="px-4 sm:px-6 mb-24 reveal">
    <div class="max-w-3xl mx-auto">
      <h3 class="text-3xl font-headline font-extrabold text-white mb-8 text-center">QUESTIONS PARTNERS ASK</h3>
      <div class="space-y-3">
        <details class="glass border border-white/5 rounded-2xl p-5 group">
          <summary class="flex justify-between items-center text-white font-semibold"><span>Will I be the only sponsor in my vertical?</span><span class="material-symbols-outlined text-primary group-open:rotate-45 transition">add</span></summary>
          <p class="text-on-surface-variant text-sm mt-3">Yes. We cap one sponsor per vertical (one HVAC, one Lender, one Installer, one Roofer) per event so you're never competing for the same conversation.</p>
        </details>
        <details class="glass border border-white/5 rounded-2xl p-5 group">
          <summary class="flex justify-between items-center text-white font-semibold"><span>What do I get post-event?</span><span class="material-symbols-outlined text-primary group-open:rotate-45 transition">add</span></summary>
          <p class="text-on-surface-variant text-sm mt-3">Lead manifest, booth photo set, branded recap, and direct CRM handoff for any captured contacts.</p>
        </details>
        <details class="glass border border-white/5 rounded-2xl p-5 group">
          <summary class="flex justify-between items-center text-white font-semibold"><span>How does the second event bonus work?</span><span class="material-symbols-outlined text-primary group-open:rotate-45 transition">add</span></summary>
          <p class="text-on-surface-variant text-sm mt-3">Sponsor one event in 2026 and your second event slot is included at no additional cost — same vertical exclusivity carries.</p>
        </details>
      </div>
    </div>
  </section>

  <!-- ============ FINAL CTA ============ -->
  <section id="secure" class="px-4 sm:px-6 mb-12 reveal">
    <div class="max-w-3xl mx-auto text-center bg-gradient-to-br from-surface-container-highest via-surface-container to-surface-container-low rounded-[2rem] p-10 sm:p-14 border border-primary/20 ring-glow">
      <h2 class="text-4xl sm:text-5xl font-headline font-black text-white mb-4">SECURE YOUR SPONSORSHIP SLOT</h2>
      <p class="text-on-surface-variant mb-10">Limited to 4 partners per event. First come, first served.</p>

      <div class="bg-white rounded-2xl p-4 inline-block mb-6">
        <img src="__QR__" alt="Pay $2,000 sponsorship via QuickBooks" class="w-44 h-44"/>
      </div>

      <a href="__PAY_URL__" target="_blank" rel="noopener" class="block w-full bg-primary text-on-primary py-5 rounded-2xl font-black text-xl tracking-tight flex items-center justify-center gap-3 hover:brightness-110 active:scale-95 transition mb-4">
        PAY &amp; LOCK SLOT <span class="material-symbols-outlined">bolt</span>
      </a>
      <a href="tel:434-215-4276" class="block w-full text-primary font-bold text-lg bg-surface-container-high py-4 rounded-xl border border-outline-variant/30 hover:border-primary/40 transition">
        <span class="material-symbols-outlined align-middle mr-2">call</span>434-215-4276
      </a>
    </div>
  </section>
</main>

<!-- ============ FOOTER ============ -->
<footer class="bg-surface border-t border-white/5 pt-16 pb-32 px-6">
  <div class="max-w-5xl mx-auto flex flex-col items-center text-center space-y-6">
    <div class="h-12">__LOGO__</div>
    <span class="font-label text-[10px] text-primary tracking-[0.3em] uppercase">Energy Partners</span>
    <p class="text-white font-headline font-bold text-lg">Zackary D. Jackson</p>
    <div class="flex flex-col sm:flex-row gap-4 sm:gap-8">
      <a class="text-slate-400 hover:text-white transition text-sm" href="mailto:zack@prosper.energy">zack@prosper.energy</a>
      <a class="text-slate-400 hover:text-white transition text-sm" href="tel:434-215-4276">Call/Text Support</a>
    </div>
    <p class="text-[10px] font-label text-slate-500 uppercase tracking-widest pt-4">© 2026 PROSPER · All Rights Reserved · Powered by Solar-Fi Guy + ZDJ Ventures</p>
  </div>
</footer>

<!-- ============ STICKY MOBILE PAY BAR ============ -->
<div class="fixed bottom-0 inset-x-0 z-50 md:hidden glass border-t border-primary/20 px-4 py-3 flex items-center justify-between gap-3">
  <div>
    <p class="text-[10px] font-label text-primary tracking-widest uppercase">Sponsorship</p>
    <p class="text-white font-bold text-lg leading-none">$2,000</p>
  </div>
  <a href="__PAY_URL__" target="_blank" rel="noopener" class="flex-1 bg-primary text-on-primary text-center py-3 rounded-xl font-bold text-sm tracking-wide active:scale-95 transition">PAY &amp; LOCK →</a>
</div>

<!-- Lightbox -->
<div id="lightbox" class="fixed inset-0 z-[100] hidden items-center justify-center bg-black/90 backdrop-blur-xl p-4" onclick="closeLb(event)">
  <button onclick="closeLb(event)" aria-label="Close" class="absolute top-5 right-5 w-12 h-12 rounded-full bg-white/10 hover:bg-white/20 text-white flex items-center justify-center transition"><span class="material-symbols-outlined">close</span></button>
  <button onclick="navLb(-1,event)" aria-label="Previous" class="absolute left-3 sm:left-6 w-12 h-12 rounded-full bg-white/10 hover:bg-white/20 text-white flex items-center justify-center transition"><span class="material-symbols-outlined">chevron_left</span></button>
  <button onclick="navLb(1,event)" aria-label="Next" class="absolute right-3 sm:right-6 w-12 h-12 rounded-full bg-white/10 hover:bg-white/20 text-white flex items-center justify-center transition"><span class="material-symbols-outlined">chevron_right</span></button>
  <figure class="max-w-6xl max-h-full flex flex-col items-center gap-3" onclick="event.stopPropagation()">
    <img id="lbImg" src="" alt="" class="max-h-[80vh] max-w-full rounded-2xl shadow-2xl object-contain"/>
    <figcaption id="lbCap" class="text-white/80 text-sm font-label tracking-wide"></figcaption>
  </figure>
</div>

<script>
  // Reveal on scroll
  const io = new IntersectionObserver((entries)=>{
    entries.forEach(e=>{ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target);} });
  },{threshold:.12});
  document.querySelectorAll('.reveal').forEach(el=>io.observe(el));

  // Lightbox
  const figs = Array.from(document.querySelectorAll('#events figure'));
  let lbIdx = 0;
  const lb = document.getElementById('lightbox');
  const lbImg = document.getElementById('lbImg');
  const lbCap = document.getElementById('lbCap');
  figs.forEach((f,i)=>{
    f.style.cursor='zoom-in';
    f.addEventListener('click',()=>openLb(i));
  });
  function openLb(i){
    lbIdx=i;
    const img=figs[i].querySelector('img');
    const cap=figs[i].querySelector('figcaption');
    lbImg.src=img.src; lbImg.alt=img.alt;
    lbCap.textContent=cap?cap.innerText.replace(/\n/g,' · '):'';
    lb.classList.remove('hidden'); lb.classList.add('flex');
    document.body.style.overflow='hidden';
  }
  function closeLb(e){ if(e&&e.target.closest('figure')&&e.target.tagName!=='BUTTON')return; lb.classList.add('hidden'); lb.classList.remove('flex'); document.body.style.overflow=''; }
  function navLb(d,e){ e&&e.stopPropagation(); openLb((lbIdx+d+figs.length)%figs.length); }
  document.addEventListener('keydown',(e)=>{
    if(lb.classList.contains('hidden'))return;
    if(e.key==='Escape')closeLb(e);
    if(e.key==='ArrowLeft')navLb(-1,e);
    if(e.key==='ArrowRight')navLb(1,e);
  });
</script>
</body>
</html>
"""

html = html.replace("__QR__", QR_DATA).replace("__PAY_URL__", PAY_URL).replace("__LOGO__", LOGO_SVG)

out = "/sessions/tender-busy-newton/mnt/Sponsors Solar/prosper-sponsorship.html"
open(out, "w", encoding="utf-8").write(html)
print("WROTE", out, len(html), "bytes")
