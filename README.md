# zoragrowth.com

Static site for Zora Growth. No build step on Vercel: the generated HTML is committed.

- Copy and data: `scripts/content.py`. Layout: `scripts/build.py`. Run `python3 scripts/build.py` to regenerate every page and `sitemap.xml`.
- Styles: `assets/site.css`. Motion (GSAP, ScrollTrigger, Lenis, self-hosted in `assets/vendor`): `assets/site.js`.
- The homepage's travelling pin follows `.slot[data-stop]` elements in order.
