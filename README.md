# Zohaib Baig: portfolio

A 3D website with a case study for each public project. https://zohaib8090.duckdns.org

It is a **static site**: no server code and no database. Everything that gets published is in `site/`.

## Change something

Project texts are in `projects.py`, the design is in `template.html` (the 3D page) and `project.html` with `project.css` (one page per project). Then:

    python3 build.py

This rewrites `site/index.html`, `site/projects/` and `site/sitemap.xml`. Commit and push; the host publishes it.

## Hosting on Render

New > Static Site > this repository. Build command: empty. Publish directory: `site`.

Then Settings > Custom Domains > add `zohaib8090.duckdns.org`, and set that name's IP on duckdns.org to `216.24.57.1`.

Three.js and the fonts load from public CDNs. Screenshots come from the projects' own repositories.
