# The Doron website

Company website for **The Doron**: AI solutions, cloud services, automation & robotics, websites, web and mobile apps, and data/server management.

## What's here

| Path | What it is |
|---|---|
| `index.html` | Home page (hero, service tabs, partners, FAQ, contact) |
| `services/*.html` | One page per service, plus `services.css` and `tabs-data.js` |
| `images/` | Favicons and partner screenshots |
| `_build/make_services.py` | Generates the `services/` files; edit content there and re-run |

## Run it locally

It is a static site with no build step. Serve the folder and open it in a browser:

```
python -m http.server 8765
```

Then visit http://localhost:8765. (Opening `index.html` directly from disk works, but the service tabs need a server to load `services/tabs-data.js`.)

## Publish

Any static host works: GitHub Pages (Settings → Pages → deploy from the `main` branch, root folder), Netlify or shared hosting.

## Still to replace before launch

- Contact email `hello@thedoron.com` and phone `+91 00000 00000`
- Sample data in the AI assistant demo
- The technology list in the scrolling strip
- The contact form has no backend yet (it opens the visitor's email app)
