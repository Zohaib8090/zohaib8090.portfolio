#!/usr/bin/env python3
"""Writes index.html from projects.py and template.html. Run: python3 build.py"""
import html, json, pathlib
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
<h3>How it solves it</h3><ul>{steps}</ul><dl><dt>Built with</dt><dd>{e(stack)}</dd><dt>Status</dt><dd>{e(status)}</dd></dl></div>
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
