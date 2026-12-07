"""Premium motion layer: CSS3 effects + JS that drives GSAP, ScrollTrigger, AOS and Lenis
(loaded from jsDelivr in theme.layout). Every part is guarded: if a library fails to load,
the page simply shows its normal static content."""

CDN_HEAD = '''<script>try{var t=localStorage.getItem('theme');if(t)document.documentElement.dataset.theme=t}catch(e){}</script>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/aos@2.3.4/dist/aos.css" />
<script defer src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/ScrollTrigger.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/aos@2.3.4/dist/aos.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js"></script>'''

CSS = '''
/* ---- premium layer ---- */
html.lenis,html.lenis body{height:auto}
.lenis.lenis-smooth{scroll-behavior:auto!important}
.lenis.lenis-stopped{overflow:hidden}
#progress{position:fixed;left:0;top:0;height:3px;width:100%;z-index:60;transform-origin:0 50%;transform:scaleX(0);
  background:linear-gradient(90deg,var(--accent),#5fb3a0 45%,var(--rust));pointer-events:none}
.site-header{transition:box-shadow .3s ease,background-color .3s ease}
.site-header.scrolled{box-shadow:0 8px 28px -18px rgba(24,32,50,.55)}

/* gradient text */
.stat .n{background:linear-gradient(100deg,var(--navy) 10%,#2f8f7d 55%,var(--rust) 100%);background-size:160% 100%;
  -webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;color:transparent;transition:background-position .8s ease}
.stat:hover .n{background-position:100% 0}

/* hero parallax frame + glow CTA */
.hero img{inset:auto;left:0;top:-7%;height:114%;will-change:transform}
.hero .btn{box-shadow:0 0 0 0 rgba(146,200,186,.65);animation:glow 2.8s ease-in-out infinite}
@keyframes glow{0%,100%{box-shadow:0 0 0 0 rgba(146,200,186,.55)}50%{box-shadow:0 0 0 14px rgba(146,200,186,0),0 0 34px 6px rgba(146,200,186,.45)}}
.btn,.ghost{transition:background-color .25s ease,color .25s ease,box-shadow .3s ease,transform .25s ease}
.btn:hover{box-shadow:0 10px 30px -8px rgba(95,179,160,.8)}
.ghost:hover{box-shadow:0 10px 30px -10px rgba(24,32,50,.5)}

/* cards: lift, glow, spotlight that follows the cursor */
.nav-card,.mc .tile,.story,.post-card{position:relative;transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s ease,background-color .25s ease}
.nav-card:hover,.post-card:hover{transform:translateY(-6px);box-shadow:0 22px 40px -22px rgba(24,32,50,.55),0 0 0 1px rgba(146,200,186,.5)}
.story:hover{transform:translateY(-6px);box-shadow:0 26px 46px -24px rgba(24,32,50,.7)}
.mc:hover .tile{transform:translateY(-6px) scale(1.02);box-shadow:0 0 36px -4px rgba(146,200,186,.7)}
.nav-card::before,.story::before,.post-card::before{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;z-index:3;opacity:0;transition:opacity .3s ease;
  background:radial-gradient(420px circle at var(--mx,50%) var(--my,50%),rgba(255,255,255,.28),transparent 55%)}
.nav-card:hover::before,.story:hover::before,.post-card:hover::before{opacity:1}
.mc .tile{overflow:hidden}.mc .tile img{transition:transform .8s cubic-bezier(.2,.7,.2,1)}.mc:hover .tile img{transform:scale(1.08)}
.post-card img{transition:transform .8s cubic-bezier(.2,.7,.2,1)}.post-card:hover img{transform:scale(1.04)}
.big img{transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}.big:hover img{transform:scale(1.04)}

/* robot button glow */
#chat-fab.show{box-shadow:0 0 0 0 rgba(146,200,186,.6),0 10px 30px -8px rgba(24,32,50,.5);animation:glow 3s ease-in-out infinite}

/* split-heading words */
.w{display:inline-block;overflow:hidden;vertical-align:top;padding-bottom:.12em;margin-bottom:-.12em}
.w>span{display:inline-block;will-change:transform}

@media (prefers-reduced-motion:reduce){
  #progress{display:none}.hero .btn,#chat-fab.show{animation:none}
  .nav-card,.story,.post-card,.mc .tile,.mc .tile img{transition:none}
}


:root{--acc2:#d9500f;--acc3:#ff8c4d;--acc4:#a73c08;--band:#0e3a43;--band2:#1d5663;--boxfg:var(--fg)}
.box,.post-card,.grid-card{color:var(--boxfg)}
html[data-theme="camera"] .brand{color:var(--fg)}
html[data-theme="coffee"]{--bg:#f2f0ec;--fg:#2a1d18;--fg-soft:#5b4a42;--link:#1c6fc4;--accent:#2f9bff;--rust:#2f9bff;--sage:#e3d8cd;--sand:#e7ddd3;--navy:#432c23;--tile:#e9e1d8;--navbg:#e9e1d8;--btn-bg:#e7ddd3;--btn-bg-hover:#e3d8cd;--btn-fg:#432c23;--underline:#2a1d18;--acc2:#1773cc;--acc3:#6bb8ff;--acc4:#0f4f8f;--band:#432c23;--band2:#5d4034}
html[data-theme="camera"]{--bg:#262a33;--fg:#eceef2;--fg-soft:#aeb3bf;--link:#ff8a70;--accent:#ff5330;--rust:#ff5330;--sage:#c6c8d0;--sand:#3a3f4b;--navy:#1b1e25;--tile:#323744;--navbg:#323744;--card-bg:#323744;--card-border:rgba(255,255,255,.16);--btn-bg:#3a3f4b;--btn-bg-hover:#454b59;--btn-fg:#eceef2;--underline:#eceef2;--boxfg:#262a33;--acc2:#c93a1c;--acc3:#ff846a;--acc4:#8f2710;--band:#1b1e25;--band2:#323744}
html[data-theme="cabin"]{--bg:#f3f4f3;--fg:#1b2a26;--fg-soft:#4d5b56;--link:#1f3a34;--accent:#c93a5e;--rust:#c93a5e;--sage:#dbe4e0;--sand:#e4e8e5;--navy:#1f3a34;--tile:#e6ebe8;--navbg:#e6ebe8;--btn-bg:#e4e8e5;--btn-bg-hover:#dbe4e0;--btn-fg:#1f3a34;--underline:#1b2a26;--acc2:#992843;--acc3:#e36a88;--acc4:#6e1a2e;--band:#1f3a34;--band2:#2e5249}
.theme-btn{display:inline-flex;align-items:center;gap:8px;border:0;border-radius:99px;padding:6px 14px 6px 7px;margin-left:10px;cursor:pointer;font:500 15px/1 system-ui;color:#fff;white-space:nowrap;
  background:linear-gradient(180deg,var(--acc3),var(--accent) 55%,var(--acc2));box-shadow:0 1px 0 rgba(255,255,255,.5) inset,0 -3px 0 rgba(0,0,0,.18) inset,0 8px 14px -6px rgba(0,0,0,.5),0 2px 0 var(--acc4)}
.hd>.theme-btn{margin:0 10px 0 auto}
.theme-btn:active{transform:translateY(2px)}
.theme-btn i{display:inline-flex;width:24px;height:24px;border-radius:50%;overflow:hidden;box-shadow:0 0 0 2px rgba(255,255,255,.8)}
.theme-btn i s{flex:1;display:block}
/* Teal/orange theme: 3D buttons and cards, headline, ribbon */
.intro h2{font-size:clamp(40px,6vw,96px);font-weight:700;line-height:.98;letter-spacing:-.02em}
.intro h2 em{font-style:normal;color:var(--accent)}
.btn{color:#fff;background:linear-gradient(180deg,var(--acc3),var(--accent) 55%,var(--acc2));box-shadow:0 1px 0 rgba(255,255,255,.5) inset,0 -3px 0 rgba(0,0,0,.18) inset,0 10px 18px -6px var(--accent),0 3px 0 var(--acc4);transition:transform .15s,box-shadow .15s}
.btn:hover{transform:translateY(2px);box-shadow:0 1px 0 rgba(255,255,255,.5) inset,0 -2px 0 rgba(0,0,0,.18) inset,0 6px 10px -6px rgba(0,0,0,.5),0 1px 0 var(--acc4)}
.nav-card{color:#fff;background:linear-gradient(160deg,var(--acc3),var(--accent) 60%,var(--acc2))}
.nav-card,.mc .tile,.box{box-shadow:0 1px 0 rgba(255,255,255,.6) inset,0 -2px 0 rgba(0,0,0,.08) inset,0 22px 40px -22px rgba(0,0,0,.45),0 4px 0 rgba(0,0,0,.08)}
.site-footer{background:radial-gradient(900px 400px at 20% 0,var(--band2),var(--band) 70%)}
.chat-msg.me,.chat-form button{color:#fff}
.rb{margin:clamp(30px,5vw,70px) calc(50% - 50vw) 0;width:100vw;background:var(--band);overflow:hidden;border-radius:40px}
.rib{position:relative;height:clamp(460px,46vw,680px)}
.rib .c{position:absolute;left:0;top:0;width:clamp(240px,23vw,360px);aspect-ratio:4/5;border-radius:18px;padding:22px;display:flex;flex-direction:column;justify-content:space-between;color:#fff;
  background:linear-gradient(160deg,var(--band2),var(--band));border:1px solid rgba(255,255,255,.12);box-shadow:0 1px 0 rgba(255,255,255,.25) inset,0 28px 40px -18px rgba(0,0,0,.7);will-change:transform}
.rib .c b{align-self:flex-start;font:600 13px/1 system-ui;padding:7px 12px;border-radius:99px;background:var(--accent);color:#fff;box-shadow:0 2px 0 var(--acc2)}
.rib .c small{display:block;opacity:.7;font:13px system-ui}
.rib .c span{display:block;font:700 clamp(19px,1.8vw,26px)/1.12 var(--head);margin-top:6px}
.rib .c:hover{filter:brightness(1.1);box-shadow:0 1px 0 rgba(255,255,255,.3) inset,0 40px 60px -20px rgba(0,0,0,.8)}
@media (max-width:700px){.rib .c{width:72vw}}

/* Header: name and menu links share the 3D pill look of the colour button */
.brand,.topnav a{display:inline-flex;align-items:center;border:0;border-radius:99px;color:#fff!important;white-space:nowrap;
  background:linear-gradient(180deg,var(--acc3),var(--accent) 55%,var(--acc2));box-shadow:0 1px 0 rgba(255,255,255,.5) inset,0 -3px 0 rgba(0,0,0,.18) inset,0 8px 14px -6px rgba(0,0,0,.5),0 2px 0 var(--acc4);transition:transform .15s,box-shadow .15s}
.brand{padding:12px 24px;font-size:clamp(18px,2vw,24px)}
.topnav{align-items:center;gap:10px}
.topnav a{font:500 16px/1 system-ui;padding:12px 18px;border-bottom:0}
.topnav a:hover{transform:translateY(2px);box-shadow:0 1px 0 rgba(255,255,255,.5) inset,0 -2px 0 rgba(0,0,0,.18) inset,0 4px 8px -6px rgba(0,0,0,.5),0 0 0 var(--acc4);border-bottom:0}
.topnav a.on{transform:translateY(2px);filter:brightness(.88);box-shadow:0 2px 4px rgba(0,0,0,.35) inset,0 0 0 var(--acc4)}
.theme-btn{margin-left:0}
html[data-theme="camera"] .brand{color:#fff}

/* Header v2: bigger text, wider spacing, menu button matches */
.brand{padding:15px 30px;font-size:clamp(20px,2.3vw,28px)}
.topnav{gap:clamp(14px,1.8vw,28px)}
.topnav a{font-size:19px;padding:15px 28px}
.theme-btn{font-size:19px;padding:8px 24px 8px 9px;gap:10px}
.theme-btn i{width:30px;height:30px}
.burger{width:auto;height:auto;border-radius:99px;padding:19px 30px;gap:7px;
  background:linear-gradient(180deg,var(--acc3),var(--accent) 55%,var(--acc2));box-shadow:0 1px 0 rgba(255,255,255,.5) inset,0 -3px 0 rgba(0,0,0,.18) inset,0 8px 14px -6px rgba(0,0,0,.5),0 2px 0 var(--acc4);transition:transform .15s,box-shadow .15s}
.burger:hover{background:linear-gradient(180deg,var(--acc3),var(--accent) 55%,var(--acc2));transform:translateY(2px);box-shadow:0 1px 0 rgba(255,255,255,.5) inset,0 -2px 0 rgba(0,0,0,.18) inset,0 4px 8px -6px rgba(0,0,0,.5)}
.burger i{width:28px;height:3px;border-radius:2px}
@media (max-width:900px){.burger{width:auto;height:auto;padding:17px 24px}.brand{padding:13px 22px}.theme-btn{font-size:17px}}
@media (max-width:520px){.hd{gap:8px}.brand{padding:11px 15px;font-size:17px}.theme-btn{font-size:0;gap:0;padding:6px}.theme-btn i{width:28px;height:28px}.burger{padding:15px 17px}.burger i{width:24px}}

.rb{margin:8px calc(50% - 50vw) clamp(16px,2vw,28px)}
.rib{height:clamp(380px,34vw,500px)}
.rib .c{width:clamp(220px,19vw,300px);padding:18px}
.rib .c span{font-size:clamp(17px,1.5vw,22px)}
@media (max-width:700px){.rib{height:420px}.rib .c{width:64vw}}

/* Home: header buttons float over the hero photo; ribbon sits right below it */
body:has(.hero) .site-header{position:absolute;left:0;right:0;top:0;background:transparent}
body:has(.hero) main.wrap{padding-top:0}
body:has(.hero) .hero{margin-top:14px}
.rb{margin:clamp(16px,2vw,28px) calc(50% - 50vw) 0}

/* Ribbon cards show the post's cover photo behind the title */
.rib .c{overflow:hidden}
.rib .c img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:0}
.rib .c::after{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(0deg,rgba(8,30,36,.92) 0%,rgba(8,30,36,.55) 45%,rgba(8,30,36,0) 75%)}
.rib .c b,.rib .c div{position:relative;z-index:2}

/* Larger body text sitewide */
body{font-size:clamp(20px,1.6vw,23px);font-weight:400}
.nav-card p,.grid-desc,.post-summary,.pub-list li,.post-body table,.mc p{font-size:clamp(18px,1.45vw,21px);opacity:.92}
.stat .l{font-size:clamp(18px,1.4vw,20px)}
.post-date,.story small,.rib .c small{font-size:16px;opacity:.85}
.rib .c b{font-size:15px}
.site-footer p{font-size:clamp(18px,1.4vw,21px)}
.site-footer p.ft-legal{font-size:16px;opacity:.8}
.btn,.ghost{font-size:18px}
.hero-txt p{font-weight:400}
.head p,.intro p,.box p{font-size:clamp(21px,1.7vw,25px);line-height:1.5}
.nav-card p,.mc p{font-size:clamp(18px,1.45vw,21px)}

/* Footer: name, Email and links use the same 3D pill buttons as the header */
.ft-brand,.site-footer ul a,.site-footer .ghost.light{display:inline-flex;align-items:center;border:0;border-radius:99px;color:#fff;white-space:nowrap;
  background:linear-gradient(180deg,var(--acc3),var(--accent) 55%,var(--acc2));box-shadow:0 1px 0 rgba(255,255,255,.5) inset,0 -3px 0 rgba(0,0,0,.18) inset,0 8px 14px -6px rgba(0,0,0,.5),0 2px 0 var(--acc4);transition:transform .15s,box-shadow .15s}
.ft-brand{padding:15px 30px;font:700 clamp(20px,2.3vw,28px)/1 system-ui;margin-bottom:22px}
.site-footer ul a,.site-footer .ghost.light{font:500 19px/1 system-ui;padding:15px 28px}
.site-footer ul a:hover,.site-footer .ghost.light:hover{transform:translateY(2px);color:#fff;background:linear-gradient(180deg,var(--acc3),var(--accent) 55%,var(--acc2));box-shadow:0 1px 0 rgba(255,255,255,.5) inset,0 -2px 0 rgba(0,0,0,.18) inset,0 4px 8px -6px rgba(0,0,0,.5)}
.site-footer ul{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:clamp(14px,1.8vw,28px);align-content:flex-start}
.site-footer ul li{margin:0}
.site-footer ul a,.site-footer .ghost.light{text-decoration:none}
.ft-social a,.ft-chat{width:54px;height:54px;border:0;color:#fff;background:linear-gradient(180deg,var(--acc3),var(--accent) 55%,var(--acc2));box-shadow:0 1px 0 rgba(255,255,255,.5) inset,0 -3px 0 rgba(0,0,0,.18) inset,0 8px 14px -6px rgba(0,0,0,.5),0 2px 0 var(--acc4)}
.ft-social a:hover,.ft-chat:hover{background:linear-gradient(180deg,var(--acc3),var(--accent) 55%,var(--acc2));color:#fff;transform:translateY(2px)}
.ft-actions{gap:clamp(14px,1.8vw,28px)}.ft-social{gap:clamp(14px,1.8vw,28px)}
@media (min-width:821px){.site-footer .ft-cols{grid-template-columns:1fr 1.3fr;grid-template-rows:auto auto 1fr;align-content:start;align-items:start;gap:clamp(14px,1.8vw,28px) clamp(24px,4vw,60px)}.ft-left{grid-row:1/4}}
.site-footer ul .ft-social a{padding:0;width:54px;height:54px;justify-content:center;font-size:0}
.site-footer ul .ft-social{display:block}
/* Footer logo water follows the colour scheme */
.ft-anim[data-t]{display:none}
html:not([data-theme]) .ft-anim[data-t="teal"],html[data-theme="coffee"] .ft-anim[data-t="coffee"],html[data-theme="camera"] .ft-anim[data-t="camera"],html[data-theme="cabin"] .ft-anim[data-t="cabin"]{display:block}

/* Every outlined button becomes the 3D pill; menu button only where the top links are hidden */
.ghost{display:inline-flex;align-items:center;gap:8px;border:0;border-radius:99px;color:#fff;font:500 19px/1 system-ui;padding:15px 28px;white-space:nowrap;
  background:linear-gradient(180deg,var(--acc3),var(--accent) 55%,var(--acc2));box-shadow:0 1px 0 rgba(255,255,255,.5) inset,0 -3px 0 rgba(0,0,0,.18) inset,0 8px 14px -6px rgba(0,0,0,.5),0 2px 0 var(--acc4);transition:transform .15s,box-shadow .15s}
.ghost:hover{transform:translateY(2px);color:#fff;background:linear-gradient(180deg,var(--acc3),var(--accent) 55%,var(--acc2));box-shadow:0 1px 0 rgba(255,255,255,.5) inset,0 -2px 0 rgba(0,0,0,.18) inset,0 4px 8px -6px rgba(0,0,0,.5)}
@media (min-width:901px){.burger{display:none}}
.site-footer .ft-bottom{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:20px 30px;margin-top:clamp(40px,6vw,80px)}
.site-footer .ft-bottom p.ft-legal{margin:0;text-align:left}
.ft-icons{display:flex;flex-wrap:wrap;align-items:center;gap:clamp(14px,1.8vw,24px)}
.ft-icons a:not(.ghost){display:inline-flex;align-items:center;justify-content:center;width:54px;height:54px;border-radius:50%;border:0;color:#fff;
  background:linear-gradient(180deg,var(--acc3),var(--accent) 55%,var(--acc2));box-shadow:0 1px 0 rgba(255,255,255,.5) inset,0 -3px 0 rgba(0,0,0,.18) inset,0 8px 14px -6px rgba(0,0,0,.5),0 2px 0 var(--acc4);transition:transform .15s}
.ft-icons a:not(.ghost):hover{transform:translateY(2px)}
.ft-icons svg{width:22px;height:22px}

.rb{position:relative}
.rb-arrow{position:absolute;top:50%;margin-top:-30px;z-index:6;width:60px;height:60px;border:0;border-radius:50%;cursor:pointer;color:#fff;display:flex;align-items:center;justify-content:center;
  background:linear-gradient(180deg,var(--acc3),var(--accent) 55%,var(--acc2));box-shadow:0 1px 0 rgba(255,255,255,.5) inset,0 -3px 0 rgba(0,0,0,.18) inset,0 8px 14px -6px rgba(0,0,0,.6),0 2px 0 var(--acc4);transition:transform .15s}
.rb-arrow:hover{transform:scale(1.08)}.rb-arrow:active{transform:translateY(2px)}
.rb-arrow svg{width:28px;height:28px}
.rb-arrow.prev{left:clamp(12px,2vw,32px)}.rb-arrow.next{right:clamp(12px,2vw,32px)}
/* Graphical abstracts ribbon: each card is a miniature of the opened paper page (cover strip, title, date, text, button) */
.rb-ga .c{justify-content:flex-start;gap:10px;background:var(--bg);color:var(--fg);padding:clamp(12px,1.2vw,18px)}
.rb-ga .c::after{display:none}
.rb-ga .c img{position:static;width:100%;height:auto;aspect-ratio:3/1;object-fit:contain;background:#fff;border-radius:10px;padding:3px;flex:none}
.rb-ga .c span{margin:4px 0 0;font:700 clamp(17px,1.5vw,23px)/1.12 var(--head);display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.rb-ga .c small{font:12px system-ui;opacity:.75}
.rb-ga .c p{margin:0;font:13px/1.45 system-ui;text-align:justify;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.rb-ga .c i{font:500 12px/1 system-ui;white-space:nowrap;font-style:normal;align-self:flex-start;margin-top:auto;padding:9px 16px;border-radius:99px;color:#fff;display:inline-flex;gap:6px;align-items:center;
  background:linear-gradient(180deg,var(--acc3),var(--accent) 55%,var(--acc2));box-shadow:0 2px 0 var(--acc4)}
.rb-ga .c i svg{width:12px;height:12px}
/* Both card bands only as wide as the photo above them */
.rb{margin-left:0;margin-right:0;width:auto}
/* No big empty strip between the papers band and the next section */
.box:has(.rb-ga){padding-bottom:clamp(16px,2vw,28px)}.box .rb-ga{margin-bottom:0}
/* Opened paper page: as wide as the site, with larger text */
article.ga{max-width:1400px}
.ga .page-heading{font-size:clamp(30px,4.2vw,64px)}
.ga .post-date{font-size:clamp(15px,1.2vw,18px)}
.ga .post-body{font-size:clamp(18px,1.55vw,24px);line-height:1.7}
.ga-hint{font-size:clamp(14px,1.1vw,17px)}
.ga .btn{font-size:clamp(16px,1.3vw,20px);text-decoration:none}
@media (max-width:700px){.rb.rb-ga .c{gap:3px;padding:5px}.rb.rb-ga .c img{border-radius:4px;padding:1px}.rb.rb-ga .c span{font-size:7.5px;margin:0}.rb.rb-ga .c small,.rb.rb-ga .c p{display:none}.rb.rb-ga .c i{font-size:5.5px;line-height:1.15;white-space:normal;padding:3px 6px;gap:3px}.rb.rb-ga .c i svg{width:6px;height:6px}}
@media (max-width:700px){.rb-arrow{width:48px;height:48px;margin-top:-24px}.rb-arrow svg{width:22px;height:22px}}

/* Fieldwork photo slideshow: photos overlay each other and slide */
.big.has-slides img{opacity:0;transform:translateX(9%);transition:transform 1.1s cubic-bezier(.6,0,.2,1),opacity 1.1s}
.big.has-slides img.on{opacity:1;transform:none}
.big.has-slides img.off{opacity:0;transform:translateX(-9%)}
.strip-wrap{position:relative}

/* Numbers on a teal panel so the white figures are always visible */
.figs{margin:clamp(40px,5vw,70px) 0 0;padding:clamp(36px,5vw,70px) clamp(24px,4vw,60px);border-radius:24px;color:#fff;background:radial-gradient(900px 400px at 15% 0,var(--band2),var(--band) 70%);box-shadow:0 22px 40px -22px rgba(0,0,0,.45)}
.figs h2,.figs .stat .n,.figs .stat .l{color:#fff;background:none;-webkit-text-fill-color:#fff}
.figs .stat .n{font-weight:400}
.figs .stat .l{opacity:.9;font-size:clamp(17px,1.4vw,20px)}

/* Methods simulations fill the whole rectangular tile */
.mc .tile{overflow:hidden;padding:0}
.mc .tile img{width:auto;height:94%;aspect-ratio:1;border-radius:50%;object-fit:cover;box-shadow:0 10px 26px rgba(0,0,0,.18)}

/* ---- Phone layout: smaller type, buttons, figures and spacing ---- */
@media (max-width:700px){
body{font-size:17px}
.hero{height:clamp(440px,118vw,560px)}
.hero::after{background:linear-gradient(0deg,rgba(24,32,50,.82),rgba(24,32,50,0) 72%)}
.hero h1{font-size:34px;margin-bottom:12px}
.hero p,.hero-txt p{font-size:16px;line-height:1.45;margin:0 0 18px}
.btn,.ghost{font-size:13px;padding:8px 15px}
.brand{padding:7px 12px;font-size:13px}
.burger{padding:9px 11px}
.burger span{width:16px}
.theme-btn{transform:scale(.8);transform-origin:center}
.rb{border-radius:22px}
.rib{height:150px}
.rib .c{width:18.5vw;padding:6px;border-radius:9px}
.rib .c span{font-size:7.5px;line-height:1.15;margin-top:2px;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.rib .c small{display:none}
.rib .c b{font-size:7px;padding:3px 5px}
.rb-arrow{width:26px;height:26px;margin-top:-13px}
.rb-arrow svg{width:12px;height:12px}
.intro{padding:28px 4px 24px}
.intro h2{font-size:32px}
.intro p,.head p,.box p{font-size:17px;line-height:1.5}
.box{padding:30px 16px}
.head h2,.box h2{font-size:28px}
.big{margin-bottom:0}
.big .cap{font-size:20px;left:18px;right:18px;bottom:16px}
.figs{padding:26px 18px;border-radius:20px}
.stats{grid-template-columns:repeat(4,1fr)!important;gap:8px}
.stat{border-left-width:5px;padding-left:12px}
.stat .n,.figs .stat .n{font-size:21px;line-height:1.1}
.stat .l,.figs .stat .l{font-size:10px;line-height:1.25}
.stat{padding-left:6px;border-left-width:3px}
.figs{padding:20px 12px}
.mcards{grid-template-columns:repeat(4,1fr);gap:8px}
.mc .tile{border-radius:8px}
.mc h3{font-size:10.5px;line-height:1.2;margin:8px 0 0;text-align:center;justify-content:center}
.mc h3 svg,.mc h3 .arr{display:none}
.mc p{display:none}
.mc h3{font-size:18px;margin:12px 0 6px;gap:5px}
.mc p{font-size:14px;line-height:1.4}
.mc .tile{border-radius:10px}
.site-footer{padding:26px 18px 22px}
.ft-cols{gap:18px}
.ft-left p,.site-footer p{font-size:15px;margin:0 0 14px}
.ft-brand,.site-footer ul a,.site-footer .ghost.light{font-size:13px;padding:8px 15px}
.site-footer ul{gap:8px}
.site-footer .ft-bottom{margin-top:22px;gap:14px;flex-direction:column-reverse;align-items:flex-start}
.site-footer .ft-anim{width:100%!important;margin-top:16px}
.site-footer p.ft-legal{font-size:13px}
.ft-icons{gap:8px}
.ft-icons a:not(.ghost),.ft-icons .ft-chat,.site-footer ul .ft-social a{width:34px;height:34px}
.ft-icons svg{width:16px;height:16px}
.figs{margin-top:8px}.head{gap:8px;margin-bottom:18px}.intro p{margin:0}.box>.big{margin-top:6px}
main.wrap > h3.page-heading,.page-heading{font-size:32px;margin:18px 4px 16px}
article .page-heading{font-size:26px}
.grid2{gap:12px}
.grid-card{padding:18px 16px}
.grid-card p,.grid-desc{font-size:15px;line-height:1.45}
.grid-card h3{font-size:19px}
.post-card-cover{height:150px}
.post-card-body{padding:16px}
.post-title{font-size:20px}
.post-summary{font-size:15px}
.post-body{font-size:16.5px;line-height:1.65}
.post-cover{max-height:220px;margin-bottom:18px}
.pub-list li{font-size:15px}
.contact-grid p{font-size:16px}
.contact-grid h2{font-size:26px}
#chat-panel{inset:0;right:0;bottom:0;width:100vw;max-width:none;height:100vh;height:100dvh;max-height:none;border-radius:0;border:0;z-index:60}
body:has(#chat-panel.open) #chat-fab{display:none}
.chat-head{padding:14px 16px}
.chat-close{font-size:30px;padding:4px 12px}
}
'''

JS = '''
document.addEventListener('DOMContentLoaded', function(){
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function(s, r){ return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* scroll progress bar + header shadow (plain JS, always on) */
  var bar = document.createElement('div'); bar.id = 'progress'; bar.setAttribute('aria-hidden', 'true'); document.body.appendChild(bar);
  var header = document.querySelector('.site-header');
  function onScroll(){
    var h = document.documentElement, max = h.scrollHeight - h.clientHeight;
    bar.style.transform = 'scaleX(' + (max > 0 ? Math.min(1, window.scrollY / max) : 0) + ')';
    if (header) header.classList.toggle('scrolled', window.scrollY > 8);
  }
  window.addEventListener('scroll', onScroll, {passive: true}); onScroll();

  /* spotlight that follows the cursor on cards */
  $('.nav-card,.story,.post-card').forEach(function(el){
    el.addEventListener('pointermove', function(e){
      var r = el.getBoundingClientRect();
      el.style.setProperty('--mx', (e.clientX - r.left) + 'px'); el.style.setProperty('--my', (e.clientY - r.top) + 'px');
    });
  });

  if (reduce) return;

  /* AOS: reveal on scroll (attributes are added here, so nothing is hidden if AOS fails to load) */
  if (window.AOS) {
    [['.box .head', 'fade-up'], ['.nav-card', 'fade-up'], ['.stat', 'fade-up'], ['.pair > *', 'fade-up'], ['.mc', 'zoom-in-up'],
     ['.post-card', 'fade-up'], ['.contact-grid > *', 'fade-up'], ['.intro p', 'fade-up'], ['.big', 'fade-up']].forEach(function(p){
      $(p[0]).forEach(function(el, i){ el.setAttribute('data-aos', p[1]); el.setAttribute('data-aos-delay', String((i % 4) * 90)); });
    });
    AOS.init({duration: 800, easing: 'ease-out-cubic', once: true, offset: 70});
  }

  if (!window.gsap) return;
  var hasST = !!window.ScrollTrigger; if (hasST) gsap.registerPlugin(ScrollTrigger);

  /* Lenis smooth scrolling, driven by the GSAP ticker */
  if (window.Lenis) {
    var lenis = new Lenis({lerp: 0.1, smoothWheel: true});
    if (hasST) lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add(function(t){ lenis.raf(t * 1000); }); gsap.ticker.lagSmoothing(0);
    var ov = document.getElementById('overlay');
    if (ov) new MutationObserver(function(){ ov.hidden ? lenis.start() : lenis.stop(); }).observe(ov, {attributes: true, attributeFilter: ['hidden']});
    $('.chat-log,#chat-panel').forEach(function(el){ el.setAttribute('data-lenis-prevent', ''); });
    document.addEventListener('click', function(e){
      var a = e.target.closest('a[href^="#"]'); if (!a || a.getAttribute('href').length < 2) return;
      var t = document.querySelector(a.getAttribute('href')); if (t) { e.preventDefault(); lenis.scrollTo(t, {offset: -90}); }
    });
  }

  /* hero: staggered entrance + slow parallax */
  var tl = gsap.timeline({defaults: {ease: 'power3.out'}});
  tl.from('.hero img', {scale: 1.12, duration: 2.2, ease: 'power2.out'}, 0)
    .from('.hero-txt p', {y: 36, opacity: 0, duration: 1}, 0.25)
    .from('.hero-txt .btn', {y: 24, opacity: 0, duration: 0.8}, 0.5);
  if (hasST && document.querySelector('.hero')) {
    gsap.fromTo('.hero img', {yPercent: -4}, {yPercent: 4, ease: 'none',
      scrollTrigger: {trigger: '.hero', start: 'top top', end: 'bottom top', scrub: true}});
  }
  if (!hasST) return;

  /* headings: words rise out of a mask */
  $('.intro h2,.head h2,.page-heading').forEach(function(h){
    if (h.children.length || !h.textContent.trim()) return;
    h.innerHTML = h.textContent.trim().split(/\\s+/).map(function(w){ return '<span class="w"><span>' + w + '</span></span>'; }).join(' ');
    gsap.from(h.querySelectorAll('.w > span'), {yPercent: 110, duration: 0.9, ease: 'power3.out', stagger: 0.06,
      scrollTrigger: {trigger: h, start: 'top 88%', once: true}});
  });

  /* numbers count up */
  $('.stat .n').forEach(function(el){
    var m = el.textContent.trim().match(/^(\\d+)(\\D*)$/); if (!m) return;
    var end = +m[1], suffix = m[2], o = {v: 0};
    ScrollTrigger.create({trigger: el, start: 'top 90%', once: true, onEnter: function(){
      gsap.to(o, {v: end, duration: 1.8, ease: 'power2.out', onUpdate: function(){ el.textContent = Math.round(o.v) + suffix; }});
    }});
  });

  /* magnetic buttons */
  if (window.matchMedia('(hover:hover)').matches) $('.btn,.ghost').forEach(function(b){
    b.addEventListener('pointermove', function(e){
      var r = b.getBoundingClientRect();
      gsap.to(b, {x: (e.clientX - r.left - r.width / 2) * 0.18, y: (e.clientY - r.top - r.height / 2) * 0.3, duration: 0.3});
    });
    b.addEventListener('pointerleave', function(){ gsap.to(b, {x: 0, y: 0, duration: 0.6, ease: 'elastic.out(1,.5)'}); });
  });
});

/* Curved ribbon of blog/news cards */
[].forEach.call(document.querySelectorAll('.rib'),function(rib){if(!rib.children.length)return;var cards=[].slice.call(rib.children),t=0,push=0,paused=false,
reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches;
cards.forEach(function(c){c.addEventListener('mouseenter',function(){c._h=1});c.addEventListener('mouseleave',function(){c._h=0})});
rib.addEventListener('mouseenter',function(){paused=true});rib.addEventListener('mouseleave',function(){paused=false});

 var rb=rib.parentNode;[['prev','Previous','M15 5l-7 7 7 7',1],['next','Next','M9 5l7 7-7 7',-1]].forEach(function(a){var b=document.createElement('button');b.type='button';b.className='rb-arrow '+a[0];b.setAttribute('aria-label',a[1]+' card');
  b.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="'+a[2]+'"/></svg>';
  b.addEventListener('click',function(){push+=a[3]*cards[0].offsetWidth*1.06});rb.appendChild(b)});
function frame(){var W=rib.clientWidth,H=rib.clientHeight,cw=cards[0].offsetWidth,gap=cw*1.06,span=gap*cards.length;
 cards.forEach(function(c,i){var x=((i*gap+t)%span+span)%span-gap,u=(x+cw/2-W/2)/(W/2);
  c._s=(c._s||1)+((c._h?1.14:1)-(c._s||1))*0.15;var r=c._h?u*12*(1-c._s+1.14-1>0?0.4:1):u*12;
  c.style.zIndex=c._h?5:'';c.style.transform='translate('+x+'px,'+(H*0.08+u*u*H*0.34-(c._s-1)*60)+'px) rotate('+r+'deg) scale('+c._s+')'});
 if(!paused&&!reduce)t-=0.8;var st=push*0.12;t+=st;push-=st;requestAnimationFrame(frame)}
frame()});

/* Theme switcher: cycles four colour schemes, remembered per browser */
(function(){var T=[['teal','Teal','#0e3a43','#f3ede2','#ff6a1f'],['coffee','Coffee','#432c23','#f2f0ec','#2f9bff'],['camera','Camera','#262a33','#c6c8d0','#ff5330'],['cabin','Cabin','#1f3a34','#f3f4f3','#c93a5e']],
 root=document.documentElement,cur=Math.max(0,T.map(function(x){return x[0]}).indexOf(root.dataset.theme||'teal')),b=document.createElement('button');
 b.type='button';b.className='theme-btn';
 function paint(){var t=T[cur];b.setAttribute('aria-label','Change colour scheme (now '+t[1]+')');
  b.innerHTML='<i>'+t.slice(2).map(function(c){return '<s style="background:'+c+'"></s>'}).join('')+'</i>'+t[1]}
 b.addEventListener('click',function(){cur=(cur+1)%T.length;if(T[cur][0]==='teal')root.removeAttribute('data-theme');else root.dataset.theme=T[cur][0];
  try{localStorage.setItem('theme',T[cur][0]==='teal'?'':T[cur][0])}catch(e){}paint()});
 function place(){var n=document.querySelector('.topnav'),h=document.querySelector('.hd');
  if(n&&n.offsetParent!==null){if(b.parentNode!==n)n.appendChild(b)}else if(h){var bg=h.querySelector('.burger');if(b.parentNode!==h)h.insertBefore(b,bg)}else document.body.appendChild(b)}
 paint();place();addEventListener('resize',place)})();

(function(){var big=document.querySelector('.big');if(!big)return;var im=[].slice.call(big.querySelectorAll('img'));if(im.length<2)return;
 big.classList.add('has-slides');var n=0;im[0].classList.add('on');
 if(window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches)return;
 setInterval(function(){var o=im[n];n=(n+1)%im.length;o.classList.remove('on');o.classList.add('off');
  im[n].classList.remove('off');im[n].style.transition='none';im[n].style.transform='translateX(9%)';void im[n].offsetWidth;im[n].style.transition='';im[n].style.transform='';im[n].classList.add('on');
  setTimeout(function(){o.classList.remove('off')},1200)},4500)})();

/* Arrow buttons for the Blog & news strip */
(function(){var s=document.querySelector('.strip');if(!s)return;var w=document.createElement('div');w.className='strip-wrap';s.parentNode.insertBefore(w,s);w.appendChild(s);
 [['prev','Previous','M15 5l-7 7 7 7',-1],['next','Next','M9 5l7 7-7 7',1]].forEach(function(a){var b=document.createElement('button');b.type='button';b.className='rb-arrow '+a[0];b.setAttribute('aria-label',a[1]+' posts');
  b.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="'+a[2]+'"/></svg>';
  b.addEventListener('click',function(){var c=s.firstElementChild;s.scrollBy({left:a[3]*(c?c.offsetWidth+16:360),behavior:'smooth'})});w.appendChild(b)});
 function upd(){var p=w.querySelector('.prev'),n=w.querySelector('.next');p.style.display=s.scrollLeft<4?'none':'';n.style.display=s.scrollLeft+s.clientWidth>=s.scrollWidth-4?'none':''}
 s.addEventListener('scroll',upd,{passive:true});addEventListener('resize',upd);upd()})();
'''
