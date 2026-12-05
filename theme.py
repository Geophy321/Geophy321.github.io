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


EMAIL = "yawar.pgn@gmail.com"
TOP_LINKS = [("works/", "Works"), ("fieldwork/", "Fieldwork"), ("publications/", "Publications"), ("blog/", "Blog")]
MENU_LINKS = [("", "Home"), ("news/", "News"), ("works/", "Works"), ("fieldwork/", "Fieldwork"),
              ("blog/", "Blog"), ("publications/", "Publications")]
ICON_ARROW = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>'


# ------------------------------------------------------------------ nav ----
def nav_html(active, base):
    top = "".join(
        f'<a class="{"on" if h == active else ""}" href="{base}{h}index.html">{t}</a>' for h, t in TOP_LINKS)
    menu = "".join(
        f'<a class="{"on" if h == active else ""}" href="{base}{h}index.html">{t}</a>' for h, t in MENU_LINKS)
    return f'''
<header class="site-header">
  <div class="hd">
    <a class="brand" href="{base}index.html">Yawar Hussain</a>
    <nav class="topnav" aria-label="Main menu">{top}</nav>
    <button id="menu-btn" class="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="overlay"><i></i><i></i></button>
  </div>
</header>
<div id="overlay" hidden role="dialog" aria-label="Menu">
  <div class="ov-in">
    <button id="ov-close" class="ov-close" type="button">Close &times;</button>
    <nav class="ov-nav">{menu}</nav>
    <p class="ov-mail"><a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </div>
</div>
'''


SOCIAL = {
    "scholar": "https://scholar.google.com/citations?user=VOkif1QAAAAJ&amp;hl=en",
    "linkedin": "https://www.linkedin.com/in/yawar-hussain-51a8ba43/",
    "x": "https://x.com/yawar126",
}


def footer_html(base):
    return f'''
<footer class="site-footer">
  <div class="ft-cols">
    <div class="ft-left">
      <div class="ft-brand">Yawar Hussain</div>
      <p>Specialist, Infrastructure Hazard Monitoring<br>HydroResearch, Stockholm, Sweden</p>
    </div>
    <ul>
      <li><a href="{base}works/index.html">Works</a></li>
      <li><a href="{base}fieldwork/index.html">Fieldwork</a></li>
      <li><a href="{base}blog/index.html">Blog</a></li>
      <li><a href="{base}publications/index.html">Publications</a></li>
    </ul>
    <ul>
      <li><a href="{base}news/index.html">News</a></li>
      <li><a href="{base}files/cv.pdf">CV</a></li>
    </ul>
  </div>
  <img class="ft-anim" data-t="teal" src="{base}images/hydroresearch-logo-animated-teal.svg" alt="HydroResearch" width="1055" height="450" loading="lazy" />
  <img class="ft-anim" data-t="coffee" src="{base}images/hydroresearch-logo-animated-coffee.svg" alt="HydroResearch" width="1055" height="450" loading="lazy" />
  <img class="ft-anim" data-t="camera" src="{base}images/hydroresearch-logo-animated-camera.svg" alt="HydroResearch" width="1055" height="450" loading="lazy" />
  <img class="ft-anim" data-t="cabin" src="{base}images/hydroresearch-logo-animated-cabin.svg" alt="HydroResearch" width="1055" height="450" loading="lazy" />
  <div class="ft-bottom">
    <p class="ft-legal">&copy; 2026 Yawar Hussain. All Rights Reserved.</p>
    <div class="ft-icons">
    <a class="ghost light" href="mailto:{EMAIL}">Email</a>
    <a href="{SOCIAL['scholar']}" aria-label="Google Scholar" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 3 1 9l11 6 9-4.9V17h2V9L12 3zM5 13.2v4c0 1.7 3.1 3.3 7 3.3s7-1.6 7-3.3v-4l-7 3.8-7-3.8z"/></svg></a>
    <a href="{SOCIAL['linkedin']}" aria-label="LinkedIn" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3V9.5zm7 0h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5c0-1.2 0-2.8-1.7-2.8s-2 1.3-2 2.700V21h-4V9.5z"/></svg></a>
    <a href="{SOCIAL['x']}" aria-label="X" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M18.2 2.5h3.3l-7.2 8.3 8.5 11.2h-6.7l-5.2-6.800-6 6.800H1.600l7.700-8.800L1.200 2.500H8l4.700 6.200 5.500-6.200zm-1.200 17.500h1.800L7 4.400H5.100L17 20z"/></svg></a>
    <button type="button" class="ft-chat" aria-label="Ask about Yawar's work"><svg viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="9" width="18" height="13" rx="4"/><path d="M14 9V5"/><circle cx="14" cy="4" r="1.3" fill="currentColor"/><circle cx="10.5" cy="15" r="1.4" fill="currentColor" stroke="none"/><circle cx="17.5" cy="15" r="1.4" fill="currentColor" stroke="none"/><path d="M10.5 19h7M2.5 14v4M25.5 14v4"/></svg></button>
    </div>
  </div>
</footer>
'''


def layout(title, active, body, base="", description=None):
    """Wrap `body` HTML in the full page shell. `active` is the href of the
    current page ('' for home, 'works/' for Works). `base` is the RELATIVE path
    back to the site root — "" at the root, "../" one level down, "../../" two
    levels down — so the site works when opened as files and at any GitHub
    Pages path."""
    description = description or "Yawar Hussain — geophysicist working on fibre-optic sensing and geohazard monitoring"
    page_title = "Yawar Hussain" if title == "Yawar Hussain" else f"{title} — Yawar Hussain"
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<title>{esc(page_title)}</title>
<meta name="viewport" content="width=device-width, initial-scale=1" />
<meta name="description" content="{esc(description)}" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Saira:wght@300;400;500;600&display=swap" />
<link rel="stylesheet" href="{base}assets/css/main.css?v={ASSET_VERSION}" />
{premium.CDN_HEAD}
</head>
<body>
{nav_html(active, base)}
<main class="wrap">
{body}
</main>
{footer_html(base)}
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
:root{
  --bg:#f3ede2; --fg:#10262b; --fg-soft:#4d5f62; --link:#0e3a43; --accent:#ff6a1f;
  --sage:#dfe7d6; --sand:#e5dfd2; --navy:#0e3a43; --rust:#ff6a1f; --tile:#ebe5d8;
  --navbg:#ebe5d8; --card-bg:#ffffff; --card-border:rgba(38,36,34,.16);
  --btn-bg:#e6e9dc; --btn-bg-hover:#dfe7d6; --btn-fg:#0e3a43; --underline:#10262b;
  --head:'Saira',Arial,Helvetica,sans-serif;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--fg);font:300 20px/1.55 system-ui,-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif}
h1,h2,h3,h4{font-family:var(--head);font-weight:500;margin:0;line-height:1.12}
a{color:inherit;text-decoration:none}
p a,li a,.post-body a{text-decoration:underline;text-underline-offset:3px;text-decoration-color:rgba(38,36,34,.35)}
p a:hover,li a:hover{text-decoration-color:currentColor}
img{max-width:100%}
.wrap{max-width:1560px;margin:0 auto;padding:0 clamp(14px,2.1vw,30px)}
.in{padding:0 clamp(0px,1vw,14px)}

/* header */
.site-header{position:sticky;top:0;z-index:20;background:var(--bg)}
.hd{max-width:1560px;margin:0 auto;display:flex;align-items:center;justify-content:space-between;gap:20px;padding:26px clamp(14px,3vw,43px)}
.brand{font:600 clamp(22px,2.4vw,30px)/1 var(--head);letter-spacing:.02em;color:var(--navy)}
.topnav{display:flex;gap:6px}
.topnav a{font-size:19px;padding:12px 11px;border-bottom:2px solid transparent}
.topnav a:hover,.topnav a.on{border-bottom-color:var(--fg)}
.burger{width:60px;height:60px;border-radius:50%;border:none;background:var(--fg);cursor:pointer;display:grid;place-content:center;gap:7px;padding:0}
.burger i{display:block;width:22px;height:2px;background:#fff}
.burger:hover{background:#3b3835}
@media (max-width:900px){.topnav{display:none}.burger{width:52px;height:52px}}

/* full-screen menu */
#overlay{position:fixed;inset:0;z-index:50;background:var(--navy);color:#fff;overflow:auto}
#overlay[hidden]{display:none}
.ov-in{max-width:1560px;margin:0 auto;padding:30px clamp(14px,3vw,43px) 60px}
.ov-close{display:block;margin-left:auto;background:none;border:1px solid #fff;color:#fff;border-radius:50px;padding:12px 24px;font:500 16px system-ui;cursor:pointer}
.ov-close:hover{background:#fff;color:var(--navy)}
.ov-nav{display:flex;flex-direction:column;gap:6px;margin-top:40px}
.ov-nav a{font:400 clamp(34px,5vw,64px)/1.2 var(--head)}
.ov-nav a:hover,.ov-nav a.on{color:var(--accent)}
.ov-mail{margin-top:40px;font-size:20px;opacity:.8}.ov-mail a{text-decoration:underline}

/* buttons */
.btn{display:inline-flex;align-items:center;gap:8px;background:var(--accent);color:var(--fg);font:500 16px/24px system-ui;padding:16px 32px;border-radius:50px;border:none;cursor:pointer}
.btn:hover{background:#80b9aa}
.ghost{display:inline-flex;align-items:center;gap:8px;border:1px solid var(--fg);color:var(--fg);font:500 16px/24px system-ui;padding:16px 24px;border-radius:50px}
.ghost:hover{background:var(--fg);color:#fff}
.ghost.light{border-color:#fff;color:#fff}
.ghost.light:hover{background:#fff;color:var(--navy)}
.center-cta{margin:20px 0}

/* hero */
.hero{position:relative;height:clamp(460px,58vw,800px);border-radius:12px;overflow:hidden;background:#9aa3ab}
.hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 40%}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(24,32,50,.62),rgba(24,32,50,0) 62%)}
.hero-txt{position:absolute;left:clamp(20px,3vw,42px);right:20px;bottom:clamp(28px,4vw,60px);z-index:2;color:#fff;max-width:560px}
@media(min-width:900px){.hero-txt{max-width:400px}.hero h1{font-size:clamp(40px,4.4vw,60px)}}
.hero h1{font-size:clamp(44px,5.2vw,72px);line-height:1;margin-bottom:24px}
.hero p{font-size:clamp(18px,1.7vw,24px);line-height:1.5;margin:0 0 30px}

/* intro */
.intro{display:grid;grid-template-columns:1fr 1.25fr;gap:clamp(24px,4vw,56px);padding:clamp(40px,5vw,80px) clamp(0px,1vw,14px) clamp(60px,9vw,140px)}
.intro h2{font-size:clamp(34px,3.6vw,50px);line-height:1.2}
.intro p{margin:0 0 30px;font-size:clamp(19px,1.7vw,24px);line-height:1.55}
@media (max-width:900px){.intro{grid-template-columns:1fr}}

/* tinted boxes */
.box{border-radius:12px;padding:clamp(50px,8vw,120px) clamp(18px,3vw,43px);background:var(--sage)}
.box.sand{background:var(--sand)}
.head{display:grid;grid-template-columns:1fr 1.3fr;gap:clamp(24px,4vw,56px);margin-bottom:clamp(40px,6vw,90px);align-items:start}
.head h2{font-size:clamp(34px,3.6vw,50px);line-height:1.2}
.head p{margin:0 0 28px;font-size:20px;line-height:1.55}
@media (max-width:900px){.head{grid-template-columns:1fr}}
.big{position:relative;display:block;border-radius:12px;overflow:hidden;margin-bottom:30px;aspect-ratio:1294/620;background:#9aa3ab}
.big img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.big::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(0,0,0,.5),rgba(0,0,0,0) 45%)}
.big .cap{position:absolute;left:30px;right:30px;bottom:26px;z-index:2;color:#fff;font:400 clamp(24px,2.6vw,34px)/1.2 var(--head);display:flex;justify-content:space-between;align-items:center}
.cards4{display:grid;grid-template-columns:repeat(4,1fr);gap:30px}
@media (max-width:1000px){.cards4{grid-template-columns:repeat(2,1fr);gap:20px}}
@media (max-width:520px){.cards4{grid-template-columns:1fr}}
.nav-card{background:var(--accent);border-radius:12px;min-height:clamp(150px,16vw,230px);padding:30px;display:flex;flex-direction:column;justify-content:flex-end}
.nav-card:hover{background:#80b9aa}
.nav-card h3{font:400 clamp(22px,1.9vw,26px)/1.2 var(--head);margin-bottom:8px;display:flex;justify-content:space-between;gap:8px}
.nav-card p{margin:0;font-size:17px;line-height:1.5;opacity:.75}

/* numbers */
.figs{padding:clamp(60px,9vw,140px) clamp(0px,1vw,14px) clamp(30px,4vw,60px)}
.figs .row{display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap;margin-bottom:clamp(30px,4vw,60px)}
.figs h2{font-size:clamp(34px,3.6vw,50px)}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:30px}
@media (max-width:900px){.stats{grid-template-columns:repeat(2,1fr)}}
.stat{border-left:8px solid var(--rust);padding-left:clamp(18px,2.4vw,40px)}
.stat .n{font:300 clamp(48px,6vw,88px)/1 var(--head)}
.stat .l{font-size:16px;line-height:1.5;margin-top:6px}

/* image pair */
.pair{display:grid;grid-template-columns:2fr 1fr;gap:30px;padding:clamp(30px,4vw,60px) clamp(0px,1vw,14px) clamp(40px,5vw,70px)}
.pair figure{margin:0;border-radius:12px;overflow:hidden;background:#9aa3ab;aspect-ratio:1910/1027}
.pair figure.tall{aspect-ratio:auto}
.pair img{width:100%;height:100%;object-fit:cover;display:block}
@media (max-width:760px){.pair{grid-template-columns:1fr}.pair figure.tall{aspect-ratio:1/1}}

/* method cards */
.mcards{display:grid;grid-template-columns:repeat(4,1fr);gap:30px}
@media (max-width:1000px){.mcards{grid-template-columns:repeat(2,1fr)}}
@media (max-width:520px){.mcards{grid-template-columns:1fr}}
.mc{display:block}
.mc .tile{background:var(--tile);border-radius:12px;aspect-ratio:301/295;display:grid;place-items:center}
.mc .tile img{width:60%;aspect-ratio:1;border-radius:50%;object-fit:cover;display:block}
.mc h3{font:400 clamp(24px,2.1vw,30px)/1.2 var(--head);margin:26px 0 10px;display:flex;align-items:center;gap:8px}
.mc p{margin:0;font-size:19px;line-height:1.5;opacity:.85}
.mc:hover h3{text-decoration:underline;text-underline-offset:5px}

/* stories */
.stories{padding:clamp(60px,8vw,110px) clamp(0px,1vw,14px) 10px}
.strip{display:flex;gap:22px;overflow-x:auto;padding:50px clamp(0px,1vw,14px) 100px;scroll-snap-type:x proximity}
.story{position:relative;flex:0 0 min(360px,80vw);height:520px;border-radius:12px;overflow:hidden;background:#9aa3ab;scroll-snap-align:start;color:#fff}
.story img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.story::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(0,0,0,.78),rgba(0,0,0,0) 58%)}
.story h3{position:absolute;left:28px;right:28px;bottom:28px;z-index:2;font:400 clamp(22px,2vw,28px)/1.25 var(--head)}
.story small{display:block;font:300 14px system-ui;opacity:.8;margin-bottom:8px}
.story:hover img{transform:scale(1.02)}
.story img{transition:transform .4s ease}

/* contact + footer */
.contact-grid{display:grid;grid-template-columns:1fr 1.3fr;gap:clamp(24px,4vw,56px)}
@media (max-width:900px){.contact-grid{grid-template-columns:1fr}}
.contact-grid h2{font-size:clamp(34px,3.6vw,50px);line-height:1.2;margin-bottom:20px}
.contact-grid p{margin:0 0 14px;font-size:20px;line-height:1.55}
.site-footer{background:var(--navy);color:#fff;border-radius:22px;margin:30px clamp(14px,2.1vw,30px) clamp(14px,2.1vw,30px);padding:clamp(50px,7vw,110px) clamp(18px,3vw,43px) 50px;max-width:1500px}
@media (min-width:1620px){.site-footer{margin-left:auto;margin-right:auto}}
.ft-cols{display:grid;grid-template-columns:1.6fr 1fr 1fr;gap:40px}
@media (max-width:760px){.ft-cols{grid-template-columns:1fr}}
.ft-brand{font:600 clamp(26px,2.6vw,34px)/1 var(--head);letter-spacing:.02em;margin-bottom:24px}
.site-footer p{margin:0 0 26px;font-size:19px;line-height:1.6}
.site-footer ul{list-style:none;margin:0;padding:0;font-size:21px}
.site-footer li{margin-bottom:18px}
.site-footer a:hover{text-decoration:underline;text-underline-offset:4px}
.site-footer .ghost:hover{text-decoration:none}
.ft-left p{margin:0 0 26px}
.ft-social{display:flex;gap:14px;align-items:center}
.ft-actions{display:flex;flex-wrap:wrap;align-items:center;gap:18px}
.ft-social a{display:inline-flex;width:46px;height:46px;border:1px solid #fff;border-radius:50%;align-items:center;justify-content:center;transition:background .2s,color .2s}
.ft-social a:hover{background:#fff;color:var(--navy);text-decoration:none}
.ft-chat{display:inline-flex;width:46px;height:46px;border:1px solid #fff;border-radius:50%;background:none;color:#fff;align-items:center;justify-content:center;cursor:pointer;padding:0;transition:background .2s,color .2s}
.ft-chat:hover{background:#fff;color:var(--navy)}
.ft-chat svg{width:26px;height:26px}
#chat-fab{display:none!important}
.ft-social svg{width:20px;height:20px}
.ft-anim{display:block;width:64%;height:auto;margin-left:auto;margin-right:auto;margin-top:clamp(40px,6vw,90px)}
.site-footer p.ft-legal{margin:70px 0 0;text-align:center;font-size:15px;opacity:.65}

/* inner pages */
main.wrap > h3.page-heading,.page-heading{font:500 clamp(40px,5vw,72px)/1.05 var(--head);margin:clamp(24px,4vw,50px) clamp(0px,1vw,14px) clamp(24px,3vw,40px)}
.sub-heading{font:500 clamp(26px,2.6vw,36px)/1.2 var(--head);margin:0 clamp(0px,1vw,14px) 20px}
article .page-heading{font-size:clamp(32px,3.6vw,52px);margin-left:0;margin-right:0}
.sec{padding:0 clamp(0px,1vw,14px)}
.para{font-size:clamp(19px,1.7vw,24px);line-height:1.55;max-width:900px;margin:0 0 30px;padding:0 clamp(0px,1vw,14px)}
.divider{border:none;border-top:1px solid var(--card-border);margin:44px 0}
.grid2{display:grid;grid-template-columns:repeat(2,1fr);gap:24px;margin:8px 0 20px}
@media (max-width:760px){.grid2{grid-template-columns:1fr}}
.grid-auto{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:24px;margin:8px 0 20px}
.grid-card{display:block;background:var(--sage);border-radius:12px;padding:28px;color:var(--fg)}
a.grid-card:hover{background:var(--accent)}
.grid-thumb{width:46px;height:46px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:var(--accent);color:var(--fg);margin:0 0 14px}
.grid-title{font:500 24px/1.25 var(--head);margin-bottom:8px}
.grid-desc{font-size:17px;line-height:1.55;opacity:.85}
.empty-state{border:1px dashed var(--card-border);border-radius:12px;padding:40px 24px;text-align:center}
.plain-list{padding-left:1.2em;margin:0 0 8px;line-height:1.7;font-size:19px}
.plain-list li{margin-bottom:10px}
.pub-cat{background:var(--sand);border-radius:12px;padding:20px 26px;margin-bottom:14px}
.pub-cat summary{cursor:pointer;font:500 24px/1.3 var(--head);list-style:none}
.pub-cat summary::-webkit-details-marker{display:none}
.pub-cat summary:before{content:'+';display:inline-block;width:26px;font-weight:300}
.pub-cat[open] summary:before{content:'\\2212'}
.count{font:300 15px system-ui;opacity:.7;margin-left:6px}
.pub-list{padding-left:1.4em;margin:16px 0 4px;line-height:1.6}
.pub-list li{margin-bottom:12px;font-size:17px}

/* post cards (blog/news index) */
.post-grid{grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}
.post-card{display:flex;flex-direction:column;background:var(--sage);border-radius:12px;overflow:hidden;color:var(--fg)}
a.post-card:hover{background:var(--accent)}
.post-card-cover{height:230px;background-size:cover;background-position:center}
.post-card-cover-empty{display:flex;align-items:center;justify-content:center;background:var(--tile)}
.post-card-body{padding:26px}
.post-date{font-size:14px;opacity:.7}
.post-title{font:500 26px/1.2 var(--head);margin:8px 0 10px}
.post-summary{font-size:17px;line-height:1.55;opacity:.85}
.news-fly{opacity:0;animation:newsFlyIn .6s ease forwards;animation-delay:var(--d,0s)}
@keyframes newsFlyIn{from{opacity:0;transform:translate(var(--fx,0),var(--fy,0))}to{opacity:1;transform:none}}

/* single post */
article{max-width:900px;margin:0 auto;padding:0 clamp(0px,1vw,14px) 40px}
.post-cover{display:block;width:100%;max-height:460px;object-fit:cover;border-radius:12px;margin:0 0 28px}
.post-body{line-height:1.75;font-size:20px}
.post-body h1,.post-body h2,.post-body h3{margin:1.6em 0 .5em;font-family:var(--head)}
.post-body p{margin:0 0 1.1em}
.post-body img{border-radius:12px;display:block;margin:1.4em 0}
.post-body pre{background:var(--sand);border-radius:12px;padding:16px;overflow-x:auto}
.post-body code{background:var(--sand);border-radius:4px;padding:.1em .35em;font-size:.9em}
.post-body pre code{background:none;padding:0}
.post-body blockquote{border-left:4px solid var(--accent);margin:0 0 1.1em;padding:.2em 1.2em}
.post-body table{border-collapse:collapse;width:100%;margin:0 0 1.4em;font-size:17px}
.post-body th,.post-body td{border:1px solid var(--card-border);padding:8px 10px;text-align:left}
.post-body th{background:var(--sand)}
@media print{.site-header,#overlay,.site-footer{display:none}}
'''

SCRIPT = '''
(function(){
  var ov = document.getElementById('overlay'), openBtn = document.getElementById('menu-btn'),
      closeBtn = document.getElementById('ov-close');
  if (!ov || !openBtn) return;
  function show(on){
    ov.hidden = !on; openBtn.setAttribute('aria-expanded', on ? 'true' : 'false');
    document.body.style.overflow = on ? 'hidden' : '';
    if (on) closeBtn.focus(); else openBtn.focus();
  }
  openBtn.addEventListener('click', function(){ show(true); });
  closeBtn.addEventListener('click', function(){ show(false); });
  ov.addEventListener('click', function(e){ if (e.target.closest('a')) show(false); });
  document.addEventListener('keydown', function(e){ if (e.key === 'Escape' && !ov.hidden) show(false); });
})();
'''

import chat, premium
CSS += chat.CSS + premium.CSS
SCRIPT += chat.JS + premium.JS

import hashlib
ASSET_VERSION = hashlib.sha256((CSS + SCRIPT).encode("utf-8")).hexdigest()[:10]
