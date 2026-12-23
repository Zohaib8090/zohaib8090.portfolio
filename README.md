# Zohaib Baig: portfolio

A 3D website with a case study for each public project. https://zohaib8090.duckdns.org

It is a **static site**: no server code and no database. Everything that gets published is in `site/`.

## Change something

Project texts are in `projects.py`, the design is in `template.html`. Then:

    python3 build.py

This rewrites `site/index.html`. Commit and push; the host publishes it.

## Hosting on Render

New > Static Site > this repository. Build command: empty. Publish directory: `site`.

Then Settings > Custom Domains > add `zohaib8090.duckdns.org`, and set that name's IP on duckdns.org to `216.24.57.1`.

Three.js and the fonts load from public CDNs. Screenshots come from the projects' own repositories.

## License

Copyright (c) 2026 Zohaib Baig. Released under the [MIT No-AI License](LICENSE): the MIT terms plus one restriction.
You may use, copy, change and share this project, but you may not train AI models on it or feed its code to AI tools.
Because of that restriction it is not the standard MIT License and not open source by the usual definition.
