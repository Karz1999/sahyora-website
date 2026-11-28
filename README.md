# Sahyora website

Plain HTML, CSS and JS with no build step. The GitHub Pages workflow deploys the site when changes are pushed to `main`. The site is hosted at `https://sahyoraworks.com/` through GitHub Pages.

| File | What it is |
|---|---|
| `index.html` | The live site (mustard theme, deep green header) |
| `css/style.css` | All design. Mustard colours are in `[data-theme="mustard"]` and green in `[data-theme="green"]` at the top. Visitors switch with the toggle at the bottom right, and their choice is remembered. Mustard is the default (line 2 of `index.html`) |
| `assets/img/services/` | The 10 service card illustrations (SVG). Replace any of them with a real photo of the same name if you like |
| `js/main.js` | anime.js animations, the enquiry list and the WhatsApp form. The WhatsApp number is in `CONFIG` at the top |
| `_v1/` | The first version, kept for reference. Excluded from the GitHub Pages deployment |

## GitHub Pages and custom domain

The workflow in `.github/workflows/pages.yml` publishes the site to GitHub Pages. `CNAME` configures `sahyoraworks.com` as the custom domain. The domain's apex A records and `www` CNAME should point to GitHub Pages; enable HTTPS in **Settings → Pages** after the certificate is ready.

## After launch (SEO)
1. Add the site to Google Search Console and submit `https://sahyoraworks.com/sitemap.xml`.
2. On your Google Business Profile, use exactly this address and phone (it must match the site):
   Stadium Road, Near Sarathi Coffee Curing, Dantaramakki, Chikkamagaluru, Karnataka 577102 · +91 88678 27244
3. Put the website link on LinkedIn, Instagram, Facebook and WhatsApp Business.
4. Add real project photos and client work as you get them. Real case studies are the biggest SEO and trust win.
