# Choudhary International Enterprises website (redesign)

HTML + CSS + vanilla JS, GSAP/ScrollTrigger from cdnjs. 27 pages: the 20 requested page types, with product pages generated per product.

## Run locally (serve from the site root; paths are root-absolute)
    cd choudhary-site && python3 -m http.server 8000     # http://localhost:8000

## Edit content
- Page copy and layout: `build.py`, then run `python3 build.py` (regenerates every page, sitemap.xml and robots.txt).
- Data: `data/*.json` (company, navigation, products, collections, applications, process, gallery, faq, seo). Header, footer, product cards, gallery, FAQ and process steps render from JSON at runtime. Page titles and descriptions come from `seo.json`.
- Photos: a striped box with a label means "photograph to be added". Put the image in `assets/images/` and set its path in process.json, applications.json or build.py.

## Before launch
- `data/company.json`: replace demo `companyEmail` / `inquiryEmail`, `phone`, `siteUrl` (and www.example.com in build output: rebuild after changing siteUrl).
- Send one test enquiry from the live domain and click FormSubmit's activation email.
- FormSubmit's AJAX endpoint has no CAPTCHA, so a hidden honeypot field is used.
- Items marked "To be confirmed" (process steps, materials, customisation options, MOQ, export terms, founding story) need client approval.
- Address wording: the catalogue reads "voo Kumbha"; the site says "Village Kumbha".
