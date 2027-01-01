#!/usr/bin/env python3
"""Build the static site into dist/.

    pip install -r requirements.txt
    python build.py
    python -m http.server -d dist 8000     # preview at http://localhost:8000

Add a blog post: copy content/posts/_template.md to
content/posts/YYYY-MM-DD-my-post.md, fill it in, run `python build.py` again
(or just push — the GitHub Actions workflow does this for you, see README).
No other file needs to change; the post appears on the Blog page automatically.
"""
import hashlib
import json
import re
import shutil
from pathlib import Path
import markdown
import sys

sys.path.insert(0, str(Path(__file__).parent / "generator"))  # code lives in generator/

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent / "generator"))
import theme
import slides
import data
import kb
import metrics

OPENALEX = "https://openalex.org/A5057792760"
ROOT = Path(__file__).parent
OUT = ROOT / "dist"
POSTS_DIR = ROOT / "content/posts"
NEWS_DIR = ROOT / "content/news"
ABSTRACTS_DIR = ROOT / "content/abstracts"   # graphical abstracts of papers, written by graphical_abstract.py


def find_abstract_fig():
    """The abstract_fig folder: normally ROOT/abstract_fig, but also found if it was copied one level too deep."""
    if (ROOT / "abstract_fig").is_dir():
        return ROOT / "abstract_fig"
    for p in sorted(ROOT.rglob("abstract_fig")):
        if p.is_dir() and OUT not in p.parents:
            print(f"NOTE using pictures from {p} (best place: {ROOT / 'abstract_fig'})")
            return p
    print(f"WARNING no abstract_fig folder in {ROOT}: copy graphical_abstracts/for_website/abstract_fig here")
    return None


ABSTRACT_FIG = find_abstract_fig()


def reading_time(body_html):
    text = re.sub(r"<[^>]+>", " ", body_html)
    words = len(text.split())
    minutes = max(1, round(words / 200))
    return f"{minutes} min read"


def load_posts():
    posts = []
    for f in sorted(POSTS_DIR.glob("*.md")):
        if f.name.startswith("_"):
            continue  # _template.md and similar are skipped
        md = markdown.Markdown(extensions=["meta", "extra"])
        body_html = md.convert(f.read_text(encoding="utf-8"))
        meta = md.Meta or {}
        posts.append({
            "slug": f.stem,
            "title": meta.get("title", [f.stem])[0],
            "date": meta.get("date", [""])[0],
            "summary": meta.get("summary", [""])[0],
            "cover": meta.get("cover", [""])[0],
            "body_html": body_html,
        })
        posts[-1]["reading_time"] = reading_time(body_html)
    posts.sort(key=lambda p: p["date"], reverse=True)
    return posts


def load_news():
    news = []
    if NEWS_DIR.exists():
        for f in sorted(NEWS_DIR.glob("*.md")):
            if f.name.startswith("_"):
                continue  # _template.md and similar are skipped
            md = markdown.Markdown(extensions=["meta", "extra"])
            body_html = md.convert(f.read_text(encoding="utf-8"))
            meta = md.Meta or {}
            news.append({
                "slug": f.stem,
                "title": meta.get("title", [f.stem])[0],
                "date": meta.get("date", [""])[0],
                "summary": meta.get("summary", [""])[0],
                "cover": meta.get("cover", [""])[0],
                "body_html": body_html,
            })
            news[-1]["reading_time"] = reading_time(body_html)
    news.sort(key=lambda n: n["date"], reverse=True)
    return news


EXTRA_CSS = """
/* category buttons above the paper cards */
.ga-wrap{position:relative;box-sizing:border-box;margin:clamp(16px,2vw,28px) 0 0;background:var(--band);border-radius:40px;overflow:hidden}
.ga-filters{display:flex;flex-wrap:wrap;gap:10px;margin:0;padding:clamp(16px,2vw,26px) clamp(16px,2.5vw,36px) 0}
.ga-strips{position:relative}
.ga-strips .rb{width:auto!important;margin:0!important;background:none!important;border-radius:0!important}
.ga-f{text-align:center;justify-content:center;cursor:pointer;font-size:clamp(13px,1.1vw,16px);padding:11px 22px;transition:background-color .25s,color .25s,box-shadow .25s}
.ga-f[aria-pressed=true]{background:#c4cac9!important;background-image:none!important;color:#2d3a3d!important;border-color:#c4cac9!important;box-shadow:inset 0 2px 6px rgba(0,0,0,.2)!important;transform:none!important}
.rb-ga[hidden]{display:none!important}
.pg-bar{display:flex;flex-wrap:wrap;gap:12px;margin:8px 0 20px}
.pg-img{display:block;width:100%;max-width:860px;margin:0 auto;border-radius:12px;background:#fff;box-shadow:0 6px 22px rgba(0,0,0,.18)}
@media (max-width:700px){.ga-filters{justify-content:center;padding:16px 12px 0}.ga-f{padding:9px 15px;font-size:13px}}
/* footer: low box, filled by the AssetSeis logo */
.site-footer{padding-top:18px!important;padding-bottom:22px!important}
.site-footer .ft-anim{margin-top:0!important;max-width:800px;width:72%}
.site-footer .ft-bottom{margin-top:10px!important}
/* phones: round logo on the left, buttons in one line under the name */
@media (max-width:700px){.site-footer{padding:14px 12px 12px!important}.site-footer .ft-anim{width:100%!important;max-width:none}
.site-footer .ft-bottom{flex-direction:column-reverse;flex-wrap:nowrap;align-items:stretch;gap:0;margin:0!important}
.site-footer .ft-icons{display:flex;flex-wrap:nowrap;justify-content:space-between;align-items:center;gap:3px;max-width:270px;margin:-5.2% 3% 0 32.5%}
.site-footer .ft-icons a:not(.ghost),.site-footer .ft-icons .ft-chat{width:32px;height:32px;flex:none}
.site-footer .ft-icons .ghost.light{font-size:13px;padding:0 9px;height:32px}
.site-footer p.ft-legal{margin:max(8px,calc(5.2% - 26px)) 0 0!important;text-align:center!important;font-size:12px}}
/* wide screens: the logo fills the box, and the links sit under its name */
@media (min-width:1100px){.site-footer{position:relative}.site-footer .ft-anim{width:100%;max-width:1500px}
.site-footer .ft-bottom{position:absolute;right:max(38px,calc(50% - 750px));bottom:24px;width:min(calc((100% - 76px)*.63),945px);margin:0!important;flex-wrap:nowrap;gap:16px}.site-footer .ft-icons{flex-wrap:nowrap;gap:12px}}
/* article cards: brochure picture, top part */
.rb-ga .c img{aspect-ratio:4/3!important;object-fit:cover!important;object-position:top center!important;background:#fff}
/* paper page: brochure thumbnail, click opens it large */
.ga-cover{position:relative;display:block;width:100%;max-width:760px;margin:18px 0 6px;padding:0;border:0;background:none;cursor:zoom-in}
.ga-cover img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;object-position:top center;border-radius:12px;box-shadow:0 6px 22px rgba(0,0,0,.18)}
.ga-open{position:absolute;left:12px;bottom:12px;padding:7px 14px;border-radius:999px;background:#ff6a1f;color:#fff;font:600 14px system-ui}
#ga-zoom .ga-row{display:block;max-height:80vh;overflow:auto;text-align:center}
#ga-zoom .ga-row img{display:inline-block;width:auto;max-width:min(100%,900px);height:auto;max-height:none}
#ga-zoom .ga-pdf{margin:10px 0 0;text-align:center}
.rb-ga .c-main{display:contents;color:inherit;text-decoration:none}
.rb-ga .c a.c-more{margin-top:auto;align-self:flex-start;color:inherit;text-decoration:none}
/* card-simple: the picture fills the card */
.rb-ga .c{padding:0!important;gap:0!important;overflow:hidden}
.rb-ga .c img{flex:1 1 auto;min-height:0;width:100%!important;height:auto!important;aspect-ratio:auto!important;object-fit:contain!important;border-radius:0!important;padding:0!important;background:#fff}
"""

# a change in EXTRA_CSS must change the file's address too, or browsers keep showing the old look
theme.ASSET_VERSION = hashlib.sha256((theme.CSS + EXTRA_CSS + theme.SCRIPT).encode("utf-8")).hexdigest()[:10]


def load_abstracts():
    """Graphical abstracts: one .md per paper (Title, Date, Summary, Cover, Figures, DOI, Link)."""
    items = []
    if ABSTRACTS_DIR.exists():
        for f in sorted(ABSTRACTS_DIR.glob("*.md")):
            if f.name.startswith("_"):
                continue
            md = markdown.Markdown(extensions=["meta", "extra"])
            body_html = md.convert(f.read_text(encoding="utf-8"))
            meta = md.Meta or {}
            get = lambda k: meta.get(k, [""])[0]
            figures = [x.strip() for x in get("figures").split(",") if x.strip()]
            for pic in [get("cover"), get("brochure")] + figures:  # a missing picture shows as a black card
                if pic and not (ABSTRACT_FIG and (ABSTRACT_FIG.parent / pic).exists()):
                    print(f"WARNING {f.name}: picture not found: {pic} (looked in {ABSTRACT_FIG or ROOT / 'abstract_fig'})")
            items.append({"slug": f.stem, "title": get("title") or f.stem, "date": get("date"),
                          "summary": get("summary"), "cover": get("cover"), "brochure": get("brochure"), "figures": figures,
                          "doi": get("doi"), "link": get("link") or (f"https://doi.org/{get('doi')}" if get("doi") else ""),
                          "body_html": body_html,
                          "reading_time": ("Brochure (PDF)" if get("brochure") else f"{len(figures)} figure{'s' * (len(figures) != 1)}")})
    items.sort(key=lambda a: a["date"], reverse=True)
    return items


def abstract_page(a):
    """One paper: short version first (title, date, text), brochure picture; click opens the brochure large."""
    pdf = (f'<p class="ga-hint"><a class="btn" href="../../{theme.esc(a["brochure"])}" target="_blank" rel="noopener">Open the brochure (PDF)</a></p>'
           if a.get("brochure") else '<p class="ga-hint">Click the picture to see the figures large, then click one to zoom in.</p>')
    figs = (f'<img src="../../{theme.esc(a["cover"])}" alt="Brochure" />' if a.get("brochure") else
            "".join(f'<img src="../../{theme.esc(f)}" alt="Figure from the paper" loading="lazy" />' for f in a["figures"])
            or f'<img src="../../{theme.esc(a["cover"])}" alt="Brochure" />')
    open_pdf = (f'<a class="btn" href="../../{theme.esc(a["brochure"])}" target="_blank" rel="noopener">Open the brochure (PDF)</a>'
                if a.get("brochure") else "")
    button = (f'<a class="btn" href="{theme.esc(a["link"])}" target="_blank" rel="noopener">'
              f'Click me for further reading {theme.ICON_ARROW}</a>') if a["link"] else ""
    return f'''
<article class="ga">
  <h3 class="page-heading">{theme.esc(a["title"])}</h3>
  <button type="button" class="ga-cover" aria-label="Open the brochure large">
    <img src="../../{theme.esc(a["cover"])}" alt="Brochure of the paper" />
    <span class="ga-open">Click to open the brochure</span>
  </button>
  {pdf}
  <p>{button}</p>
  <p><a href="../../index.html">&larr; Back to home</a></p>
  <dialog id="ga-zoom" aria-label="Brochure, large"><div class="ga-row">{figs}</div><p class="ga-pdf">{open_pdf}</p></dialog>
</article>
'''

def post_card(item, cover_prefix, href, index=0, animate=False, extra_class=""):
    if item["cover"]:
        thumb = f'<div class="post-card-cover" style="background-image:url(\'{cover_prefix}{item["cover"]}\')"></div>'
    else:
        thumb = f'<div class="post-card-cover post-card-cover-empty">{theme.ICON_PEN}</div>'
    cls = "post-card" + (f" {extra_class}" if extra_class else "")
    style = ""
    if animate:
        # Cycle through 4 entry directions so consecutive articles feel varied:
        # left, right, top, bottom.
        directions = [(-40, 0), (40, 0), (0, -30), (0, 30)]
        fx, fy = directions[index % 4]
        delay = min(index * 0.25, 1.5)
        cls += " news-fly"
        style = f' style="--d:{delay:.2f}s;--fx:{fx}px;--fy:{fy}px"'
    return f'''<a class="{cls}"{style} href="{href}">
  {thumb}
  <div class="post-card-body">
    <div class="post-date">{theme.esc(item["date"])} &middot; {theme.esc(item["reading_time"])}</div>
    <div class="post-title">{theme.esc(item["title"])}</div>
    <div class="post-summary">{theme.esc(item["summary"])}</div>
  </div>
</a>'''


def news_index_page(news):
    if not news:
        body = f'''<div class="empty-state">
  <div class="grid-thumb" style="margin:0 auto 12px">{theme.ICON_PEN}</div>
  <p>No news yet — updates on new publications, project milestones and other announcements
  will show up here.</p>
</div>'''
    else:
        cards = "".join(post_card(n, "../", f'{n["slug"]}/index.html', i, animate=True) for i, n in enumerate(news))
        body = f'<div class="grid-auto post-grid">{cards}</div>'
    return f'''
<h3 class="page-heading">News</h3>
{body}
'''


def news_item_page(n):
    cover_html = f'<img class="post-cover" src="../../{n["cover"]}" alt="" />' if n["cover"] else ""
    return f'''
<article>
  {cover_html}
  <h3 class="page-heading">{theme.esc(n["title"])}</h3>
  <p class="post-date">{theme.esc(n["date"])} &middot; {theme.esc(n["reading_time"])}</p>
  <div class="post-body">{n["body_html"]}</div>
  <p><a href="../index.html">&larr; Back to News</a></p>
</article>
'''


def story_cards(items):
    """Overlay cards for the home 'Blog & news' strip (blog posts first; news
    items that duplicate a post title are skipped)."""
    seen, out = set(), []
    for kind, item in items:
        if item["title"] in seen:
            continue
        seen.add(item["title"])
        img = f'<img src="{item["cover"]}" alt="" loading="lazy" />' if item["cover"] else ""
        out.append(f'''<a class="story" href="{kind}/{item["slug"]}/index.html">
  {img}
  <h3><small>{theme.esc(item["date"])}</small>{theme.esc(item["title"])}</h3>
</a>''')
    return "".join(out)


GA_FILTERS = [("hydrology", "Hydrology"), ("geohazard", "Geohazard"), ("karst", "Karst")]


def ga_pages(key):
    """First-page cards of one category (abstract_fig/pages/<key>-<n>.png). Each opens its own page with the first page
    large, a Go back button and, if the paper has a link in abstract_fig/pages/links.txt, a Read more button."""
    num = lambda p: [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", p.stem)]
    folder, links = ROOT / "abstract_fig" / "pages", {}
    if (folder / "links.txt").exists():
        for line in (folder / "links.txt").read_text(encoding="utf-8").splitlines():
            if "=" in line:
                k, v = line.split("=", 1)
                links[k.strip().lower()] = v.strip()
    out = []
    for png in sorted(folder.glob(f"{key}-*.png"), key=num):
        name, url, pdf = png.stem, links.get(png.stem.lower(), ""), png.with_suffix(".pdf")
        read = (f'<a class="btn" href="{theme.esc(url)}" target="_blank" rel="noopener">Read more {theme.ICON_ARROW}</a>' if url else "")
        img = f'<img class="pg-img" src="../../abstract_fig/pages/{png.name}" alt="First page of the paper" />'
        body = (f'<div class="pg-bar"><a class="btn" href="../../index.html" onclick="if(history.length>1){{history.back();return false}}">'
                f'&larr; Go back</a>{read}</div>'
                + (f'<a href="../../abstract_fig/pages/{pdf.name}" target="_blank" rel="noopener">{img}</a>' if pdf.exists() else img))
        (OUT / "read" / name).mkdir(parents=True, exist_ok=True)
        (OUT / "read" / name / "index.html").write_text(theme.layout(name.replace("-", " ").title(), "", body, base="../../"), encoding="utf-8")
        out.append({"slug": name, "title": name.replace("-", " "), "date": "", "link": "", "reading_time": "", "summary": "",
                    "cover": f"abstract_fig/pages/{png.name}", "brochure": f"read/{name}/index.html"})
    return out


def ga_ribbons(abstracts, card):
    """Filter buttons + the normal strip + one hidden strip per category made of first-page cards."""
    if not abstracts:
        return ""

    def band(items, key, hidden):
        cards = "".join(card(a, k) for k in range(-(-8 // len(items))) for a in items)
        return (f'<section class="rb rb-ga" data-ga="{key}" aria-label="Graphical abstracts of papers"'
                f'{" hidden" if hidden else ""}><div class="rib">{cards}</div></section>')

    out, btns = [band(abstracts, "", False)], []
    for key, label in GA_FILTERS:
        items = ga_pages(key)
        if items:
            out.append(band(items, key, True))
            btns.append(f'<button type="button" class="btn ga-f" data-f="{key}" aria-pressed="false">{label}</button>')
    if not btns:
        return out[0]
    bar = f'<div class="ga-filters" role="group" aria-label="Show papers of one category">{"".join(btns)}</div>'
    js = ("<script>(function(){var bs=[].slice.call(document.querySelectorAll('.ga-f')),ss=[].slice.call(document.querySelectorAll('.rb-ga'));"
          "bs.forEach(function(b){b.addEventListener('click',function(){var on=b.getAttribute('aria-pressed')!=='true',f=on?b.dataset.f:'';"
          "bs.forEach(function(x){x.setAttribute('aria-pressed',String(x===b&&on))});"
          "ss.forEach(function(s){s.hidden=s.dataset.ga!==f})})})})();</script>")
    return f'<div class="ga-wrap">{bar}<div class="ga-strips">{"".join(out)}</div></div>' + js


def home_page(posts, news, abstracts=()):
    extra_slides = "".join(f'<img src="{p}" alt="" loading="lazy" />' for p in slides.find_paths(ROOT))
    methods = [
        ("images/diagrams/fig05-das-still.webp", "DAS / DTS / DSS", "Distributed acoustic, temperature and strain sensing on dams, mines and slopes.", "fieldwork/index.html"),
        ("images/diagrams/fig06-ambient-noise-still.webp", "Ambient noise", "Interferometry and passive seismic monitoring of structures.", "publications/index.html"),
        ("images/diagrams/fig07-masw-still.webp", "MASW", "Multichannel analysis of surface waves for shear-wave velocity.", "blog/index.html"),
        ("images/diagrams/fig08-gpr-ert-still.webp", "GPR &amp; ERT", "Radar and resistivity imaging of caves, landslides and aquifers.", "publications/index.html"),
    ]
    method_cards = "".join(
        f'''<a class="mc" href="{href}"><div class="tile"><img src="{img}" alt="" loading="lazy" /></div>
  <h3>{title} {theme.ICON_ARROW}</h3><p>{desc}</p></a>'''
        for img, title, desc, href in methods)
    nav_cards = "".join(
        f'''<a class="nav-card" href="{href}"><h3>{title} {theme.ICON_ARROW}</h3><p>{desc}</p></a>'''
        for href, title, desc in [
            ("fieldwork/index.html", "Fieldwork", "DAS/DTS installs, seismic surveys, geohazard site work"),
            ("works/index.html#projects", "Projects &amp; grants", "Dam monitoring, hanging-wall monitoring, funded work"),
            ("publications/index.html", "Publications", "35+ peer-reviewed papers on Scopus"),
            ("works/index.html#editorial", "Editorial &amp; teaching", "Handling Editor, Seismica; Associate Editor, IJEEG"),
        ])
    seen_t = set()
    ribbon = ""
    for kind, item in [("blog", p) for p in posts] + [("news", n) for n in news]:
        if item["title"] in seen_t:
            continue
        seen_t.add(item["title"])
        cover = f'<img src="{item["cover"]}" alt="" decoding="async" />' if item["cover"] else ""
        ribbon += (f'<a class="c" href="{kind}/{item["slug"]}/index.html">{cover}<b>{"Blog" if kind == "blog" else "News"}</b>'
                   f'<div><small>{theme.esc(item["date"])}</small><span>{theme.esc(item["title"])}</span></div></a>')
    stories = story_cards([("blog", p) for p in posts] + [("news", n) for n in news])
    # graphical abstracts: same moving ribbon as Blog & news; repeated so a few papers still fill the band
    def ga_card(a, k):
        hid = " tabindex=-1 aria-hidden=true" if k else ""
        return (f'<a class="c" href="{a.get("brochure") or "research/" + a["slug"] + "/index.html"}" target="_blank" rel="noopener" aria-label="{theme.esc(a["title"])}"{hid}>'   # card-simple card-direct
                f'<img src="{a["cover"]}" alt="" decoding="async" /></a>')   # only the brochure, no text
    ga_ribbon = ga_ribbons(abstracts, ga_card)
    m = metrics.load()
    return f'''
<section class="hero">
  <img src="images/hero/fig01-hero.jpg" alt="" width="1910" height="1000" />
  <div class="hero-txt">
    <p>Geophysicist working on fibre-optic sensing, passive seismic methods and geohazard monitoring of infrastructure.</p>
  </div>
</section>

<section class="rb" aria-label="Latest blog and news"><div class="rib">{ribbon}</div></section>

<section class="intro">
  <h2>Fibre-optic sensing and <em>geohazard</em> monitoring</h2>
  <div>
    <p>Geophysicist specialising in near-surface geophysics and infrastructure hazard monitoring, with over 15 years of experience across Brazil, Belgium, Italy, the US and Sweden. Now at HydroResearch, Stockholm.</p>
  </div>
</section>

<section class="figs">
  <div class="stats">
    <div class="stat"><div class="n">15+</div><div class="l">Years of experience</div></div>
    <div class="stat"><div class="n">35+</div><div class="l">Peer-reviewed papers</div></div>
    <div class="stat"><div class="n">{m["h_index"]}</div><div class="l">H-index (<a href="{OPENALEX}" target="_blank" rel="noopener">OpenAlex</a>)</div></div>
    <div class="stat"><div class="n">{m["citations"]}</div><div class="l">Citations (<a href="{OPENALEX}" target="_blank" rel="noopener">OpenAlex</a>)</div></div>
  </div>
</section>

<section class="box">
  <div class="head"><h2>Research and professional work</h2>
    <p>Explore the fieldwork, projects and grants, publications, editorial roles and teaching behind the work.</p></div>
  <a class="big" href="fieldwork/index.html"><img src="images/hero/fig02-research.jpg" alt="" loading="lazy" />{extra_slides}
    <span class="cap">Fieldwork {theme.ICON_ARROW}</span></a>
  {ga_ribbon}
</section>

<section class="box">
  <div class="head"><h2>Methods</h2>
    <div><p>Distributed fibre-optic sensing, passive seismic, surface-wave and radar methods, applied from field deployment through to interpretation.</p>
    <a class="ghost" href="works/index.html#projects">See projects {theme.ICON_ARROW}</a></div></div>
  <div class="mcards">{method_cards}</div>
</section>

'''


def works_page():
    employment_cards = "".join(
        theme.static_card("briefcase", theme.role_title(bold), desc)
        for bold, desc in data.EMPLOYMENT
    )
    project_cards = "".join(
        theme.static_card(icon, title, desc) for icon, title, desc in data.PROJECTS
    )
    def editorial_line(role, org, url):
        org_html = theme.esc(org)
        if url:
            org_html = f'<a href="{theme.esc(url)}" target="_blank" rel="noopener">{org_html}</a>'
        return f'<li><b>{theme.esc(role)}</b> — {org_html}</li>'
    editorial_items = "".join(editorial_line(role, org, url) for role, org, url in data.EDITORIAL)
    education_items = "".join(
        f'<li>{theme.esc(deg)} — {theme.esc(place)}</li>'
        for deg, place in data.EDUCATION
    )
    def teaching_line(role, desc, url):
        line = f'<li><b>{theme.esc(role)}</b> — {theme.esc(desc)}'
        if url:
            line += f' <a href="{theme.esc(url)}" target="_blank" rel="noopener">(read more)</a>'
        return line + '</li>'
    teaching_items = "".join(teaching_line(role, desc, url) for role, desc, url in data.TEACHING)
    conferences_items = "".join(f'<li>{theme.esc(c)}</li>' for c in data.CONFERENCES)
    return f'''
<h3 class="page-heading">Works</h3>

<h4 class="sub-heading">Employment</h4>
{theme.grid(employment_cards)}

<hr class="divider" />
<h4 class="sub-heading" id="projects">Projects &amp; Grants</h4>
{theme.grid(project_cards)}

<hr class="divider" />
<h4 class="sub-heading" id="editorial">Editorial Contributions</h4>
{theme.plain_list(editorial_items)}

<hr class="divider" />
<h4 class="sub-heading">Education</h4>
{theme.plain_list(education_items)}

<hr class="divider" />
<h4 class="sub-heading" id="teaching">Teaching</h4>
{theme.plain_list(teaching_items)}

<hr class="divider" />
<h4 class="sub-heading">Selected Conferences</h4>
{theme.plain_list(conferences_items)}
'''


def fieldwork_page():
    cards = "".join(theme.static_card("pin", "", item) for item in data.FIELDWORK)
    return f'''
<h3 class="page-heading">Fieldwork</h3>
<p class="para">Field deployments spanning dam and mine monitoring, seismic surveys and geohazard site
investigations across Sweden, Italy, Belgium, Spain, Brazil and the United States.</p>
{theme.grid(cards)}
'''


def publications_page():
    m = metrics.load()
    return f'''
<h3 class="page-heading">Publications</h3>
<p class="para">35+ peer-reviewed papers, grouped by topic. {m["citations"]} citations and an H-index of {m["h_index"]} on <a href="{OPENALEX}" target="_blank" rel="noopener">OpenAlex</a>, updated weekly. See also <a href="https://www.scopus.com/authid/detail.uri?authorId=57190981199" target="_blank" rel="noopener">Scopus</a> and <a href="{theme.SOCIAL["scholar"]}" target="_blank" rel="noopener">Google Scholar</a>.</p>
{theme.pubs_accordion(data.PUBLICATIONS)}
'''


def blog_index_page(posts):
    if not posts:
        body = f'''<div class="empty-state">
  <div class="grid-thumb" style="margin:0 auto 12px">{theme.ICON_PEN}</div>
  <p>No posts yet — this space is reserved for write-ups on fibre-optic sensing, near-surface geophysics
  and fieldwork notes. Check back soon, or get in touch if you&apos;d like to be notified.</p>
  <div class="center-cta"><a class="btn" href="mailto:yawar.pgn@gmail.com">{theme.ICON_MAIL} Notify me</a></div>
</div>'''
    else:
        cards = "".join(post_card(p, "../", f'{p["slug"]}/index.html', i) for i, p in enumerate(posts))
        body = f'<div class="grid-auto post-grid">{cards}</div>'
    return f'''
<h3 class="page-heading">Blog</h3>
{body}
'''


def post_page(p):
    cover_html = f'<img class="post-cover" src="../../{p["cover"]}" alt="" />' if p["cover"] else ""
    return f'''
<article>
  {cover_html}
  <h3 class="page-heading">{theme.esc(p["title"])}</h3>
  <p class="post-date">{theme.esc(p["date"])} &middot; {theme.esc(p["reading_time"])}</p>
  <div class="post-body">{p["body_html"]}</div>
  <p><a href="../index.html">&larr; Back to Blog</a></p>
</article>
'''


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets/css").mkdir(parents=True)
    (OUT / "assets/js").mkdir(parents=True)
    (OUT / "works").mkdir(parents=True)
    (OUT / "fieldwork").mkdir(parents=True)
    (OUT / "publications").mkdir(parents=True)
    (OUT / "blog").mkdir(parents=True)
    (OUT / "news").mkdir(parents=True)
    (OUT / "research").mkdir(parents=True)

    (OUT / "assets/css/main.css").write_text(theme.CSS + EXTRA_CSS)
    (OUT / "assets/js/main.js").write_text(theme.SCRIPT)
    shutil.copytree(ROOT / "images", OUT / "images")  # profile photo + any blog-post images
    if ABSTRACT_FIG:
        shutil.copytree(ABSTRACT_FIG, OUT / "abstract_fig")  # graphical abstract covers + figures
    slides.process(ROOT, OUT)
    if (ROOT / "files").exists():
        shutil.copytree(ROOT / "files", OUT / "files")  # CV and other downloadable documents
    (OUT / ".nojekyll").write_text("")  # tell GitHub Pages this isn't a Jekyll site

    posts = load_posts()
    news = load_news()
    (OUT / "assets/js/kb.json").write_text(json.dumps(kb.build_kb(posts, news), ensure_ascii=False))

    abstracts = load_abstracts()
    (OUT / "index.html").write_text(theme.layout("Yawar Hussain", "", home_page(posts, news, abstracts), base=""))
    for a in abstracts:
        page_dir = OUT / "research" / a["slug"]
        page_dir.mkdir(parents=True, exist_ok=True)
        (page_dir / "index.html").write_text(
            theme.layout(a["title"], "", abstract_page(a), base="../../", description=a["summary"] or None)
        )
    (OUT / "works/index.html").write_text(theme.layout("Works", "works/", works_page(), base="../"))
    (OUT / "fieldwork/index.html").write_text(theme.layout("Fieldwork", "fieldwork/", fieldwork_page(), base="../"))
    (OUT / "publications/index.html").write_text(theme.layout("Publications", "publications/", publications_page(), base="../"))
    (OUT / "blog/index.html").write_text(theme.layout("Blog", "blog/", blog_index_page(posts), base="../"))
    (OUT / "news/index.html").write_text(theme.layout("News", "news/", news_index_page(news), base="../"))

    for n in news:
        page_dir = OUT / "news" / n["slug"]
        page_dir.mkdir(parents=True, exist_ok=True)
        (page_dir / "index.html").write_text(
            theme.layout(n["title"], "news/", news_item_page(n), base="../../", description=n["summary"] or None)
        )

    for p in posts:
        page_dir = OUT / "blog" / p["slug"]
        page_dir.mkdir(parents=True, exist_ok=True)
        (page_dir / "index.html").write_text(
            theme.layout(p["title"], "blog/", post_page(p), base="../../", description=p["summary"] or None)
        )

    print(f"built {len(posts)} post(s) -> {OUT}")
    print(f"graphical abstracts: {len(abstracts)} found in {ABSTRACTS_DIR}")
    for a in abstracts:  # one line per paper, so a missing cover is easy to spot
        state = "OK" if a["cover"] and (OUT / a["cover"]).exists() else "MISSING (copy abstract_fig into this folder)"
        print(f"  {a['slug']}: cover {a['cover'] or '(none)'} -> {state}")


if __name__ == "__main__":
    build()
