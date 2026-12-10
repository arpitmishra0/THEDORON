# The Doron website

Company website for **The Doron**: AI solutions, cloud services, automation & robotics, websites, web and mobile apps, and data/server management.

## What's here

| Path | What it is |
|---|---|
| `index.html` | Home page (hero, service tabs, partners, FAQ, contact) |
| `services/*.html` | One page per service, plus `services.css` and `tabs-data.js` |
| `images/` | Favicons and partner screenshots |
| `_build/make_services.py` | Generates the `services/` files; edit content there and re-run |
| `brand/` | Logo kit: SVG logos, PNG exports, logo sheet and concepts, and the scripts that draw them (`brand/_source/`). Not deployed. |

## Run it locally

It is a static site with no build step. Serve the folder and open it in a browser:

```
python -m http.server 8765
```

Then visit http://localhost:8765. (Opening `index.html` directly from disk works, but the service tabs need a server to load `services/tabs-data.js`.)

## Publish

Deployed on **Vercel** from this repository: every push to `main` goes live automatically. `vercel.json` turns on clean URLs (`/services/ai-solutions` instead of `.html`), and `.vercelignore` keeps `_build/` and this README off the live site. No build command and no output directory are needed (Framework preset: Other).

Any other static host also works: GitHub Pages, Netlify or shared hosting.

## Still to replace before launch

- Sample data in the AI assistant demo
- The technology list in the scrolling strip
- The contact form has no backend yet (it opens the visitor's email app)
