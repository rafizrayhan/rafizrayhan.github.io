"""Build the portfolio site.

    python build.py

Reads data/projects.json and content/<slug>.md, and writes index.html and
projects/<slug>/index.html. To add a project:
  - a short entry: add it to "projects" in data/projects.json
  - a full story: also write content/<slug>.md (copy an existing one) and give the
    entry "slug" and "featured" (the order on the home page; leave it out to list the
    story only in its section). Put its images in assets/img/<folder>/.
"""
import json, re, html
from pathlib import Path
import markdown
from PIL import Image

ROOT = Path(__file__).parent
SITE_URL = "https://rafizrayhan.github.io"
NAME = "Rafiz Rayhan"
DATA = json.loads((ROOT / "data/projects.json").read_text(encoding="utf-8"))
SECTIONS = {s["id"]: s for s in DATA["sections"]}
esc = lambda s: html.escape(s, quote=True)


def read_article(slug):
    raw = (ROOT / "content" / f"{slug}.md").read_text(encoding="utf-8")
    _, head, body = raw.split("---", 2)
    meta, links = {}, []
    for line in head.strip().splitlines():
        k, v = line.split(":", 1)
        if k.strip() == "links":
            label, url = v.strip().split("|", 1); links.append((label.strip(), url.strip()))
        else:
            meta[k.strip()] = v.strip()
    meta["links"] = links
    meta["html"] = to_html(body)
    return meta


def to_html(md, prefix="../../"):
    out = markdown.markdown(md, extensions=["tables", "sane_lists"])
    def fig(src, alt):
        alt = html.unescape(alt)
        w, h = Image.open(ROOT / "assets/img" / src).size
        cls = ' class="narrow portrait"' if h > w * 1.1 else ' class="narrow square"' if h > w * 0.9 else ' class="narrow"' if w < 900 else ""
        return (f'<figure{cls}><img src="{prefix}assets/img/{src}" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy">'
                f"<figcaption>{esc(alt)}</figcaption></figure>")
    out = re.sub(r'<p><img alt="([^"]*)" src="([^"]*)" ?/?></p>', lambda m: fig(m.group(2), m.group(1)), out)
    out = out.replace("<table>", '<div class="table-wrap" tabindex="0" role="region" aria-label="Table"><table>').replace("</table>", "</table></div>")
    return out


def page(title, desc, body, prefix, image=None, path="", current=None):
    image = image or "cover.jpg"
    og = f'<meta property="og:image" content="{SITE_URL}/assets/img/{image}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="627">' if image == "cover.jpg" else f'<meta property="og:image" content="{SITE_URL}/assets/img/{image}">'
    nav = "".join(f'<a href="{prefix}{k}/index.html"{' aria-current="page"' if current == k else ""}>{v}</a>'
                  for k, v in [("projects", "Projects"), ("writing", "Writing"), ("about", "About")])
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#0B1E17">
<title>{esc(title)}</title>
<meta name="claude:search" content="A football analytics portfolio: projects grouped by section, each written up as a short illustrated story with charts. Bottle green and red design with condensed headlines. Personal portfolio website.">
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE_URL}/{path}">
{og}
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%23006A4E'/%3E%3Ccircle cx='15' cy='16' r='9' fill='%23E23B46'/%3E%3C/svg%3E">
<link rel="preload" href="{prefix}assets/fonts/big-shoulders-display-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{prefix}assets/css/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
<a class="brand" href="{prefix}index.html"><i aria-hidden="true"></i>Home</a>
<nav aria-label="Main">{nav}</nav>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">
<span>{NAME} · football analytics</span>
<span><a href="https://www.linkedin.com/in/rafiz-rayhan">LinkedIn</a> &nbsp; <a href="https://github.com/rafizrayhan">GitHub</a> &nbsp; <a href="https://medium.com/@rafiz.hridoy">Medium</a> &nbsp; <a href="mailto:rafiz.hridoy@gmail.com">Email</a></span>
</div></footer>
<script src="{prefix}assets/js/zoom.js" defer></script>
</body>
</html>
"""


def build():
    projects = DATA["projects"]
    stories = {p["slug"]: read_article(p["slug"]) for p in projects if p.get("slug")}
    featured = sorted([p for p in projects if p.get("featured")], key=lambda p: p["featured"])
    order = [p["slug"] for p in featured] + [p["slug"] for p in projects if p.get("slug") and not p.get("featured")]

    # project pages
    for i, slug in enumerate(order):
        a = stories[slug]; p = next(x for x in projects if x.get("slug") == slug)
        sec = SECTIONS[a["section"]]
        nxt = stories[order[(i + 1) % len(order)]]; nxt_slug = order[(i + 1) % len(order)]
        btns = "".join(f'<a class="btn{" ghost" if j else ""}" href="{esc(u)}">{esc(l)}</a>' for j, (l, u) in enumerate(a["links"]))
        body = f"""<header class="art-head"><div class="wrap">
<p class="crumb"><a href="../index.html#{sec['id']}">{esc(sec['name'])}</a></p>
<h1>{esc(a['title'])}</h1>
<p class="standfirst">{esc(a['short'])}</p>
<dl class="facts"><dt>Data</dt><dd>{esc(a['data'])}</dd><dt>Built with</dt><dd>{esc(a['tools'])}</dd></dl>
<div class="actions">{btns}</div>
</div></header>
<article class="body">
{a['html']}
</article>
<nav class="next" aria-label="Next project"><div class="wrap"><span>Next project</span><a href="../{nxt_slug}/index.html">{esc(nxt['title'])}</a></div></nav>"""
        out = ROOT / "projects" / slug / "index.html"; out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(f"{a['title']} | {NAME}", a["short"], body, "../../", a.get("thumb") or a.get("image"), f"projects/{slug}/", "projects"), encoding="utf-8")

    # home: featured
    feat = []
    for p in featured:
        a = stories[p["slug"]]; url = f"projects/{p['slug']}/index.html"
        feat.append(f"""<article>
<a class="media{' chart' if not a.get('thumb') and a['image'].endswith('.png') else ''}" href="{url}" tabindex="-1" aria-hidden="true"><img src="assets/img/{a.get('thumb') or a['image']}" alt="" loading="lazy"></a>
<div><span class="sec">{esc(SECTIONS[a['section']]['name'])}</span>
<h3><a href="{url}">{esc(a['title'])}</a></h3>
<p>{esc(a['card'])}</p>
<a class="more" href="{url}">Read the story</a></div>
</article>""")

    # home: every project by section
    blocks = []
    for s in DATA["sections"]:
        items = [p for p in projects if p["section"] == s["id"]]
        if not items: continue
        lis = []
        for p in items:
            if p.get("slug"):
                a = stories[p["slug"]]
                links = [("Read the story", f"{p['slug']}/index.html")] + [(l if "GitHub" not in l else "Code", u) for l, u in a["links"]]
                lis.append(f'<li class="has-story"><strong>{esc(p["title"])}</strong><p>{esc(a["card"])}</p><span class="links">'
                           + "".join(f'<a href="{esc(u)}">{esc(l)}</a>' for l, u in links) + "</span></li>")
            else:
                lis.append(f'<li><strong>{esc(p["title"])}</strong><p>{esc(p["summary"])}</p><span class="links">'
                           + "".join(f'<a href="{esc(u)}">{esc(l)}</a>' for l, u in p["links"]) + "</span></li>")
        ul = f'<ul class="rows">{"".join(lis)}</ul>'
        if s["id"] == "archive":
            ul = f'<details class="archive"><summary>Show all {len(items)} early projects</summary>{ul}</details>'
        blocks.append(f"""<section class="sec-block" id="{s['id']}" data-sec="{s['id']}">
<div><h3>{esc(s['name'])}</h3><p class="about">{esc(s['blurb'])}</p></div>
{ul}
</section>""")
    chips = '<button type="button" aria-pressed="true" data-f="all">All</button>' + "".join(
        f'<button type="button" aria-pressed="false" data-f="{s["id"]}">{esc(s["name"])}</button>' for s in DATA["sections"])
    writing = "".join(f'<li><a href="{esc(w["url"])}">{esc(w["title"])}</a><span>{esc(w["where"])}</span></li>' for w in DATA["writing"])
    n_all = len(projects)

    about_html = """<p>I'm a football analyst from Bangladesh. I build my projects from free, public data, mostly StatsBomb event data, FBref and FotMob, and write them up so they make sense to people who don't work with data every day.</p>
<p>Before football analytics, I spent four years in commercial roles at Japan Tobacco International and British American Tobacco.</p>
<p>The best way to reach me is by <a href="mailto:rafiz.hridoy@gmail.com">email</a> or on <a href="https://www.linkedin.com/in/rafiz-rayhan">LinkedIn</a>.</p>"""

    def head(title, lede):
        return f'<section class="page-head"><div class="wrap"><h1>{title}</h1><p>{lede}</p></div></section>'

    # home
    body = f"""<section class="hero"><div class="hero-disc" aria-hidden="true"></div><div class="wrap">
<h1>I ask questions about football and answer them with data.</h1>
<p>I'm Rafiz Rayhan, a football analyst studying for an MSc in Data Analytics in Football. Every project here starts with a question a coach, scout or fan might ask, and ends with an answer anyone can follow.</p>
<div class="contact"><a class="btn" href="projects/index.html">See all {n_all} projects</a><a class="btn ghost" href="https://www.linkedin.com/in/rafiz-rayhan">LinkedIn</a><a class="btn ghost" href="https://github.com/rafizrayhan">GitHub</a><a class="btn ghost" href="mailto:rafiz.hridoy@gmail.com">Email</a></div>
</div></section>

<section class="block" id="start"><div class="wrap">
<h2 class="head">Start here</h2>
<p class="lede">Six projects, each written up as a short story with the charts that tell it.</p>
<div class="feat">{''.join(feat)}</div>
<p class="all-link"><a class="btn" href="projects/index.html">Browse every project</a></p>
</div></section>"""
    (ROOT / "index.html").write_text(page(f"{NAME} | Football analytics", "Football analytics projects by Rafiz Rayhan: opposition reports, scouting tools, models and stories, written for anyone to follow.", body, "", None, "", None), encoding="utf-8")

    # projects page
    body = head("Projects", f"All {n_all} projects, grouped by the kind of question they answer. Every one is written up as a short story.") + f"""
<section class="block"><div class="wrap">
<div class="chips" role="group" aria-label="Show projects by section">{chips}</div>
<p class="count" aria-live="polite" id="count">Showing all {n_all} projects</p>
{''.join(blocks)}
</div></section>
<script>
(function(){{
  var btns=[].slice.call(document.querySelectorAll('.chips button')), secs=[].slice.call(document.querySelectorAll('.sec-block')), count=document.getElementById('count');
  function apply(f, push){{
    if(!btns.some(function(b){{return b.dataset.f===f}})) f='all';
    btns.forEach(function(x){{x.setAttribute('aria-pressed',x.dataset.f===f?'true':'false')}});
    var n=0, first=true;
    secs.forEach(function(s){{var show=f==='all'||s.dataset.sec===f; s.hidden=!show; s.classList.toggle('first',show&&first); if(show){{first=false; n+=s.querySelectorAll('.rows li').length;}}}});
    if(f==='archive'){{var d=document.querySelector('details.archive'); if(d) d.open=true;}}
    count.textContent = f==='all' ? 'Showing all '+n+' projects' : 'Showing '+n+' project'+(n===1?'':'s')+' in '+btns.filter(function(b){{return b.dataset.f===f}})[0].textContent;
    if(push){{ try{{history.replaceState(null,'',f==='all'?location.pathname:'#'+f)}}catch(e){{}} }}
  }}
  btns.forEach(function(b){{b.addEventListener('click',function(){{apply(b.dataset.f,true)}})}});
  window.addEventListener('hashchange',function(){{apply(location.hash.slice(1),false)}});
  apply(location.hash.slice(1),false);
}})();
</script>"""
    out = ROOT / "projects" / "index.html"
    out.write_text(page(f"Projects | {NAME}", f"All {n_all} football analytics projects by Rafiz Rayhan, grouped by section.", body, "../", None, "projects/", "projects"), encoding="utf-8")

    # writing page
    body = head("Writing", "Longer pieces for general readers.") + f"""
<section class="block"><div class="wrap narrow">
<ul class="writing">{writing}</ul>
<p><a class="more" href="https://medium.com/@rafiz.hridoy">All articles on Medium</a></p>
</div></section>"""
    (ROOT / "writing").mkdir(exist_ok=True)
    (ROOT / "writing" / "index.html").write_text(page(f"Writing | {NAME}", "Articles on football and data by Rafiz Rayhan.", body, "../", None, "writing/", "writing"), encoding="utf-8")

    # about page
    body = head("About", "Football analyst from Bangladesh.") + f"""
<section class="block"><div class="wrap narrow about-text">
{about_html}
</div></section>"""
    (ROOT / "about").mkdir(exist_ok=True)
    (ROOT / "about" / "index.html").write_text(page(f"About | {NAME}", "About Rafiz Rayhan, football analyst.", body, "../", None, "about/", "about"), encoding="utf-8")
    (ROOT / "404.html").write_text(page(f"Page not found | {NAME}", "Page not found", '<section class="block"><div class="wrap"><h2 class="head">This page doesn\'t exist</h2><p class="lede">The link may be old. <a href="/projects/index.html">See every project</a> or go to the <a href="/index.html">home page</a>.</p></div></section>', "/"), encoding="utf-8")
    print(f"built: home, {len(order)} stories, {n_all} projects")


if __name__ == "__main__":
    build()
