# Padmavati Enterprise website

One-page static site for Padmavati Enterprise, a design and print house in Naranpura, Ahmedabad that works only for healthcare (since 1977).

## Files

| What | Where |
|---|---|
| The page | `index.html` |
| Photo credits page | `credits.html` |
| Design kit (CSS/JS, from the taste skill) | `assets/system.css`, `assets/system.js`, `assets/layout/`, `assets/motion/`, `assets/moments/`, `assets/ui/` |
| Client work mockups | `assets/img/work/` |
| Testimonial portraits | `assets/img/people/` |
| Logos and favicon | `assets/img/logo.png`, `assets/img/logo-white.png`, `favicon.png` |
| Product facts for future design work | `PRODUCT.md` |

## Editing content

- Phone, WhatsApp and address appear in `index.html`; search for `919426338720` and `Patrakar Colony` to change them everywhere.
- The quote form opens WhatsApp with the visitor's answers pre-filled (the small script at the end of `index.html`). Nothing is stored on a server.
- To add a work sample: put a ~1600px-wide JPEG in `assets/img/work/` and add an `<li class="mo-ph__ch">` in the `#work` section (3 to 5 chapters).

## Preview locally

```
npx http-server . -p 3000
```

Then open http://localhost:3000.

## Deploy

Plain static files: no build step. On Vercel set the framework preset to **Other** with no build command and the output directory as the project root.

## License

MIT, see `LICENSE`.
