import sys, urllib.parse, html
root = sys.argv[1]
idx = open(root + '/index.html', encoding='utf-8').read()
rootcss = idx[idx.index(':root {'):idx.index('</style>')]
ARROW = '<svg class="m-arrow" viewBox="0 0 12 12" aria-hidden="true"><path class="m-arrow__stem" d="M1 6h8"/><path class="m-arrow__head" d="M4.5 2.5 8 6l-3.5 3.5"/></svg>'
def wa(t): return 'https://wa.me/919426338720?text=' + urllib.parse.quote(t)
REV = {
 'kaushik': ('dr-kaushik-shah', 'Dr. Kaushik Shah', 'AIMS Hospital, Mandvi', 'Professional and timely delivery of well designed patient files and the other things our hospital needs.'),
 'nitesh': ('dr-nitesh-patel', 'Dr. Nitesh Patel', 'Samarpan Hospital, Ahmedabad', 'Multiple design options, from minimal to detailed, for every purpose we asked about.'),
 'amit': ('dr-amit-gupta', 'Dr. Amit Gupta', 'Usmanpura Imaging Center', 'One place for our printing, design and stationery, from the centre&rsquo;s forms to its brochures.'),
}
PAGES = [
 dict(slug='clinic-branding', nav='Clinic branding',
  title='Clinic logo design and branding in Ahmedabad | Padmavati Enterprise',
  desc='Logo design, visiting cards, letterheads, inauguration cards and gifts for new clinics and hospitals, designed and printed in Naranpura, Ahmedabad since 1977.',
  h1='Logos and branding for new clinics and hospitals',
  lead='A logo, visiting cards, letterhead and opening cards for your practice, designed in our Naranpura studio and printed with the rest of your stationery.',
  wa='Hello Padmavati Enterprise, I would like a quote for clinic branding (logo, visiting cards, letterhead).',
  hero=('devam-logo.jpg',815,640,'The Devam Hospital logo, a blue lung inside a green shield, pressed into textured white paper'),
  h2='What we design for a new practice',
  sub='Everything carries one logo, so the board, the cards and the files look like one hospital.',
  items=[('Logo design','Drawn for your speciality, then used on every pad, file and card we print for you.'),
         ('Visiting cards','For doctors, reception and the lab, single or double-sided.'),
         ('Letterhead A4','Your logo, degrees and address on the sheet you send reports and letters on.'),
         ('Inauguration and invitation cards','For the opening day, with a route map to the new clinic inside.'),
         ('Wrist bands','Patient wrist bands printed with the hospital name.'),
         ('Openings and gifts','New-born baby kits, non-woven bags, linen, printed pen drives and CD covers.')],
  dev=('shreyan-inauguration-card.jpg',1600,1067,'Inauguration card for Shreyan ENT Hospital with a red ribbon on the cover and a route map inside'),
  rev='nitesh'),
 dict(slug='prescription-pads', nav='Prescription pads',
  title='Prescription pad and letterpad printing in Ahmedabad | Padmavati Enterprise',
  desc='Prescription pads, letterpads, letterheads and envelopes for doctors, with your degrees, timings and clinic address, designed and printed in Ahmedabad since 1977.',
  h1='Prescription pads and letterpads for doctors',
  lead='Your degrees, timings and clinic address, laid out to write on and printed in Ahmedabad since 1977.',
  wa='Hello Padmavati Enterprise, I would like a quote for prescription pads and letterpads.',
  hero=('padmavati-letterpad.jpg',802,953,'A folded letterpad with the Padmavati Enterprise logo, a name, a number and a QR code'),
  h2='The pads and paper a clinic writes on',
  sub='Send a photo of your old pad and we set the new one up the same way, or better.',
  items=[('Prescription pads','Name, degrees, timings and the Rx space set where your pen goes.'),
         ('Letterpads','For referrals, certificates and notes, with your logo at the head.'),
         ('Letterhead A4','For reports and letters, matched to your pads.'),
         ('Envelopes','Printed with the clinic name and address, in the sizes your reports need.')],
  dev=('shreyan-stationery.jpg',1600,1065,'Letterhead and two visiting cards designed for Shreyan ENT Hospital, with a pencil and a binder clip'),
  rev='kaushik'),
 dict(slug='hospital-files-nabh-forms', nav='Files and NABH forms',
  title='Patient files, NABH forms and hospital registers printing | Padmavati Enterprise',
  desc='OPD and IPD files, NABH forms, consent forms, indoor documents, registers, X-ray covers and ID cards for hospitals, printed in Ahmedabad since 1977.',
  h1='Patient files, NABH forms and hospital registers',
  lead='OPD and IPD files, consent forms and indoor documents printed to your hospital&rsquo;s format, by a press that works only for healthcare.',
  wa='Hello Padmavati Enterprise, I would like a quote for patient files and NABH forms.',
  hero=('polyclinic-case-file.jpg',800,640,'Open case file for The HealthCare PolyClinic with its clinic list, a route map and patient details'),
  h2='The documents a hospital runs on',
  sub='We know what NABH documentation asks for, so you don&rsquo;t have to explain what a consent form or an indoor case file needs.',
  items=[('Doctor and patient files','OPD and IPD files in paper or plastic, printed with your hospital name.'),
         ('NABH forms and documents','Consent forms, indoor documents and the forms your audit asks for.'),
         ('Hospital registers','Registers printed and bound to the columns your hospital keeps.'),
         ('X-ray and report covers','Covers and folders that carry the scan and your centre&rsquo;s name.'),
         ('ID cards, tags and labels','For staff, patients, samples and stock.')],
  dev=('nidaan-file-folder.jpg',1600,1067,'Report folder for Nidaan Radiology and Imaging Centre, its back listing scans and its front showing imaging machines'),
  rev='kaushik'),
 dict(slug='brochures', nav='Brochures',
  title='Hospital brochure and booklet printing in Ahmedabad | Padmavati Enterprise',
  desc='One-fold, tri-fold and four-fold brochures, flyers, booklets and magazines for hospitals and clinics, designed and printed in Ahmedabad since 1977.',
  h1='Brochures and booklets for hospitals and clinics',
  lead='Services, packages and patient advice, from a single fold to eight sides, designed and printed in Ahmedabad.',
  wa='Hello Padmavati Enterprise, I would like a quote for brochures.',
  hero=('sanjay-shah-trifold.jpg',1600,1067,'Tri-fold brochure for Gynaecare Women&rsquo;s Hospital with Dr. Sanjay Shah&rsquo;s name on the cover'),
  h2='Folds, flyers and booklets we print',
  sub='We write the layout around what patients ask at the front desk: the services, the doctors and the way to the hospital.',
  items=[('One-fold brochures','Two or four sides, for a service or a health package.'),
         ('Tri-fold brochures','Six sides, the usual size for a hospital&rsquo;s services and doctors.'),
         ('Four-fold brochures','Eight sides, for a full list of departments.'),
         ('Flyers','Single or double-sided, for camps, openings and new services.'),
         ('Booklets and magazines','Patient advice books and hospital magazines.')],
  dev=('gynaecare-booklet.jpg',790,640,'Open booklet for Gynaecare Women&rsquo;s Hospital with a route map and a green cover'),
  rev='amit'),
]
def page(p):
    others = [o for o in PAGES if o is not p]
    W = wa(p['wa'])
    rows = '\n'.join(f'          <li><span class="rows__name">{n}</span><p>{d}</p></li>' for n, d in p['items'])
    img, rn, role, q = REV[p['rev']]
    hf, hw, hh, ha = p['hero']; df, dw, dh, da = p['dev']
    other_rows = '\n'.join(f'            <li><a class="rows__name link" href="{o["slug"]}.html">{o["h1"]}</a></li>' for o in others)
    url = f'https://padmavatienterprise.com/{p["slug"]}'
    return f'''<!doctype html>
<html lang="en" data-type="service" data-radius="soft" data-buttons="arrow" data-motion>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{p['title']}</title>
<meta name="description" content="{p['desc']}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{p['h1']}">
<meta property="og:description" content="{p['desc']}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://padmavatienterprise.com/assets/img/work/{hf}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.png" type="image/png">
<meta name="theme-color" content="#f7f8f6">
<meta name="site-kind" content="other">
<meta name="page-type" content="service">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400..700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/system.css">
<link rel="stylesheet" href="assets/ui/cards.css">
<link rel="stylesheet" href="assets/motion/motion.css">
<link rel="stylesheet" href="assets/layout/layout.css">
<style>
{rootcss}</style>
<script>document.documentElement.classList.add('m-enter');setTimeout(()=>document.documentElement.classList.add('m-enter-done'),700)</script>
<script>document.documentElement.classList.add('mo-js');setTimeout(()=>document.documentElement.classList.add('mo-safe'),2500)</script>
<link rel="modulepreload" href="assets/moments/moments.js">
<link rel="modulepreload" href="assets/moments/lib.js">
<link rel="modulepreload" href="assets/moments/picture-develops/moment.js">
<style>
  .nav__logo img {{ height: 40px; }}
  .footer .nav__logo img {{ height: 56px; }}
  @media (max-width: 639px) {{ .nav__logo img {{ height: 32px; }} }}
  main > section.section:not(.hero), footer.closing {{ height: auto; min-height: 0; }}
  main > section.section > .wrap {{ height: auto; }}
  .rows .rows__name {{ font-size: 1.2rem; font-weight: 600; }}
  .rows a.rows__name {{ color: inherit; }}
  @media (max-width: 639px) {{ footer.closing {{ padding-bottom: calc(96px + env(safe-area-inset-bottom, 0px)); }} }}
  .hero--split .hero__media > img {{ object-fit: cover; }}
  .develop {{ margin: 0; border-radius: var(--r-lg); overflow: hidden; height: min(560px, var(--ly-fit, 560px)); background: var(--p-surface); }}
  .develop > img {{ display: block; width: 100%; height: 100%; object-fit: cover; }}
  @media (max-width: 1023px) {{ .develop {{ height: auto; aspect-ratio: 4 / 3; margin-top: var(--s-7); }} }}
  .quote--face {{ display: grid; grid-template-columns: minmax(0, 1fr) 120px; gap: var(--s-5); align-items: start; }}
  .quote__face {{ grid-column: 2; grid-row: 1; width: 120px; height: 150px; object-fit: cover; border-radius: var(--r-md); }}
  @media (max-width: 639px) {{ .quote--face {{ grid-template-columns: minmax(0, 1fr) 88px; gap: var(--s-4); }} .quote__face {{ width: 88px; height: 110px; }} }}
</style>
</head>
<body>
<!-- type: service. A product page of the Padmavati site: split hero (the client's own printed work), the product list
     beside a photograph that develops like a print (picture-develops), one doctor's review and the other product pages. -->

<header class="nav nav--centre">
  <div class="wrap nav__bar">
    <a class="skip-link" href="#top">Skip to content</a>
    <a class="nav__logo" href="index.html"><img src="assets/img/logo.png" alt="Padmavati Enterprise home" width="958" height="335"></a>
    <nav class="nav__links" aria-label="Main">
      <div class="nav__item"><a class="nav__link" href="index.html#products">Products</a></div>
      <div class="nav__item"><a class="nav__link" href="index.html#work">Work</a></div>
      <div class="nav__item"><a class="nav__link" href="index.html#process">Process</a></div>
      <div class="nav__item"><a class="nav__link" href="index.html#reviews">Reviews</a></div>
      <div class="nav__item"><a class="nav__link" href="index.html#quote">Quote</a></div>
    </nav>
    <div class="nav__actions">
      <a class="btn btn--primary" href="{W}" target="_blank" rel="noopener">Get a quote on WhatsApp</a>
    </div>
    <button class="nav__toggle" type="button" aria-expanded="false" aria-label="Menu">
      <svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M2 5h14M2 13h14" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>
    </button>
  </div>
</header>

<main id="top">
  <section class="hero hero--split" data-enter aria-labelledby="hero-h">
    <div class="wrap"><div class="hero-text grid hero__grid">
      <div class="hero__text span-5">
        <h1 id="hero-h">{p['h1']}</h1>
        <p class="hero__lead">{p['lead']}</p>
        <div class="btn-row">
          <a class="btn btn--primary" href="{W}" target="_blank" rel="noopener">Get a quote on WhatsApp{ARROW}</a>
          <a class="btn btn--secondary" href="#list">See what we print</a>
        </div>
        <p class="hero__proof">Over 2,000 doctors and hospitals served from Naranpura, Ahmedabad.</p>
      </div>
      <div class="hero__media span-6 start-7">
        <img src="assets/img/work/{hf}" alt="{ha}" width="{hw}" height="{hh}" fetchpriority="high" data-source="client">
      </div>
    </div></div>
  </section>

  <section class="section" id="list" aria-labelledby="list-h">
    <div class="wrap">
      <div class="grid grid--top">
        <div class="span-5 stack-6">
          <div class="section-head">
            <h2 id="list-h">{p['h2']}</h2>
            <p>{p['sub']}</p>
          </div>
          <ul class="rows">
{rows}
          </ul>
        </div>
        <figure class="develop span-6 start-7" data-moment="picture-develops"><img src="assets/img/work/{df}" alt="{da}" width="{dw}" height="{dh}" loading="lazy" decoding="async" data-source="client"></figure>
      </div>
    </div>
  </section>

  <section class="section" id="more" aria-labelledby="more-h">
    <div class="wrap">
      <div class="grid grid--top">
        <div class="span-5 stack-6">
          <div class="section-head">
            <h2 id="more-h">Other printing for clinics and hospitals</h2>
            <p>Order your branding, pads, files and brochures in one place, so they all match.</p>
          </div>
          <ul class="rows">
{other_rows}
          </ul>
        </div>
        <div class="span-6 start-7">
          <figure class="quote quote--face">
            <img class="quote__face" src="assets/img/people/{img}.jpg" alt="{rn}" width="120" height="150" loading="lazy" data-source="client">
            <div class="stack-4"><blockquote>{q}</blockquote>
            <div class="person"><span><span class="person__name">{rn}</span><span class="person__role">{role}</span></span></div></div>
          </figure>
        </div>
      </div>
    </div>
  </section>
</main>

<footer class="footer closing footer--dark ground-inverse" id="contact" aria-labelledby="close-h">
  <div class="wrap">
    <div class="closing__cta">
      <div class="section-head--split">
        <div><h2 id="close-h">Send us your details on WhatsApp</h2><p class="t-lead">A rough phone photo of an old print is enough to start. +91 94 2633 8720.</p></div>
        <a class="btn btn--primary" href="{W}" target="_blank" rel="noopener">Get a quote on WhatsApp{ARROW}</a>
      </div>
    </div>
    <div class="closing__links">
      <div class="grid">
        <div class="span-4 stack-4">
          <a class="nav__logo" href="index.html"><img src="assets/img/logo-white.png" alt="Padmavati Enterprise home" width="300" height="105"></a>
          <p class="footer__lede">Design and print for healthcare, since 1977.</p>
        </div>
        <div class="span-2 footer__col"><h3>Products</h3><ul><li><a href="clinic-branding.html">Clinic branding</a></li><li><a href="prescription-pads.html">Prescription pads</a></li><li><a href="hospital-files-nabh-forms.html">Files and NABH forms</a></li><li><a href="brochures.html">Brochures</a></li></ul></div>
        <div class="span-2 footer__col"><h3>Work</h3><ul><li><a href="index.html#work">Recent work</a></li><li><a href="index.html#reviews">Reviews</a></li></ul></div>
        <div class="span-2 footer__col"><h3>Process</h3><ul><li><a href="index.html#process">How orders work</a></li><li><a href="index.html#quote">Quote form</a></li></ul></div>
        <div class="span-2 footer__col"><h3>Contact</h3><ul><li><a href="tel:+919426338720">Call us</a></li><li><a href="mailto:sarthaktradingco@gmail.com">Email us</a></li></ul></div>
      </div>
      <div class="footer__legal">
        <span>&copy; 2026 Padmavati Enterprise</span>
        <div class="socials"></div>
        <span>7/38 Patrakar Colony, Vijaynagar, Naranpura, Ahmedabad 380013</span>
      </div>
    </div>
  </div>
</footer>

<nav class="actionbar" aria-label="Quick actions">
  <a class="btn btn--primary" href="{W}" target="_blank" rel="noopener">Get a quote on WhatsApp</a>
</nav>

<script type="module" src="assets/system.js"></script>
<script type="module" src="assets/motion/motion.js"></script>
<script type="module" src="assets/layout/layout.js"></script>
</body>
</html>
'''
for p in PAGES:
    open(f"{root}/{p['slug']}.html", 'w', encoding='utf-8', newline='\n').write(page(p))
    print('wrote', p['slug'])
