# zoragrowth.com

Static site for Zora Growth. No build step on Vercel: the HTML files are committed.

- Edit pages and copy in `scripts/build.py`, then run `python3 scripts/build.py` to regenerate every page, plus `sitemap.xml`.
- Styles: `assets/site.css`. Animations (GSAP, ScrollTrigger, Lenis, self-hosted in `assets/vendor`): `assets/site.js`.
- Photos: `img/` (Unsplash, free licence).
- Clean URLs via `vercel.json`.
