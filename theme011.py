"""Look & feel: icons, CSS, the page shell (nav + footer), and small render
helpers shared by every page. Content lives in data.py and content/posts/ —
you shouldn't need to touch this file to update the site."""
import html as _html


def esc(s):
    return _html.escape(str(s), quote=False)


# ---------------------------------------------------------------- icons ----
ICON_DROP = '<svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor" class="footprint"><path d="M12 2.2c-.3.4-6.6 8.06-6.6 12.4a6.6 6.6 0 0 0 13.2 0c0-4.34-6.3-12-6.6-12.4Zm3.55 13.5a4.6 4.6 0 0 1-3.8 2.28.85.85 0 0 1 0-1.7 2.9 2.9 0 0 0 2.42-1.46.85.85 0 0 1 1.38.88Z"/></svg>'
ICON_MOON = '<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M21 12.79A9 9 0 1 1 11.21 3a7 7 0 0 0 9.79 9.79Z"/></svg>'
ICON_SUN = '<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><circle cx="12" cy="12" r="4.2"/><g stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M12 2v2.2M12 19.8V22M4.2 4.2l1.55 1.55M18.25 18.25l1.55 1.55M2 12h2.2M19.8 12H22M4.2 19.8l1.55-1.55M18.25 5.75l1.55-1.55"/></g></svg>'
ICON_MENU = '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><path d="M3 6h18v2H3V6Zm0 5h18v2H3v-2Zm0 5h18v2H3v-2Z"/></svg>'
ICON_MAIL = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6 8.5 7 8.5-7"/></svg>'
ICON_CHEVRON = '<svg viewBox="0 0 24 24" width="14" height="14" fill="currentColor"><path d="M9 6l6 6-6 6"/></svg>'
ICON_DOC = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5"/></svg>'
ICON_PEN = '<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M3 17.25V21h3.75L17.81 9.94l-3.75-3.75L3 17.25ZM20.71 7.04a1 1 0 0 0 0-1.41l-2.34-2.34a1 1 0 0 0-1.41 0l-1.83 1.83 3.75 3.75 1.83-1.83Z"/></svg>'
TILE_ICONS = {
    "flask": '<svg viewBox="0 0 24 24" width="26" height="26" fill="currentColor"><path d="M9 2v2h1v5.2L4.7 18a2 2 0 0 0 1.7 3h11.2a2 2 0 0 0 1.7-3L14 9.2V4h1V2H9Zm3 7.6 2 3.4H10l2-3.4ZM8.1 17l1.2-2h5.4l1.2 2H8.1Z"/></svg>',
    "trophy": '<svg viewBox="0 0 24 24" width="26" height="26" fill="currentColor"><path d="M6 3h12v2h3v3a4 4 0 0 1-4 4h-.35A6 6 0 0 1 13 15.9V18h3v2H8v-2h3v-2.1A6 6 0 0 1 7.35 12H7a4 4 0 0 1-4-4V5h3V3Zm0 4H5v1a2 2 0 0 0 2 2V7Zm12 0v3a2 2 0 0 0 2-2V7h-2Z"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" width="26" height="26" fill="currentColor"><path d="M12 2a7 7 0 0 0-7 7c0 5.25 7 13 7 13s7-7.75 7-13a7 7 0 0 0-7-7Zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5Z"/></svg>',
    "briefcase": '<svg viewBox="0 0 24 24" width="26" height="26" fill="currentColor"><path d="M9 3h6a1 1 0 0 1 1 1v2h4a2 2 0 0 1 2 2v3H2V8a2 2 0 0 1 2-2h4V4a1 1 0 0 1 1-1Zm1 3h4V5h-4v1ZM2 12h20v6a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2v-6Z"/></svg>',
}

NAV_LINKS = [("", "About"), ("news/", "News"), ("works/", "Works"), ("fieldwork/", "Fieldwork"),
             ("blog/", "Blog"), ("publications/", "Publications")]

NAV_ICONS = {
    "": '<svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor"><path d="M12 12a5 5 0 1 0 0-10 5 5 0 0 0 0 10Zm0 2c-4.4 0-8 2.2-8 5v2h16v-2c0-2.8-3.6-5-8-5Z"/></svg>',
    "news/": '<svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor"><path d="M20 2H4a2 2 0 0 0-2 2v18l4-4h14a2 2 0 0 0 2-2V4a2 2 0 0 0-2-2ZM7 9h10v2H7V9Zm0 4h6v2H7v-2Z"/></svg>',
    "works/": TILE_ICONS["briefcase"],
    "fieldwork/": TILE_ICONS["pin"],
    "blog/": ICON_PEN,
    "publications/": ICON_DOC,
}


# ------------------------------------------------------------------ nav ----
def nav_html(active, base):
    def link(href, label):
        cls = "nav-link active" if href == active else "nav-link"
        target = href + "index.html"  # href="" -> "index.html", "works/" -> "works/index.html"
        return f'<a class="{cls}" href="{base}{target}">{label}</a>'
    mobile = "\n".join(link(h, t) for h, t in NAV_LINKS)

    def circle(href, label):
        cls = "navbar-step active" if href == active else "navbar-step"
        target = href + "index.html"
        icon = NAV_ICONS.get(href, "")
        return f'<a class="{cls}" href="{base}{target}" title="{label}" aria-label="{label}"><span class="navbar-step-circle">{icon}</span></a>'
    circles = "\n".join(circle(h, t) for h, t in NAV_LINKS)

    return f'''
<nav id="navbar">
  <div class="nav-inner">
    <a class="logo" href="{base}index.html">{ICON_DROP}<span>Yawar Hussain</span></a>
    <div class="navbar-steps">{circles}</div>
    <div class="nav-right">
      <a class="icon-btn" href="mailto:yawar.pgn@gmail.com" aria-label="Contact">{ICON_MAIL}</a>
      <button id="theme-btn" class="icon-btn" aria-label="Toggle theme"></button>
      <button id="menu-btn" class="icon-btn menu-only" aria-label="Menu">{ICON_MENU}</button>
    </div>
  </div>
  <div id="mobile-menu" hidden>
    {mobile}
    <a class="menu-item" href="mailto:yawar.pgn@gmail.com">Contact</a>
  </div>
</nav>
'''


def layout(title, active, body, base="", description=None):
    """Wrap `body` HTML in the full page shell. `active` is the NAV_LINKS href
    of the current page (e.g. '' for home, 'works/' for Works). `base` is the
    RELATIVE path back to the site root — "" at the root, "../" one level
    down (works/, fieldwork/, publications/, blog/), "../../" two levels down
    (blog/<slug>/) — so the whole site opens by double-clicking index.html,
    no server required, and it hosts correctly at any GitHub Pages path."""
    description = description or "Yawar Hussain — geophysicist working on fibre-optic sensing and geohazard monitoring"
    page_title = "Yawar Hussain" if title == "Yawar Hussain" else f"{title} — Yawar Hussain"
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<title>{esc(page_title)}</title>
<meta name="viewport" content="width=device-width, initial-scale=1" />
<meta name="description" content="{esc(description)}" />
<link rel="stylesheet" href="{base}assets/css/main.css?v={ASSET_VERSION}" />
</head>
<body>
{nav_html(active, base)}
<main class="container">
{body}
</main>
<footer>
  &copy; 2026 Yawar Hussain. All Rights Reserved.
</footer>
<script src="{base}assets/js/main.js?v={ASSET_VERSION}"></script>
</body>
</html>
'''


# --------------------------------------------------------- render helpers --
def role_title(bold_part):
    return bold_part.rstrip(":,").strip()


def grid(cards_html):
    return f'<div class="grid2">\n{cards_html}\n</div>'


def static_card(icon, title, desc):
    title_html = f'<div class="grid-title">{esc(title)}</div>' if title else ""
    return f'''<div class="grid-card static">
  <div class="grid-thumb">{TILE_ICONS[icon]}</div>
  {title_html}
  <div class="grid-desc">{esc(desc)}</div>
</div>'''


def link_card(href, icon_svg, title, desc):
    return f'''<a class="grid-card" href="{href}">
  <div class="grid-thumb">{icon_svg}</div>
  <div class="grid-title">{esc(title)}</div>
  <div class="grid-desc">{esc(desc)}</div>
</a>'''


def plain_list(items):
    return f'<ul class="plain-list">{"".join(items)}</ul>'


def pubs_accordion(pubs):
    blocks = []
    for cat, items in pubs.items():
        lis = []
        for text, url in items:
            if url:
                lis.append(f'<li>{esc(text)} <a href="{esc(url)}" target="_blank" rel="noopener">↗</a></li>')
            else:
                lis.append(f'<li>{esc(text)}</li>')
        blocks.append(f'''<details class="pub-cat">
  <summary>{esc(cat)} <span class="count">{len(items)}</span></summary>
  <ul class="pub-list">{"".join(lis)}</ul>
</details>''')
    return "\n".join(blocks)


CSS = '''
@import url('https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@300;400;700&display=swap');

:root{
  --bg:#f0e7db; --fg:#1a202c; --fg-soft:#4a5568; --link:#3d7aed; --accent:#88ccca;
  --underline:#525252; --navbg:rgba(255,255,255,0.55); --card-bg:rgba(255,255,255,0.6);
  --card-border:rgba(0,0,0,0.08); --btn-fg:#1f7a72; --btn-bg:rgba(56,178,172,0.12); --btn-bg-hover:rgba(56,178,172,0.22);
}
@media (prefers-color-scheme: dark){
  :root:not([data-theme="light"]){
    --bg:#202023; --fg:#f7fafc; --fg-soft:#cbd5e0; --link:#ff63c3; --accent:#88ccca;
    --navbg:rgba(32,32,35,0.55); --card-bg:rgba(255,255,255,0.06); --card-border:rgba(255,255,255,0.12);
    --btn-fg:#7fe0d8; --btn-bg:rgba(127,224,216,0.12); --btn-bg-hover:rgba(127,224,216,0.22);
  }
}
:root[data-theme="dark"]{
  --bg:#202023; --fg:#f7fafc; --fg-soft:#cbd5e0; --link:#ff63c3; --accent:#88ccca;
  --navbg:rgba(32,32,35,0.55); --card-bg:rgba(255,255,255,0.06); --card-border:rgba(255,255,255,0.12);
  --btn-fg:#7fe0d8; --btn-bg:rgba(127,224,216,0.12); --btn-bg-hover:rgba(127,224,216,0.22);
}

*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif;transition:background .25s ease,color .25s ease}
h1,h2,h3,h4{font-family:'M PLUS Rounded 1c',sans-serif;font-weight:700;margin:0}
a{color:var(--link);text-decoration:none;text-underline-offset:3px}
a:hover{text-decoration:underline}
.container{max-width:768px;margin:0 auto;padding:0 16px}

#navbar{position:fixed;top:0;left:0;right:0;z-index:20;background:var(--navbg);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px)}
.nav-inner{max-width:768px;margin:0 auto;display:flex;align-items:center;justify-content:space-between;gap:8px;padding:8px 16px;flex-wrap:nowrap}
.logo{display:inline-flex;align-items:center;gap:8px;font-family:'M PLUS Rounded 1c',sans-serif;font-weight:700;font-size:20px;color:var(--fg);padding:6px 4px}
.logo:hover{text-decoration:none}
.logo .footprint{transition:transform .2s ease}
.logo:hover .footprint{transform:rotate(20deg)}
.nav-right{display:flex;align-items:center;gap:6px}
.icon-btn{border:none;background:var(--card-bg);color:var(--fg);width:54px;height:54px;border-radius:14px;display:inline-flex;align-items:center;justify-content:center;cursor:pointer}
.icon-btn:hover{background:var(--btn-bg-hover)}
a.icon-btn:hover{text-decoration:none}
.menu-only{display:none}
#mobile-menu{display:none;flex-direction:column;padding:8px 16px 14px;gap:2px}
#mobile-menu a{padding:10px 8px;border-radius:6px;color:var(--fg)}
#mobile-menu a:hover{background:var(--card-bg);text-decoration:none}
#mobile-menu a.nav-link.active{background:var(--accent);color:#20202b}

.navbar-steps{display:flex;align-items:center;flex:1;min-width:0;padding:0 8px}
.navbar-step{display:flex;align-items:center;justify-content:center;flex:1;text-decoration:none;color:var(--fg);position:relative;padding:2px}
.navbar-step:not(:last-child)::after{content:'';position:absolute;top:50%;left:calc(50% + 16px);width:calc(100% - 32px);height:1px;background:var(--card-border);transform:translateY(-50%)}
.navbar-step-circle{width:46px;height:46px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:var(--card-bg);border:1.5px solid var(--card-border);color:var(--btn-fg);transition:background .15s ease,border-color .15s ease;flex-shrink:0;position:relative;z-index:1}
.navbar-step-circle svg{width:22px;height:22px}
.navbar-step:hover .navbar-step-circle,.navbar-step.active .navbar-step-circle{background:var(--accent);border-color:var(--accent)}
.navbar-step.active .navbar-step-circle{color:#20202b}
.navbar-step:hover{text-decoration:none}

@media (max-width:680px){
  .navbar-steps{display:none}
  .menu-only{display:inline-flex}
  #mobile-menu:not([hidden]){display:flex}
}

main.container{padding-top:94px;padding-bottom:48px}

.intro-box{border-radius:12px;margin-bottom:24px;padding:12px;text-align:center;background:var(--card-bg);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border:1px solid var(--card-border)}
.hero-row{display:flex;align-items:center;gap:28px;margin-bottom:28px;flex-wrap:wrap}
.news-highlights{flex:1;min-width:240px;display:flex;flex-direction:column;gap:14px}
.news-highlights-rotator{position:relative;height:64px}
.news-slide{position:absolute;inset:0;display:flex;align-items:center;gap:12px;flex-wrap:nowrap;background:var(--btn-bg);border:1px solid var(--accent);border-radius:999px;padding:16px 26px;color:var(--fg);text-decoration:none;font-size:17px;opacity:0;transform:translateY(12px);transition:opacity .35s ease,transform .35s ease;pointer-events:none;overflow:hidden}
.news-slide.active{opacity:1;transform:translateY(0);pointer-events:auto}
.news-slide:hover{background:var(--btn-bg-hover);text-decoration:none}
.news-banner-tag{background:var(--accent);color:#20202b;font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.04em;padding:2px 9px;border-radius:999px;flex-shrink:0}
.news-banner-title{font-weight:600;overflow:hidden;white-space:nowrap;text-overflow:ellipsis;min-width:0;flex:1 1 auto}
.news-banner-date{color:var(--fg-soft);font-size:13px;margin-left:auto;flex-shrink:0}
.hero-photo{flex-shrink:0}
.hero-photo img{width:130px;height:130px;border-radius:999px;object-fit:cover;border:3px solid var(--card-border)}

/* Sequential fly-in used ONLY on the News list page — each article appears
   one after another as the page loads, from an alternating direction. */
.news-fly{opacity:0;animation:newsFlyIn .6s ease forwards;animation-delay:var(--d,0s)}
@keyframes newsFlyIn{from{opacity:0;transform:translate(var(--fx,0),var(--fy,0))}to{opacity:1;transform:translate(0,0)}}

.section-title{text-decoration:underline;font-size:20px;text-underline-offset:6px;text-decoration-color:var(--underline);text-decoration-thickness:4px;margin-top:12px;margin-bottom:16px}
.page-heading{font-size:22px;margin-bottom:16px}
.sub-heading{font-size:18px;margin:0 0 12px}
.para{text-align:justify;text-indent:1em;hyphens:auto;line-height:1.6}
.bio-row{padding-left:3.4em;text-indent:-3.4em;margin-bottom:6px}
.bio-year{font-weight:bold;margin-right:1em}

.center-cta{text-align:center;margin:16px 0}
.btn{display:inline-flex;align-items:center;gap:8px;padding:14px 32px;border-radius:10px;background:var(--btn-bg);color:var(--btn-fg);font-weight:600;font-size:17px}
.btn:hover{background:var(--btn-bg-hover);text-decoration:none}

.link-list{list-style:none;padding:0;margin:0 0 16px}
.link-list li{margin-bottom:6px}
.ghost-btn{display:inline-flex;align-items:center;gap:8px;padding:8px 12px;border-radius:8px;color:var(--btn-fg)}
.ghost-btn:hover{background:var(--btn-bg-hover);text-decoration:none}

.grid2{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin:8px 0 20px}
@media (max-width:560px){.grid2{grid-template-columns:1fr}}
.grid-auto{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:16px;margin:8px 0 20px}
.empty-state{text-align:center;padding:32px 20px;border:1px dashed var(--card-border);border-radius:12px;color:var(--fg-soft)}
.grid-card{display:block;background:var(--card-bg);border:1px solid var(--card-border);border-radius:12px;padding:16px;text-align:center;color:var(--fg)}
a.grid-card:hover{text-decoration:none;background:var(--btn-bg-hover)}
.grid-card.static{text-align:left}
.grid-thumb{width:44px;height:44px;border-radius:10px;display:flex;align-items:center;justify-content:center;background:var(--btn-bg);color:var(--btn-fg);margin:0 auto 10px}
.grid-card.static .grid-thumb{margin:0 0 10px}
.grid-title{font-weight:700;margin-bottom:4px}
.grid-desc{font-size:14px;color:var(--fg-soft)}

.divider{border:none;border-top:1px solid var(--card-border);margin:24px 0}

.plain-list{padding-left:1.2em;margin:0 0 8px;line-height:1.7}
.plain-list li{margin-bottom:4px}

.pub-cat{border:1px solid var(--card-border);border-radius:10px;padding:10px 14px;margin-bottom:10px;background:var(--card-bg)}
.pub-cat summary{cursor:pointer;font-weight:700;list-style:none}
.pub-cat summary::-webkit-details-marker{display:none}
.pub-cat summary:before{content:'▸';display:inline-block;margin-right:8px;transition:transform .15s ease}
.pub-cat[open] summary:before{transform:rotate(90deg)}
.count{font-weight:400;color:var(--fg-soft);font-size:13px}
.pub-list{padding-left:1.4em;margin:10px 0 2px;line-height:1.6}
.pub-list li{margin-bottom:8px;font-size:15px}

.post-list-item{padding:16px 0;border-top:1px solid var(--card-border)}
.post-list-item:first-child{border-top:0}
.post-date{color:var(--fg-soft);font-size:13px}
.post-title{font-size:19px;margin:2px 0 4px}
.post-summary{color:var(--fg-soft)}

.post-grid{grid-template-columns:repeat(auto-fit,minmax(240px,1fr));margin-bottom:0}
.blog-teaser-rotator{position:relative;height:280px;margin-bottom:24px}
.teaser-slide{position:absolute;inset:0;opacity:0;transform:translateY(12px);transition:opacity .5s ease,transform .5s ease;pointer-events:none}
.teaser-slide.active{opacity:1;transform:translateY(0);pointer-events:auto}
.post-card{display:flex;flex-direction:column;background:var(--card-bg);border:1px solid var(--card-border);border-radius:12px;overflow:hidden;color:var(--fg);text-align:left;transition:background .15s ease}
a.post-card:hover{text-decoration:none;background:var(--btn-bg-hover)}
.post-card-cover{height:140px;background-size:cover;background-position:center}
.post-card-cover-empty{display:flex;align-items:center;justify-content:center;color:var(--btn-fg);background:var(--btn-bg)}
.post-card-body{padding:14px 16px}
.post-card .post-title{font-size:17px;margin:4px 0 6px}
.post-cover{display:block;width:100%;max-height:320px;object-fit:cover;border-radius:12px;margin-bottom:16px}

.post-body{line-height:1.7}
.post-body h1,.post-body h2,.post-body h3{margin:1.4em 0 .5em}
.post-body p{margin:0 0 1em}
.post-body a{text-decoration:underline;text-decoration-color:var(--card-border);text-underline-offset:2px}
.post-body img{max-width:100%;border-radius:8px}
.post-body pre{background:var(--card-bg);border:1px solid var(--card-border);border-radius:8px;padding:12px;overflow-x:auto}
.post-body code{background:var(--card-bg);border-radius:4px;padding:.1em .35em;font-size:.9em}
.post-body pre code{background:none;padding:0}
.post-body blockquote{border-left:3px solid var(--accent);margin:0 0 1em;padding:.2em 1em;color:var(--fg-soft);font-style:italic}
.post-body ul,.post-body ol{padding-left:1.4em;margin:0 0 1em}
.post-body hr{border:none;border-top:1px solid var(--card-border);margin:2em 0}
.post-body table{border-collapse:collapse;width:100%;margin:0 0 1.4em;font-size:15px}
.post-body th,.post-body td{border:1px solid var(--card-border);padding:8px 10px;text-align:left}
.post-body th{background:var(--card-bg);font-weight:700}

footer{max-width:768px;margin:32px auto 0;padding:0 16px;text-align:center;opacity:.55;font-size:13px;line-height:1.6}

/* Liquid-glass navbar: stronger blur + saturation, glossy edge highlight */
#navbar{backdrop-filter:blur(18px) saturate(180%);-webkit-backdrop-filter:blur(18px) saturate(180%);
  border-bottom:1px solid rgba(255,255,255,0.35);
  box-shadow:0 8px 28px rgba(0,0,0,0.08),inset 0 1px 0 rgba(255,255,255,0.45)}
:root[data-theme="dark"] #navbar{border-bottom-color:rgba(255,255,255,0.12);box-shadow:0 8px 28px rgba(0,0,0,0.35),inset 0 1px 0 rgba(255,255,255,0.12)}

/* Seismic waves: canvas sits behind the hero row; cursor shakes the traces */
.hero-row{position:relative}
.hero-row>*{position:relative;z-index:1}
#ripple-canvas{position:absolute;left:-16px;top:-12px;pointer-events:none;z-index:0}

/* Pour scroll: the Work section fills like a glass as it scrolls into view */
.pour{position:relative;overflow:hidden;border-radius:16px;padding:20px 22px;border:1px solid var(--card-border)}
.pour::before{content:'';position:absolute;left:0;right:0;bottom:0;height:calc(var(--fill,0) * 100%);
  background:linear-gradient(to top,rgba(56,178,172,0.30),rgba(136,204,202,0.10));
  border-top:2px solid var(--accent);transition:height .12s linear}
.pour>*{position:relative}
'''

SCRIPT = '''
(function(){
  var root = document.documentElement;
  function setTheme(t){
    if (t) root.setAttribute('data-theme', t); else root.removeAttribute('data-theme');
    try { localStorage.setItem('theme', t || ''); } catch(e){}
    renderThemeBtn();
  }
  function currentIsDark(){
    var explicit = root.getAttribute('data-theme');
    if (explicit) return explicit === 'dark';
    return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
  }
  var ICON_MOON = '__ICON_MOON__';
  var ICON_SUN = '__ICON_SUN__';
  function renderThemeBtn(){
    var btn = document.getElementById('theme-btn');
    btn.innerHTML = currentIsDark() ? ICON_SUN : ICON_MOON;
  }
  try {
    var saved = localStorage.getItem('theme');
    if (saved) root.setAttribute('data-theme', saved);
  } catch(e){}
  renderThemeBtn();
  document.getElementById('theme-btn').addEventListener('click', function(){
    setTheme(currentIsDark() ? 'light' : 'dark');
  });

  var menuBtn = document.getElementById('menu-btn');
  var mobileMenu = document.getElementById('mobile-menu');
  menuBtn.addEventListener('click', function(){ mobileMenu.hidden = !mobileMenu.hidden; });

  // Auto-rotate superimposed highlight frames: one slide visible at a time
  // per frame, stacked in the same spot, cross-fading via CSS.
  function startRotator(containerSelector, slideSelector, holdMs){
    document.querySelectorAll(containerSelector).forEach(function(rotator){
      var slides = rotator.querySelectorAll(slideSelector);
      if (slides.length > 1) {
        var idx = 0;
        setInterval(function(){
          slides[idx].classList.remove('active');
          idx = (idx + 1) % slides.length;
          slides[idx].classList.add('active');
        }, holdMs);
      }
    });
  }
  startRotator('.news-highlights-rotator', '.news-slide', 4000);
  startRotator('.blog-teaser-rotator', '.teaser-slide', 4000);

  var calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Pour scroll: first section of the home page (Work) fills with water on scroll.
  var pour = document.querySelector('main > section');
  if (pour && document.querySelector('.hero-row')) {
    pour.classList.add('pour');
    var update = function(){
      var r = pour.getBoundingClientRect(), vh = window.innerHeight;
      var p = (vh * 0.9 - r.top) / (r.height + vh * 0.3);
      pour.style.setProperty('--fill', Math.max(0, Math.min(1, p)));
    };
    if (calm) { pour.style.setProperty('--fill', 1); }
    else { window.addEventListener('scroll', update, {passive:true}); window.addEventListener('resize', update); update(); }
  }

  // Seismic waves: a multi-channel seismogram behind the hero. Moving the cursor
  // "shakes the ground" there; the disturbance travels along the traces and decays.
  var hero = document.querySelector('.hero-row');
  if (hero && !calm && window.matchMedia('(pointer: fine)').matches) {
    var cv = document.createElement('canvas');
    cv.id = 'ripple-canvas';
    hero.insertBefore(cv, hero.firstChild);
    var ctx = cv.getContext('2d'), ROWS = 4, STEP = 3, running = false, last = null;
    var W = 0, H = 0, N = 0, u = [], v = [];
    var size = function(){
      var d = window.devicePixelRatio || 1;
      W = hero.offsetWidth + 32; H = hero.offsetHeight + 24; N = Math.floor(W / STEP) + 1;
      cv.width = W * d; cv.height = H * d; cv.style.width = W + 'px'; cv.style.height = H + 'px';
      ctx.setTransform(d, 0, 0, d, 0, 0);
      u = []; v = [];
      for (var r = 0; r < ROWS; r++) { u.push(new Float32Array(N)); v.push(new Float32Array(N)); }
      render();
    };
    var shake = function(e, amp){
      var b = cv.getBoundingClientRect(), c = Math.round((e.clientX - b.left) / STEP);
      var row = (e.clientY - b.top) / H * ROWS - 0.5, sign = Math.random() < 0.5 ? -1 : 1;
      for (var r = 0; r < ROWS; r++) {
        var w = Math.max(0.3, 1 - Math.abs(r - row) * 0.5);
        for (var k = -4; k <= 4; k++) {
          var i = c + k;
          if (i > 0 && i < N - 1) v[r][i] += sign * amp * w * Math.exp(-k * k / 6);
        }
      }
      if (!running) { running = true; requestAnimationFrame(tick); }
    };
    var render = function(){
      var color = getComputedStyle(document.documentElement).getPropertyValue('--accent').trim() || '#88ccca';
      ctx.clearRect(0, 0, W, H);
      ctx.strokeStyle = color; ctx.lineWidth = 1.4; ctx.globalAlpha = 0.6;
      for (var r = 0; r < ROWS; r++) {
        var y0 = H * (r + 1) / (ROWS + 1);
        ctx.beginPath();
        for (var i = 0; i < N; i++) { var y = y0 + u[r][i]; if (i) ctx.lineTo(i * STEP, y); else ctx.moveTo(0, y); }
        ctx.stroke();
      }
      ctx.globalAlpha = 1;
    };
    var tick = function(){
      var energy = 0;
      for (var r = 0; r < ROWS; r++) {
        var a = u[r], b = v[r];
        for (var i = 1; i < N - 1; i++) b[i] = (b[i] + 0.22 * (a[i - 1] + a[i + 1] - 2 * a[i])) * 0.992;
        for (var j = 1; j < N - 1; j++) { a[j] += b[j]; energy += Math.abs(a[j]) + Math.abs(b[j]); }
      }
      render();
      if (energy > 2) requestAnimationFrame(tick); else { running = false; }
    };
    size(); window.addEventListener('resize', size);
    hero.addEventListener('mousemove', function(e){
      if (last && Math.hypot(e.clientX - last.x, e.clientY - last.y) < 14) return;
      var speed = last ? Math.hypot(e.clientX - last.x, e.clientY - last.y) : 10;
      last = {x: e.clientX, y: e.clientY}; shake(e, Math.min(4, 1.2 + speed * 0.06));
    });
    hero.addEventListener('click', function(e){ shake(e, 9); });
  }
})();
'''
SCRIPT = SCRIPT.replace('__ICON_MOON__', ICON_MOON.replace("'", "\\'")).replace('__ICON_SUN__', ICON_SUN.replace("'", "\\'"))

# Cache-busting: changes automatically whenever CSS or JS content changes,
# so pushing a style/behaviour update can't leave a browser serving stale
# assets/css/main.css or assets/js/main.js against fresh HTML.
import hashlib
ASSET_VERSION = hashlib.sha256((CSS + SCRIPT).encode("utf-8")).hexdigest()[:10]
