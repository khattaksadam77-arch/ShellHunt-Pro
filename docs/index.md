---
layout: none
title: "ShellHunt-Pro — PHP Web Shell Detection & Web Shell Scanner"
description: "ShellHunt-Pro is a free, open-source defensive security tool for PHP web shell detection and static security analysis. Web shell scanner with Windows desktop GUI, CLI, SARIF export, allowlist and CI exit codes."
---
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ShellHunt-Pro — PHP Web Shell Detection &amp; Web Shell Scanner</title>
<meta name="description" content="ShellHunt-Pro is a free, open-source defensive security tool for PHP web shell detection and static security analysis. Web shell scanner with Windows desktop GUI, CLI, SARIF export, allowlist and CI exit codes.">
<meta name="keywords" content="php web shell detection, web shell scanner, static security analysis, defensive security tool, malware detection, SARIF, incident response, blue team, windows security tool">
<meta name="author" content="Zohaib Anwar">
<link rel="canonical" href="https://zohaibanwar77.github.io/ShellHunt-Pro/">
<meta property="og:type" content="website">
<meta property="og:title" content="ShellHunt-Pro — PHP Web Shell Detection &amp; Static Security Analysis">
<meta property="og:description" content="Free open-source web shell scanner with neon Windows GUI, CLI, SARIF export and CI exit codes. Read-only static analysis — scanned files are never executed.">
<meta property="og:url" content="https://zohaibanwar77.github.io/ShellHunt-Pro/">
<meta property="og:image" content="https://zohaibanwar77.github.io/ShellHunt-Pro/images/shellhunt-dashboard-v3.3.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="ShellHunt-Pro — PHP Web Shell Detection &amp; Web Shell Scanner">
<meta name="twitter:description" content="Defensive PHP web shell detection and static security analysis. Windows GUI + CLI, SARIF, allowlist, CI-ready.">
<meta name="twitter:image" content="https://zohaibanwar77.github.io/ShellHunt-Pro/images/shellhunt-dashboard-v3.3.png">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Cpath d='M50 4 88 22 82 62 50 94 18 62 12 22Z' fill='%230a1c38' stroke='%2320c8ff' stroke-width='6'/%3E%3Cpath d='M34 50l11 11 22-24' fill='none' stroke='%23a8f1ff' stroke-width='8' stroke-linecap='round'/%3E%3C/svg%3E">
<style>
:root{
  --bg:#050b18; --bg2:#0a1020; --panel:rgba(10,24,48,.72); --panel2:rgba(13,30,58,.85);
  --line:rgba(42,140,255,.28); --text:#e8f1ff; --muted:#9db2cf; --cyan:#20c8ff;
  --violet:#7c5cff; --green:#08d69b; --amber:#ffa51f; --red:#ff365e;
  --grad:linear-gradient(92deg,#fff 10%,#7ee7ff 45%,#20c8ff 70%,#8b70ff 105%);
}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{background:var(--bg);color:var(--text);font-family:"Segoe UI",system-ui,-apple-system,Roboto,Arial,sans-serif;line-height:1.65;overflow-x:hidden}
a{color:#6fd8ff;text-decoration:none}
a:hover{text-decoration:underline}
::selection{background:rgba(32,200,255,.35)}

/* animated cyber background */
.bg{position:fixed;inset:0;z-index:-3;background:
  radial-gradient(900px 520px at 12% -6%,rgba(32,200,255,.20),transparent 60%),
  radial-gradient(820px 520px at 92% 4%,rgba(124,92,255,.20),transparent 60%),
  radial-gradient(700px 600px at 50% 108%,rgba(8,214,155,.10),transparent 60%),
  linear-gradient(180deg,#050b18,#0a1020 55%,#050b18)}
.grid{position:fixed;inset:-40%;z-index:-2;pointer-events:none;opacity:.5;
  background-image:linear-gradient(rgba(42,140,255,.09) 1px,transparent 1px),linear-gradient(90deg,rgba(42,140,255,.09) 1px,transparent 1px);
  background-size:46px 46px;transform:perspective(700px) rotateX(58deg) translateY(-12%);
  animation:gridMove 14s linear infinite;mask-image:radial-gradient(ellipse 75% 60% at 50% 32%,#000 30%,transparent 78%)}
@keyframes gridMove{from{background-position:0 0}to{background-position:0 46px}}
#particles{position:fixed;inset:0;z-index:-1;pointer-events:none}
.glow-orb{position:fixed;border-radius:50%;filter:blur(70px);z-index:-2;pointer-events:none;animation:drift 16s ease-in-out infinite alternate}
.orb1{width:380px;height:380px;background:rgba(32,200,255,.16);top:-120px;left:-80px}
.orb2{width:340px;height:340px;background:rgba(124,92,255,.16);top:22%;right:-120px;animation-delay:-6s}
@keyframes drift{from{transform:translate(0,0)}to{transform:translate(46px,64px)}}

/* nav */
nav{position:sticky;top:0;z-index:50;backdrop-filter:blur(14px);background:rgba(5,11,24,.72);border-bottom:1px solid var(--line)}
.nav-in{max-width:1180px;margin:auto;display:flex;align-items:center;gap:26px;padding:12px 22px}
.brand{display:flex;align-items:center;gap:11px;font-weight:800;font-size:1.16rem;color:#fff}
.brand:hover{text-decoration:none}
.brand svg{width:38px;height:38px;filter:drop-shadow(0 0 10px rgba(32,200,255,.65))}
.brand .pro{background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent}
.nav-links{display:flex;gap:22px;margin-left:auto}
.nav-links a{color:var(--muted);font-weight:600;font-size:.95rem}
.nav-links a:hover{color:#fff;text-decoration:none}
.btn{display:inline-flex;align-items:center;gap:9px;padding:12px 24px;border-radius:11px;font-weight:750;border:1px solid var(--line);color:var(--text);transition:.25s}
.btn:hover{text-decoration:none;transform:translateY(-2px)}
.btn-primary{background:linear-gradient(92deg,#087fca,#5228b8);border-color:#28baff;color:#fff;box-shadow:0 8px 30px rgba(32,140,255,.35)}
.btn-primary:hover{box-shadow:0 12px 38px rgba(32,140,255,.55)}
.btn-ghost{background:rgba(16,36,68,.6)}
.btn-ghost:hover{border-color:var(--cyan);box-shadow:0 0 22px rgba(32,200,255,.25)}
.nav .btn{padding:9px 18px}

.wrap{max-width:1180px;margin:auto;padding:0 22px}
section{padding:74px 0 8px}
.eyebrow{color:var(--cyan);font-weight:800;letter-spacing:.22em;font-size:.76rem;text-transform:uppercase}
h2{font-size:clamp(1.7rem,3.4vw,2.35rem);margin:8px 0 12px;background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent}
.lead{color:var(--muted);max-width:760px;font-size:1.06rem}

/* hero */
.hero{padding:76px 0 30px;text-align:center}
.hero .shield{width:118px;height:118px;margin:0 auto 16px;animation:floaty 5s ease-in-out infinite;filter:drop-shadow(0 0 26px rgba(32,200,255,.55))}
@keyframes floaty{0%,100%{transform:translateY(0)}50%{transform:translateY(-11px)}}
h1{font-size:clamp(2.6rem,6.4vw,4.4rem);line-height:1.08;font-weight:850;letter-spacing:-.01em}
h1 .grad{background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent}
.hero p.sub{color:var(--muted);font-size:clamp(1.02rem,2vw,1.22rem);max-width:820px;margin:20px auto 8px}
.hero p.sub strong{color:#dff3ff}
.badges{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin:24px 0 30px}
.badge{padding:6px 15px;border-radius:999px;border:1px solid var(--line);background:rgba(13,30,58,.75);font-size:.85rem;font-weight:700;color:#bfe9ff}
.badge b{color:var(--green)}
.cta{display:flex;gap:16px;justify-content:center;flex-wrap:wrap}
.cta .btn{font-size:1.02rem;padding:15px 32px}
.hero-note{color:var(--muted);font-size:.9rem;margin-top:16px}

/* dashboard frame */
.frame-wrap{position:relative;max-width:1020px;margin:56px auto 0}
.frame{position:relative;border:1px solid rgba(40,186,255,.5);border-radius:18px;overflow:hidden;background:#081426;
  box-shadow:0 0 0 1px rgba(124,92,255,.25),0 30px 80px rgba(0,0,0,.6),0 0 70px rgba(32,140,255,.28)}
.frame-bar{display:flex;align-items:center;gap:8px;padding:11px 16px;background:rgba(10,24,48,.95);border-bottom:1px solid var(--line)}
.dot{width:12px;height:12px;border-radius:50%}
.frame-bar span{color:var(--muted);font-size:.85rem;margin-left:10px;font-family:Consolas,monospace}
.frame img{display:block;width:100%;height:auto}
.scanline{position:absolute;left:0;right:0;height:90px;top:-90px;pointer-events:none;
  background:linear-gradient(180deg,transparent,rgba(32,200,255,.16) 55%,rgba(32,200,255,.55) 92%,#a8f1ff);
  animation:scan 4.6s ease-in-out infinite}
@keyframes scan{0%{top:-90px;opacity:0}12%{opacity:1}52%{top:100%;opacity:1}64%,100%{top:100%;opacity:0}}
.chip{position:absolute;padding:10px 16px;border-radius:12px;background:rgba(8,20,40,.92);border:1px solid var(--line);
  font-size:.86rem;font-weight:700;box-shadow:0 14px 34px rgba(0,0,0,.5);animation:floaty 6s ease-in-out infinite;backdrop-filter:blur(6px)}
.chip small{display:block;color:var(--muted);font-weight:600}
.chip1{top:34px;left:-34px}.chip2{bottom:52px;right:-30px;animation-delay:-3s}
.chip .g{color:var(--green)}.chip .c{color:var(--cyan)}

/* terminal */
.term{max-width:860px;margin:44px auto 0;border:1px solid var(--line);border-radius:16px;overflow:hidden;background:rgba(4,10,22,.92);box-shadow:0 24px 60px rgba(0,0,0,.55),0 0 44px rgba(124,92,255,.18);text-align:left}
.term-bar{display:flex;gap:8px;align-items:center;padding:11px 16px;background:rgba(13,30,58,.9);border-bottom:1px solid var(--line)}
.term-bar span{color:var(--muted);font-size:.85rem;margin-left:8px;font-family:Consolas,monospace}
.term pre{padding:22px 24px;font-family:Consolas,"Courier New",monospace;font-size:.95rem;line-height:1.75;white-space:pre-wrap;min-height:236px}
.t-cmd{color:#a8f1ff}.t-ok{color:var(--green)}.t-warn{color:var(--amber)}.t-dim{color:#7e93b5}.t-red{color:var(--red)}
.cursor{display:inline-block;width:9px;height:1.05em;background:var(--cyan);vertical-align:text-bottom;animation:blink 1s steps(1) infinite}
@keyframes blink{50%{opacity:0}}

/* cards */
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:38px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:18px;padding:28px 26px;transition:.3s;backdrop-filter:blur(8px)}
.card:hover{transform:translateY(-7px);border-color:var(--cyan);box-shadow:0 22px 46px rgba(0,0,0,.5),0 0 34px rgba(32,200,255,.22)}
.card .icon{width:54px;height:54px;border-radius:15px;display:grid;place-items:center;margin-bottom:17px;
  background:linear-gradient(140deg,rgba(32,200,255,.18),rgba(124,92,255,.18));border:1px solid var(--line)}
.card .icon svg{width:28px;height:28px;stroke:var(--cyan);fill:none;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.card h3{font-size:1.13rem;margin-bottom:9px}
.card p{color:var(--muted);font-size:.97rem}
.card code{color:#a8f1ff;background:rgba(32,200,255,.1);padding:1px 7px;border-radius:6px;font-size:.88em}

/* steps + formats */
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:38px}
.step{background:var(--panel);border:1px solid var(--line);border-radius:18px;padding:28px 26px;position:relative}
.step .num{font-size:2.5rem;font-weight:850;background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent;line-height:1}
.step h3{margin:12px 0 8px;font-size:1.1rem}
.step p{color:var(--muted);font-size:.97rem}
.formats{display:flex;flex-wrap:wrap;gap:12px;margin-top:30px;align-items:center}
.formats .lbl{color:var(--muted);font-weight:700}
.fmt{padding:9px 20px;border-radius:11px;font-weight:800;font-family:Consolas,monospace;border:1px solid var(--line);background:var(--panel2)}
.fmt:nth-child(2){color:var(--cyan)}.fmt:nth-child(3){color:var(--green)}.fmt:nth-child(4){color:var(--amber)}.fmt:nth-child(5){color:#b9a5ff}
pre.cli{margin-top:26px;background:rgba(4,10,22,.92);border:1px solid var(--line);border-radius:16px;padding:24px;overflow-x:auto;
  font-family:Consolas,"Courier New",monospace;font-size:.94rem;line-height:1.8;color:#cfe6ff}
pre.cli .cm{color:#7e93b5}
.note{margin-top:24px;border-left:4px solid var(--amber);background:rgba(255,165,31,.08);padding:16px 20px;border-radius:0 14px 14px 0;color:#f3e2c2}

/* faq */
details{background:var(--panel);border:1px solid var(--line);border-radius:15px;margin-top:15px;overflow:hidden;transition:.25s}
details:hover{border-color:rgba(40,186,255,.6)}
summary{cursor:pointer;padding:19px 24px;font-weight:750;font-size:1.03rem;list-style:none;display:flex;justify-content:space-between;gap:16px}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";color:var(--cyan);font-size:1.35rem;line-height:1;transition:.25s}
details[open ] summary::after{transform:rotate(45deg)}
details .ans{padding:0 24px 21px;color:var(--muted)}
details .ans code{color:#a8f1ff}

/* download cta + footer */
.dl{margin:80px 0 10px;text-align:center;background:linear-gradient(140deg,rgba(8,127,202,.20),rgba(82,40,184,.20));
  border:1px solid rgba(40,186,255,.45);border-radius:24px;padding:56px 30px;box-shadow:0 0 60px rgba(32,140,255,.18)}
.dl h2{margin-top:0}
.dl p{color:var(--muted);max-width:680px;margin:0 auto 28px}
footer{margin-top:76px;border-top:1px solid var(--line);background:rgba(5,11,24,.8);backdrop-filter:blur(10px)}
.foot{max-width:1180px;margin:auto;padding:44px 22px 34px;display:flex;flex-wrap:wrap;gap:30px;justify-content:space-between}
.foot .who{max-width:430px;color:var(--muted)}
.foot .who b{color:#fff}
.foot h4{margin-bottom:13px;font-size:.95rem;letter-spacing:.08em;text-transform:uppercase;color:#bfe9ff}
.foot ul{list-style:none}
.foot li{margin:8px 0}
.foot a{color:var(--muted)}
.foot a:hover{color:#fff}
.copy{border-top:1px solid rgba(42,140,255,.16);text-align:center;color:#7186a6;padding:19px;font-size:.9rem}


/* contact */
.contact-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:34px}
.contact-card{position:relative;display:block;padding:34px 26px 28px;border-radius:20px;text-align:center;color:var(--text);
  background:linear-gradient(160deg,rgba(16,34,66,.72),rgba(8,18,38,.78));border:1px solid var(--line);
  backdrop-filter:blur(12px);overflow:hidden;transition:transform .35s ease,box-shadow .35s ease,border-color .35s ease}
.contact-card::before{content:"";position:absolute;inset:-40% -20% auto;height:70%;opacity:.55;filter:blur(38px);transition:opacity .35s}
.contact-card:hover{text-decoration:none;transform:translateY(-8px)}
.contact-card .tile{position:relative;width:78px;height:78px;margin:0 auto 18px;border-radius:22px;display:grid;place-items:center;
  animation:contactFloat 3.6s ease-in-out infinite}
.contact-card:nth-child(2) .tile{animation-delay:.7s}
.contact-card:nth-child(3) .tile{animation-delay:1.4s}
.contact-card .tile svg{width:42px;height:42px;fill:#fff;position:relative;z-index:1}
.contact-card .tile::after{content:"";position:absolute;inset:-7px;border-radius:27px;border:2px solid currentColor;opacity:0;animation:contactPulse 2.6s ease-out infinite}
.contact-card h3{margin:0 0 7px;font-size:1.22rem}
.contact-card p{margin:0;color:var(--muted);font-weight:650;word-break:break-word}
.contact-card .go{display:inline-block;margin-top:17px;font-weight:800;font-size:.92rem}
.c-linkedin{color:#2ea6ff}.c-linkedin::before{background:radial-gradient(circle,#0a66c2,transparent 70%)}
.c-linkedin .tile{background:linear-gradient(140deg,#0a66c2,#2ea6ff);box-shadow:0 14px 36px rgba(10,102,194,.55)}
.c-linkedin:hover{border-color:#2ea6ff;box-shadow:0 22px 54px rgba(10,102,194,.38)}
.c-whatsapp{color:#25d366}.c-whatsapp::before{background:radial-gradient(circle,#128c4a,transparent 70%)}
.c-whatsapp .tile{background:linear-gradient(140deg,#128c4a,#25d366);box-shadow:0 14px 36px rgba(37,211,102,.48)}
.c-whatsapp:hover{border-color:#25d366;box-shadow:0 22px 54px rgba(37,211,102,.34)}
.c-email{color:#a78bff}.c-email::before{background:radial-gradient(circle,#7c5cff,transparent 70%)}
.c-email .tile{background:linear-gradient(140deg,#7c5cff,#20c8ff);box-shadow:0 14px 36px rgba(124,92,255,.52)}
.c-email:hover{border-color:#a78bff;box-shadow:0 22px 54px rgba(124,92,255,.36)}
@keyframes contactFloat{0%,100%{transform:translateY(0)}50%{transform:translateY(-7px)}}
@keyframes contactPulse{0%{opacity:.65;transform:scale(.92)}70%,100%{opacity:0;transform:scale(1.14)}}
.foot-contact{display:flex;gap:12px;margin-top:18px}
.foot-contact a{width:42px;height:42px;border-radius:13px;display:grid;place-items:center;border:1px solid var(--line);transition:.25s}
.foot-contact a svg{width:22px;height:22px;fill:#fff}
.foot-contact a:hover{transform:translateY(-3px);text-decoration:none}
.foot-contact .f-in{background:linear-gradient(140deg,#0a66c2,#2ea6ff)}
.foot-contact .f-wa{background:linear-gradient(140deg,#128c4a,#25d366)}
.foot-contact .f-em{background:linear-gradient(140deg,#7c5cff,#20c8ff)}
@media(max-width:900px){.contact-grid{grid-template-columns:1fr 1fr}}
@media(max-width:600px){.contact-grid{grid-template-columns:1fr}}

/* reveal */
.reveal{opacity:0;transform:translateY(34px);transition:opacity .8s ease,transform .8s ease}
.reveal.in{opacity:1;transform:none}

@media(max-width:900px){
  .cards,.steps{grid-template-columns:1fr 1fr}
  .chip{display:none}
  .nav-links{display:none}
}
@media(max-width:600px){
  .cards,.steps{grid-template-columns:1fr}
  section{padding-top:54px}
  .hero{padding-top:52px}
  .term pre{font-size:.82rem;min-height:0}
}
@media(prefers-reduced-motion:reduce){
  *,*::before,*::after{animation:none!important;transition:none!important}
  html{scroll-behavior:auto}
  .reveal{opacity:1;transform:none}
  .scanline{display:none}
}
</style>
</head>
<body>
<div class="bg" aria-hidden="true"></div>
<div class="grid" aria-hidden="true"></div>
<div class="glow-orb orb1" aria-hidden="true"></div>
<div class="glow-orb orb2" aria-hidden="true"></div>
<canvas id="particles" aria-hidden="true"></canvas>

<nav aria-label="Main">
  <div class="nav-in">
    <a class="brand" href="#top" aria-label="ShellHunt-Pro home">
      <svg viewBox="0 0 100 100" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#20c8ff"/><stop offset="1" stop-color="#7c5cff"/></linearGradient></defs><path d="M50 4 88 22 82 62 50 94 18 62 12 22Z" fill="#0a1c38" stroke="url(#lg)" stroke-width="5"/><path d="M50 15 77 28 72 58 50 82 28 58 23 28Z" fill="#0d2a52" stroke="#3f7fff" stroke-width="2"/><path d="M36 42c3-9 8-13 14-13s11 4 14 13l-2 17c-4 4-8 6-12 6s-8-2-12-6Z" fill="#020817"/><path d="M41 47l6-2M53 45l6 2" stroke="#42d7ff" stroke-width="3" stroke-linecap="round"/><circle cx="68" cy="68" r="11" fill="rgba(15,49,88,.95)" stroke="#d8f4ff" stroke-width="4"/><path d="M76 76l11 11" stroke="#e8f8ff" stroke-width="6" stroke-linecap="round"/></svg>
      ShellHunt<span class="pro">-Pro</span>
    </a>
    <div class="nav-links">
      <a href="#features">Features</a>
      <a href="#how">How it works</a>
      <a href="#cli">CLI</a>
      <a href="#faq">FAQ</a>
      <a href="#contact">Contact</a>
    </div>
    <a class="btn btn-primary" href="https://github.com/zohaibanwar77/ShellHunt-Pro/releases/download/v3.3.0/ShellHunt-Setup-3.3.0-Windows-x64.exe">Download v3.3.0</a>
  </div>
</nav>

<main id="top" class="wrap">
  <header class="hero">
    <svg class="shield" viewBox="0 0 100 100" role="img" aria-label="ShellHunt-Pro shield logo"><defs><linearGradient id="hg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#20c8ff"/><stop offset="1" stop-color="#7c5cff"/></linearGradient></defs><path d="M50 4 88 22 82 62 50 94 18 62 12 22Z" fill="#0a1c38" stroke="url(#hg)" stroke-width="4"/><path d="M50 15 77 28 72 58 50 82 28 58 23 28Z" fill="#0d2a52" stroke="#3f7fff" stroke-width="2"/><path d="M36 42c3-9 8-13 14-13s11 4 14 13l-2 17c-4 4-8 6-12 6s-8-2-12-6Z" fill="#020817"/><path d="M41 47l6-2M53 45l6 2" stroke="#42d7ff" stroke-width="3" stroke-linecap="round"/><circle cx="68" cy="68" r="11" fill="rgba(15,49,88,.95)" stroke="#d8f4ff" stroke-width="4"/><path d="M76 76l11 11" stroke="#e8f8ff" stroke-width="6" stroke-linecap="round"/></svg>
    <p class="eyebrow">Defensive Security Tool</p>
    <h1>ShellHunt<span class="grad">-Pro</span><br>PHP Web Shell Detection<br>&amp; Static Security Analysis</h1>
    <p class="sub"><strong>ShellHunt-Pro is a free, open-source web shell scanner</strong> that finds suspicious PHP web shells and malicious scripts hiding in a website's files. Read-only static analysis only — scanned files are never executed, edited or deleted, so it is safe for incident-response triage.</p>
    <div class="badges" aria-label="Highlights">
      <span class="badge"><b>v3.3.0</b> released</span>
      <span class="badge">Windows GUI</span>
      <span class="badge">CLI + CI</span>
      <span class="badge">SARIF 2.1.0</span>
      <span class="badge">Allowlist</span>
      <span class="badge">MIT License</span>
    </div>
    <div class="cta">
      <a class="btn btn-primary" href="https://github.com/zohaibanwar77/ShellHunt-Pro/releases/download/v3.3.0/ShellHunt-Setup-3.3.0-Windows-x64.exe">⬇ Download for Windows</a>
      <a class="btn btn-ghost" href="https://github.com/zohaibanwar77/ShellHunt-Pro">View on GitHub</a>
    </div>
    <p class="hero-note">Windows 10/11 x64 · per-user install · no separate Python required · free &amp; open source</p>

    <div class="frame-wrap reveal">
      <div class="chip chip1"><span class="g">●</span> Read-only scan<small>files never executed</small></div>
      <div class="chip chip2"><span class="c">SARIF</span> + CI exit codes<small>GitHub code scanning ready</small></div>
      <figure class="frame">
        <div class="frame-bar" aria-hidden="true"><span class="dot" style="background:#ff365e"></span><span class="dot" style="background:#ffa51f"></span><span class="dot" style="background:#08d69b"></span><span>ShellHunt Desktop • v3.3.0 — Security Overview</span></div>
        <img src="images/shellhunt-dashboard-v3.3.png" alt="ShellHunt-Pro v3.3.0 dashboard — web shell scanner with Quick Scan and full Scan Report" width="1280" height="800">
        <div class="scanline" aria-hidden="true"></div>
      </figure>
      <figcaption class="hero-note">Real screenshot after scanning the included sample fixtures. Every number shown comes from the actual scan — no sample data is presented as results.</figcaption>
    </div>

    <div class="term reveal" aria-label="Terminal example">
      <div class="term-bar" aria-hidden="true"><span class="dot" style="background:#ff365e"></span><span class="dot" style="background:#ffa51f"></span><span class="dot" style="background:#08d69b"></span><span>shellhunt — CLI scan</span></div>
      <pre id="termOut" aria-live="off"></pre>
    </div>
  </header>

  <section id="features" class="reveal">
    <p class="eyebrow">Features</p>
    <h2>Built for defenders</h2>
    <p class="lead">Everything you need to hunt web shells in a web root, review the evidence, and wire the results into your pipeline — without ever running the suspicious code.</p>
    <div class="cards">
      <article class="card">
        <div class="icon"><svg viewBox="0 0 24 24"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21M8 10.5h5M10.5 8v5"/></svg></div>
        <h3>PHP Web Shell Detection</h3>
        <p>Heuristic indicators for common web-shell patterns: code execution, encoded/obfuscated blobs, request-driven command execution and suspicious file operations.</p>
      </article>
      <article class="card">
        <div class="icon"><svg viewBox="0 0 24 24"><path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6Z"/><path d="M9 12l2 2 4-4"/></svg></div>
        <h3>Read-Only Static Analysis</h3>
        <p>Scanned content is read as data only — never executed, edited, deleted or quarantined. Safe to run on a suspected compromised server.</p>
      </article>
      <article class="card">
        <div class="icon"><svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="13" rx="2"/><path d="M3 9h18M7 21h10M12 17v4"/></svg></div>
        <h3>Windows Desktop GUI</h3>
        <p>Neon Security Overview with Quick Scan, a full Scan Report panel — verdict, complete statistics, top findings — risk charts and per-file evidence.</p>
      </article>
      <article class="card">
        <div class="icon"><svg viewBox="0 0 24 24"><path d="M4 17l6-5-6-5M12 19h8"/></svg></div>
        <h3>CLI &amp; CI Exit Codes</h3>
        <p>Automate scans on Linux, macOS and CI. <code>--fail-on medium</code> fails your pipeline when Medium or High findings appear.</p>
      </article>
      <article class="card">
        <div class="icon"><svg viewBox="0 0 24 24"><path d="M6 3h9l4 4v14H6Z"/><path d="M15 3v4h4M9 13h6M9 17h6"/></svg></div>
        <h3>SARIF &amp; Rich Reports</h3>
        <p>SARIF 2.1.0 export for GitHub code scanning, plus JSON, TXT and HTML reports — HTML findings include line numbers and SHA-256 fingerprints.</p>
      </article>
      <article class="card">
        <div class="icon"><svg viewBox="0 0 24 24"><path d="M5 12a7 7 0 1 0 2-4.9M5 4v4h4"/><path d="M12 8v4l3 2"/></svg></div>
        <h3>Allowlist, Baseline &amp; Rules</h3>
        <p>Suppress known-good files by path or SHA-256, compare baselines to spot new suspicious files, and add your own custom JSON detection rules.</p>
      </article>
    </div>
  </section>

  <section id="how" class="reveal">
    <p class="eyebrow">How it works</p>
    <h2>From folder to verdict in minutes</h2>
    <div class="steps">
      <article class="step"><div class="num">01</div><h3>Point it at a folder</h3><p>Choose a folder you are authorized to inspect — for example a website's web root copied from a server under investigation.</p></article>
      <article class="step"><div class="num">02</div><h3>Static scan &amp; scoring</h3><p>Supported script files are recursively inspected for suspicious indicators. Context signals only add weight when a content indicator exists, so clean recently-modified files are not flagged.</p></article>
      <article class="step"><div class="num">03</div><h3>Review &amp; export</h3><p>Findings are grouped High / Medium / Low with evidence for every indicator. Export reports, allowlist known-good files, and re-scan with a baseline.</p></article>
    </div>
    <div class="formats" aria-label="Report formats">
      <span class="lbl">Report formats:</span>
      <span class="fmt">JSON</span><span class="fmt">TXT</span><span class="fmt">HTML</span><span class="fmt">SARIF</span>
    </div>
    <div class="note"><strong>Defensive triage tool:</strong> ShellHunt-Pro helps you find and review suspicious files. It does not remove malware, and a clean result is not a guarantee that a server is safe — always review findings and follow proper incident-response practice.</div>
  </section>

  <section id="cli" class="reveal">
    <p class="eyebrow">Command line</p>
    <h2>CLI usage</h2>
    <p class="lead">Install from source with <code>pip install .</code> for the <code>shellhunt</code> console command, or <code>pip install ".[gui]"</code> for the desktop interface.</p>
    <pre class="cli"><span class="cm"># Scan a web root and write reports</span>
python shellhunt.py /path/to/webroot --out report

<span class="cm"># Fail CI on Medium/High findings, with SARIF export</span>
python shellhunt.py /path/to/webroot --out report --sarif --fail-on medium

<span class="cm"># Suppress known-good files with an allowlist</span>
python shellhunt.py /path/to/webroot --out report --allowlist allowlist.txt</pre>
  </section>

  <section id="faq" class="reveal">
    <p class="eyebrow">FAQ</p>
    <h2>Frequently asked questions</h2>
    <details>
      <summary>What is a web shell?</summary>
      <div class="ans">A web shell is a malicious script uploaded to a web server that gives an attacker remote control through the browser — running commands, browsing files and uploading more malware. Web shells are commonly written in PHP and hidden among legitimate website files, which is exactly what ShellHunt-Pro's PHP web shell detection is designed to surface.</div>
    </details>
    <details>
      <summary>How do I scan my website for web shells?</summary>
      <div class="ans">Download the Windows installer, open ShellHunt Desktop, choose the folder containing your website files on the Overview Quick Scan panel, and press <strong>Start Scan</strong>. Review the Scan Report and Findings, then export a report. On Linux/macOS or in CI, use the CLI shown above.</div>
    </details>
    <details>
      <summary>Is ShellHunt-Pro free and open source?</summary>
      <div class="ans">Yes. ShellHunt-Pro is free and open source under the MIT license. The full source code, issues and releases are on <a href="https://github.com/zohaibanwar77/ShellHunt-Pro">GitHub</a>.</div>
    </details>
    <details>
      <summary>Does it support Windows?</summary>
      <div class="ans">Yes — v3.3.0 ships a Windows 10/11 x64 installer with the full desktop GUI. The CLI also runs on Linux and macOS with Python 3.10+. The Windows EXE bundles the identical desktop GUI source, so the installed interface always matches the source GUI.</div>
    </details>
    <details>
      <summary>Does it execute or delete suspicious files?</summary>
      <div class="ans">No. Scanning is read-only static analysis. Files are never executed, edited, deleted or quarantined; you decide what to do with each finding.</div>
    </details>
    <details>
      <summary>Can I use it in CI / GitHub code scanning?</summary>
      <div class="ans">Yes. <code>--fail-on medium</code> (or <code>high</code>/<code>low</code>) makes the CLI exit non-zero when findings meet the threshold, and <code>--sarif</code> produces a SARIF 2.1.0 report for GitHub code scanning.</div>
    </details>
    <details>
      <summary>Why does Windows SmartScreen warn about the installer?</summary>
      <div class="ans">The installer is not code-signed yet, so Windows SmartScreen may show an unrecognized-publisher warning. Only download ShellHunt-Pro from the official GitHub repository linked on this page.</div>
    </details>
  </section>

  <div class="dl reveal" id="download">
    <p class="eyebrow">Download</p>
    <h2>Get ShellHunt-Pro v3.3.0</h2>
    <p>Windows installer with the full neon desktop GUI — Quick Scan, full Scan Report, risk charts and findings evidence. Free and open source under the MIT license.</p>
    <div class="cta">
      <a class="btn btn-primary" href="https://github.com/zohaibanwar77/ShellHunt-Pro/releases/download/v3.3.0/ShellHunt-Setup-3.3.0-Windows-x64.exe">⬇ ShellHunt-Setup-3.3.0-Windows-x64.exe</a>
      <a class="btn btn-ghost" href="https://github.com/zohaibanwar77/ShellHunt-Pro/releases">All releases</a>
    </div>
  </div>

  <section id="contact" class="reveal">
    <p class="eyebrow">Contact</p>
    <h2>Connect with Zohaib Anwar</h2>
    <p class="lead">Questions, feedback or detection-rule ideas for ShellHunt-Pro? Reach out on LinkedIn, WhatsApp or email.</p>
    <div class="contact-grid">
      <a class="contact-card c-linkedin" href="https://www.linkedin.com/in/zohaib-anwar-953760386" target="_blank" rel="noopener" aria-label="Zohaib Anwar on LinkedIn">
        <span class="tile"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.45 20.45h-3.55v-5.57c0-1.33-.03-3.04-1.85-3.04-1.86 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.47-.9 1.63-1.85 3.36-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.12 2.06 2.06 0 0 1 0 4.12zM7.12 20.45H3.56V9h3.56v11.45z"/></svg></span>
        <h3>LinkedIn</h3>
        <p>Zohaib Anwar</p>
        <span class="go">Connect on LinkedIn →</span>
      </a>
      <a class="contact-card c-whatsapp" href="https://wa.me/923365426562?text=Assalam-o-Alaikum%20Zohaib%2C%20I%20found%20ShellHunt-Pro%20and%20wanted%20to%20connect." target="_blank" rel="noopener" aria-label="Chat with Zohaib Anwar on WhatsApp">
        <span class="tile"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.65.07-.3-.15-1.25-.46-2.39-1.47-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.61.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.8.37-.27.3-1.04 1.02-1.04 2.5 0 1.47 1.07 2.9 1.22 3.1.15.2 2.11 3.22 5.1 4.51.71.31 1.27.49 1.7.63.72.23 1.37.2 1.89.12.57-.09 1.76-.72 2.01-1.42.25-.7.25-1.3.17-1.42-.07-.12-.27-.2-.57-.35zM12.05 21.79h-.01a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 1 1 8.38 4.63zm0-21.79C5.5 0 .16 5.34.16 11.9c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.9 11.9 0 0 0 5.68 1.45h.01c6.55 0 11.89-5.34 11.89-11.9C23.94 5.34 18.6 0 12.05 0z"/></svg></span>
        <h3>WhatsApp</h3>
        <p>+92 336 5426562</p>
        <span class="go">Start WhatsApp chat →</span>
      </a>
      <a class="contact-card c-email" href="mailto:khattaksadam77@gmail.com" aria-label="Email Zohaib Anwar">
        <span class="tile"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M22 6c0-1.1-.9-2-2-2H4C2.9 4 2 4.9 2 6v12c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6zm-2 0-8 5-8-5h16zm0 12H4V8l8 5 8-5v10z"/></svg></span>
        <h3>Email</h3>
        <p>khattaksadam77@gmail.com</p>
        <span class="go">Send an email →</span>
      </a>
    </div>
  </section>
</main>

<footer>
  <div class="foot">
    <div class="who">
      <a class="brand" href="#top">ShellHunt<span class="pro">-Pro</span></a>
      <p style="margin-top:14px">Built by <b>Zohaib Anwar</b>, a Network Engineer from Pakistan working in Windows &amp; Linux administration and IT support, focused on cybersecurity and defensive security tools.</p>
      <div class="foot-contact">
        <a class="f-in" href="https://www.linkedin.com/in/zohaib-anwar-953760386" target="_blank" rel="noopener" aria-label="LinkedIn"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.45 20.45h-3.55v-5.57c0-1.33-.03-3.04-1.85-3.04-1.86 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.47-.9 1.63-1.85 3.36-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.12 2.06 2.06 0 0 1 0 4.12zM7.12 20.45H3.56V9h3.56v11.45z"/></svg></a>
        <a class="f-wa" href="https://wa.me/923365426562?text=Assalam-o-Alaikum%20Zohaib%2C%20I%20found%20ShellHunt-Pro%20and%20wanted%20to%20connect." target="_blank" rel="noopener" aria-label="WhatsApp"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.65.07-.3-.15-1.25-.46-2.39-1.47-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.61.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.8.37-.27.3-1.04 1.02-1.04 2.5 0 1.47 1.07 2.9 1.22 3.1.15.2 2.11 3.22 5.1 4.51.71.31 1.27.49 1.7.63.72.23 1.37.2 1.89.12.57-.09 1.76-.72 2.01-1.42.25-.7.25-1.3.17-1.42-.07-.12-.27-.2-.57-.35zM12.05 21.79h-.01a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 1 1 8.38 4.63zm0-21.79C5.5 0 .16 5.34.16 11.9c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.9 11.9 0 0 0 5.68 1.45h.01c6.55 0 11.89-5.34 11.89-11.9C23.94 5.34 18.6 0 12.05 0z"/></svg></a>
        <a class="f-em" href="mailto:khattaksadam77@gmail.com" aria-label="Email"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M22 6c0-1.1-.9-2-2-2H4C2.9 4 2 4.9 2 6v12c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6zm-2 0-8 5-8-5h16zm0 12H4V8l8 5 8-5v10z"/></svg></a>
      </div>
    </div>
    <div>
      <h4>Project</h4>
      <ul>
        <li><a href="https://github.com/zohaibanwar77/ShellHunt-Pro">GitHub repository</a></li>
        <li><a href="https://github.com/zohaibanwar77/ShellHunt-Pro/releases/tag/v3.3.0">v3.3.0 release</a></li>
        <li><a href="https://github.com/users/zohaibanwar77/projects/2">Roadmap project</a></li>
      </ul>
    </div>
    <div>
      <h4>Community</h4>
      <ul>
        <li><a href="https://github.com/zohaibanwar77/ShellHunt-Pro/discussions">Discussions</a></li>
        <li><a href="https://github.com/zohaibanwar77/ShellHunt-Pro/issues">Issues</a></li>
        <li><a href="https://github.com/zohaibanwar77">Author profile</a></li>
      </ul>
    </div>
  </div>
  <div class="copy">
    <h4 style="margin:0 0 8px;color:var(--text)">Code signing policy</h4>
    Free code signing provided by <a href="https://about.signpath.io/">SignPath.io</a>, certificate by <a href="https://signpath.org/">SignPath Foundation</a>. Only the Windows installer and packaged app built by GitHub Actions from tagged releases of the public repository are signed — never local builds. Author/Reviewer/Approver: Zohaib Anwar (@zohaibanwar77), MFA enabled. ShellHunt-Pro is defensive and read-only: it never executes or exploits scanned files, and collects no telemetry. <a href="https://github.com/zohaibanwar77/ShellHunt-Pro/blob/main/docs/CODE_SIGNING.md">Full policy</a>
  </div>
  <div class="copy">ShellHunt-Pro v3.3.0 · Defensive PHP web shell detection &amp; static security analysis · MIT License · Read-only scanning — a clean result is not a guarantee a server is safe.</div>
</footer>

<script>
(function(){
  "use strict";
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* scroll reveal */
  var els = document.querySelectorAll(".reveal");
  if (reduced || !("IntersectionObserver" in window)) {
    els.forEach(function(e){ e.classList.add("in"); });
  } else {
    var io = new IntersectionObserver(function(entries){
      entries.forEach(function(en){
        if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
      });
    }, {threshold: 0.12});
    els.forEach(function(e){ io.observe(e); });
  }

  /* particle field */
  var canvas = document.getElementById("particles");
  if (canvas && !reduced) {
    var ctx = canvas.getContext("2d"), W, H, pts = [];
    function resize(){
      W = canvas.width = window.innerWidth;
      H = canvas.height = window.innerHeight;
      var n = Math.min(90, Math.floor(W * H / 22000));
      pts = [];
      for (var i = 0; i < n; i++) pts.push({
        x: Math.random()*W, y: Math.random()*H,
        vx: (Math.random()-.5)*.35, vy: (Math.random()-.5)*.35,
        r: Math.random()*1.8+.6,
        c: Math.random() < .75 ? "32,200,255" : "139,112,255"
      });
    }
    resize();
    window.addEventListener("resize", resize);
    (function tick(){
      ctx.clearRect(0,0,W,H);
      for (var i = 0; i < pts.length; i++) {
        var p = pts[i];
        p.x += p.vx; p.y += p.vy;
        if (p.x < 0 || p.x > W) p.vx *= -1;
        if (p.y < 0 || p.y > H) p.vy *= -1;
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.r, 0, 6.2832);
        ctx.fillStyle = "rgba(" + p.c + ",.55)";
        ctx.fill();
        for (var j = i+1; j < pts.length; j++) {
          var q = pts[j], dx = p.x-q.x, dy = p.y-q.y, d = dx*dx+dy*dy;
          if (d < 12000) {
            ctx.beginPath();
            ctx.moveTo(p.x,p.y); ctx.lineTo(q.x,q.y);
            ctx.strokeStyle = "rgba(42,140,255," + (0.14*(1-d/12000)) + ")";
            ctx.stroke();
          }
        }
      }
      requestAnimationFrame(tick);
    })();
  }

  /* terminal typewriter */
  var out = document.getElementById("termOut");
  var lines = [
    {t:"$ shellhunt /var/www/html --out report --sarif --fail-on medium", c:"t-cmd", type:true},
    {t:"ShellHunt-Pro v3.3.0 — defensive static analysis (read-only)", c:"t-dim"},
    {t:"Scanning supported script files…", c:"t-dim"},
    {t:"  uploads/suspicious_sample.php   Medium  score 58  command_execution, encoded_blob", c:"t-warn"},
    {t:"  uploads/encoded_fixture.php     Medium  score 31  encoded_blob", c:"t-warn"},
    {t:"  admin/obfuscation_fixture.jsp   Low     score 23  obfuscation", c:""},
    {t:"✓ 5 files scanned · 3 with indicators · 0 High / 2 Medium / 1 Low", c:"t-ok"},
    {t:"✓ Reports written: report.json · report.txt · report.html · report.sarif", c:"t-ok"},
    {t:"✗ --fail-on medium threshold met — exit code 1 (CI gate)", c:"t-red"}
  ];
  function renderAll(){
    out.innerHTML = lines.map(function(l){
      return '<span class="' + l.c + '">' + l.t.replace(/</g,"&lt;") + "</span>";
    }).join("\n");
  }
  if (!out) return;
  if (reduced) { renderAll(); return; }
  var started = false;
  function play(){
    if (started) return; started = true;
    var li = 0;
    function nextLine(){
      if (li >= lines.length) return;
      var line = lines[li++];
      var span = document.createElement("span");
      span.className = line.c;
      out.appendChild(span);
      if (line.type) {
        var cur = document.createElement("span");
        cur.className = "cursor";
        out.appendChild(cur);
        var i = 0;
        (function typeChar(){
          span.textContent = line.t.slice(0, ++i);
          if (i < line.t.length) setTimeout(typeChar, 34);
          else { cur.remove(); out.appendChild(document.createTextNode("\n")); setTimeout(nextLine, 420); }
        })();
      } else {
        span.textContent = line.t;
        out.appendChild(document.createTextNode("\n"));
        setTimeout(nextLine, 460);
      }
    }
    nextLine();
  }
  if ("IntersectionObserver" in window) {
    var tio = new IntersectionObserver(function(en){
      if (en[0].isIntersecting) { play(); tio.disconnect(); }
    }, {threshold: 0.35});
    tio.observe(out);
  } else play();
})();
</script>
</body>
</html>
