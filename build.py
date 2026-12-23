#!/usr/bin/env python3
"""Writes site/index.html, a page per project and the sitemap from projects.py, template.html and project.html. Run: python3 build.py"""
import datetime, html, json, pathlib, shutil, struct
from projects import P, KINDS, FORKS

GH = "https://github.com/Zohaib8090/"
HERE = pathlib.Path(__file__).parent
e = html.escape

sheets, scene, index = [], [], {k: "" for k in KINDS}
for i, (repo, name, kind, shape, shot, tag, problem, who, how, stack, status, live, flow) in enumerate(P):
    label, colour = KINDS[kind]
    slug = "p-" + name.lower().replace(" ", "-")
    links = (f'<a class="btn" href="{live}">Open live</a>' if live else "") + f'<a class="btn ghost" href="{GH}{repo}">View code</a>'
    steps = "".join(f"<li>{e(h)}</li>" for h in how)
    sheets.append(f'''<section class="project" id="{slug}" style="--c:{colour}">
<div class="sheet"><div class="head"><p class="kind">{e(label)}</p><h2>{e(name)}</h2><p class="tag">{e(tag)}</p></div>
<div class="body"><h3>The problem</h3><p>{e(problem)}</p><h3>Who it is for</h3><p>{e(who)}</p>
<h3>How it solves it</h3><ul>{steps}</ul><dl><dt>Built with</dt><dd>{e(stack)}</dd><dt>Status</dt><dd>{e(status)}</dd></dl><p><a href="projects/{slug[2:]}/">{e(name)} on its own page</a></p></div>
<div class="links">{links}<button class="more" type="button" aria-expanded="false">Read case study</button></div></div></section>''')
    index[kind] += f'<a href="#{slug}">{e(name)}</a>'
    scene.append({"n": name, "c": colour, "s": shape, "i": f"img/{shot}.webp" if shot else None, "f": flow, "t": tag})

menu = "".join(f'<div style="--c:{KINDS[k][1]}"><h3>{e(KINDS[k][0])}</h3>{v}</div>' for k, v in index.items())
forks = "".join(f'<li><a href="{GH}{r}">{e(n)}</a> <span>from {e(u)}</span></li>' for r, n, u in FORKS)
SITE = "https://zohaib8090.duckdns.org/"
ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "WebSite", "@id": SITE + "#website", "name": "Zohaib Baig", "alternateName": ["Zohaib Dev", "Zohaib8090"],
     "url": SITE, "inLanguage": "en", "publisher": {"@id": SITE + "#person"}},
    {"@type": "ProfilePage", "@id": SITE + "#page", "url": SITE, "name": "Zohaib Baig (Zohaib Dev): projects and case studies",
     "isPartOf": {"@id": SITE + "#website"}, "mainEntity": {"@id": SITE + "#person"}},
    {"@type": "Person", "@id": SITE + "#person", "name": "Zohaib Baig", "alternateName": ["Zohaib Dev", "Zohaib8090"], "url": SITE,
     "jobTitle": "Software developer", "address": {"@type": "PostalAddress", "addressCountry": "PK"},
     "description": "Solo developer of Zohara OS, KodrixIDE, Android apps and AI connectors.",
     "knowsAbout": ["Linux distributions", "Rust", "Android development", "Kotlin", "Model Context Protocol"],
     "sameAs": ["https://github.com/Zohaib8090", "https://www.linkedin.com/in/zohaib-baig-38618a2b5", "https://www.instagram.com/zo._.baig/"]}]}
page = (HERE / "template.html").read_text(encoding="utf-8")
for k, v in {"LD": json.dumps(ld), "MENU": menu, "SHEETS": "\n".join(sheets), "FORKS": forks, "SCENE": json.dumps(scene), "COUNT": str(len(P))}.items():
    page = page.replace("{{" + k + "}}", v)
(HERE / "site" / "index.html").write_text(page, encoding="utf-8")
print(len(P), "projects,", len(page), "bytes")

# one plain page per project, so each can be found and linked on its own
def webp_size(f):
    b = f.read_bytes()   # these are all lossy WebP
    w, h = struct.unpack("<HH", b[26:30])
    return w & 0x3FFF, h & 0x3FFF

shutil.rmtree(HERE / "site" / "projects", ignore_errors=True)
plain = (HERE / "project.html").read_text(encoding="utf-8")
urls = [SITE]
slug_of = lambda n: n.lower().replace(" ", "-")
for repo, name, kind, shape, shot, tag, problem, who, how, stack, status, live, flow in P:
    label, colour = KINDS[kind]
    slug, url = slug_of(name), f"{SITE}projects/{slug_of(name)}/"
    urls.append(url)
    if shot:
        w, h = webp_size(HERE / "site" / "img" / f"{shot}.webp")
        visual = f'<img class="shot{" tall" if h > w else ""}" src="../../img/{shot}.webp" width="{w}" height="{h}" alt="Screenshot of {e(name)}">'
    else:
        visual = '<ol class="flow">' + "".join(f"<li>{e(f)}</li>" for f in flow) + "</ol>"
    facts = [("Built with", e(stack)), ("Status", e(status))]
    author = {"@type": "Person", "@id": SITE + "#person", "name": "Zohaib Baig", "alternateName": ["Zohaib Dev", "Zohaib8090"], "url": SITE}
    code = {"@type": "SoftwareSourceCode", "name": name, "description": f"{tag}. {problem}", "url": url, "codeRepository": GH + repo, "author": author}
    crumbs = {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Zohaib Baig", "item": SITE},
                                                             {"@type": "ListItem", "position": 2, "name": name, "item": url}]}
    out = plain
    for k, v in {"TITLE": e(f"{name}: {tag} | Zohaib Baig"), "DESC": e(f"{tag}. {problem}"), "URL": url, "COLOUR": colour, "SLUG": slug, "KIND": e(label),
                 "LD": json.dumps({"@context": "https://schema.org", "@graph": [code, crumbs]}).replace("</", "<\\/"),
                 "NAME": e(name), "TAG": e(tag), "VISUAL": visual, "PROBLEM": e(problem), "WHO": e(who), "HOW": "".join(f"<li>{e(x)}</li>" for x in how),
                 "LINKS": (f'<a class="btn" href="{live}">Open live</a>' if live else "") + f'<a class="btn ghost" href="{GH}{repo}">View code</a>',
                 "FACTS": "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in facts), "MORE": e(f"More under {label}"),
                 "RELATED": "".join(f'<a href="../{slug_of(o[1])}/">{e(o[1])}</a>' for o in P if o[2] == kind and o[1] != name)}.items():
        out = out.replace("{{" + k + "}}", v)
    d = HERE / "site" / "projects" / slug
    d.mkdir(parents=True)
    (d / "index.html").write_text(out, encoding="utf-8")
shutil.copy(HERE / "project.css", HERE / "site" / "projects" / "project.css")
today = datetime.date.today().isoformat()
(HERE / "site" / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
print(len(urls) - 1, "project pages")
