#!/usr/bin/env python3
"""Generates every HTML page from page copy below + data/*.json. Run: python3 build.py"""
import json,os,shutil
D=lambda n:json.load(open(f'data/{n}.json'))
C,SEO,PROD,COL=D('company'),D('seo'),D('products')['products'],D('collections')
U=C['siteUrl']; N=C['name']
# ---------- helpers
def fig(src,alt,ratio='r32',pos='50% 50%',label='Photograph to be added',cls='rvimg'):
    if not src: return f'<div class="fig ph {ratio}"><span>{label}</span></div>'
    return f'<div class="fig {ratio} {cls}" style="--pos:{pos}"><img src="{src}" alt="{alt}" loading="lazy"></div>'
def sec(inner,cls='',tight=False): return f'<section class="sec {cls}{" tight" if tight else ""}"><div class="wrap">{inner}</div></section>'
def shead(eb,h,p='',c=False): return f'<div class="shead rv{" c" if c else ""}"><span class="eyebrow">{eb}</span><h2>{h}</h2>{f"<p>{p}</p>" if p else ""}</div>'
def split(txt,fg,rev=False): return f'<div class="split{" rev" if rev else ""}"><div class="rv">{txt}</div>{fg}</div>'
def feats(items,cols=3):
    return f'<div class="feats rv{" f4" if cols==4 else ""}">'+''.join(f'<div><span class="num">{i+1:02d}</span><h3>{t}</h3><p>{p}</p></div>' for i,(t,p) in enumerate(items))+'</div>'
def tbc(t='To be confirmed by the company'): return f'<span class="tbc">{t}</span>'
def lst(items): return '<ul class="list">'+''.join(f'<li>{i}</li>' for i in items)+'</ul>'
def btns(*b): return '<div class="btns">'+''.join(f'<a class="btn{" ghost" if g else ""}" href="{h}">{l}</a>' for l,h,g in b)+'</div>'
def cta(h='Request an enquiry',p='Tell us the product, quantity and country. Every enquiry receives a quotation.',l='Request an Enquiry',href='/contact/'):
    return f'<section class="cta"><div class="wrap"><div class="rv"><h2>{h}</h2><p>{p}</p></div><a class="btn" href="{href}">{l}</a></div></section>'
def enq(ctx,h='Send your requirement',p='Share the product, quantity and destination country. We reply with a quotation.',prod=''):
    return sec(split(f'<span class="eyebrow">Enquiry</span><h2>{h}</h2><p>{p}</p><p><a data-company-href="companyEmail" href="#"></a><br><a data-company-href="phone" href="#"></a></p>',f'<div class="rv" data-enquiry-slot data-context="{ctx}" data-product="{prod}"></div>'),'silver')
def phero(crumbs,h,p,img=None,b=''):
    cr='<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a>'+''.join(f' / <a href="{u}">{l}</a>' for l,u in crumbs[:-1])+f' / <span aria-current="page">{crumbs[-1][0]}</span></nav>'
    t=f'<div>{cr}<h1>{h}</h1><p>{p}</p>{b}</div>'
    return f'<div class="phero{"" if img else " solo"}"><div class="wrap">{t}{img or ""}</div></div>'
def faqb(n=3): return f'<div class="faq rv" data-faq="{n}"></div>'
# ---------- shell
def page(route,body,extra='',crumbs=None,seo=None):
    s=seo or SEO[route]; url=U+route
    bc=''
    if crumbs:
        items=[{"@type":"ListItem","position":1,"name":"Home","item":U+"/"}]+[{"@type":"ListItem","position":i+2,"name":l,"item":U+u} for i,(l,u) in enumerate(crumbs)]
        bc=f'<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":items})}</script>'
    html=f'''<!DOCTYPE html>
<html lang="en" class="no-js"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{s["title"]}</title><meta name="description" content="{s["description"]}"><link rel="canonical" href="{url}">{'<meta name="robots" content="noindex">' if route=='/thank-you/' else ''}
<meta property="og:type" content="website"><meta property="og:site_name" content="{N}"><meta property="og:title" content="{s["title"]}"><meta property="og:description" content="{s["description"]}"><meta property="og:url" content="{url}"><meta property="og:image" content="{U}/assets/images/wooden-3.webp"><meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Manrope:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/style.css">{extra}{bc}<script>document.documentElement.classList.remove('no-js')</script></head>
<body><div id="site-header"></div><main id="main">{body}</main><div id="site-footer"></div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js" defer></script><script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js" defer></script><script src="/js/main.js" defer></script></body></html>'''
    d='.' if route=='/' else '.'+route
    os.makedirs(d,exist_ok=True); open(d+'/index.html','w').write(html)
I=lambda n:f'/assets/images/{n}.webp'
PAGES={}
# ---------- HOME
org={"@context":"https://schema.org","@type":"Organization","name":N,"url":U,"logo":U+"/assets/logos/company-logo.webp","address":{"@type":"PostalAddress","addressLocality":"Hansi","addressRegion":"Haryana","addressCountry":"IN"}}
ws={"@context":"https://schema.org","@type":"WebSite","name":N,"url":U}
home=f'''<section class="hero"><div class="wrap"><div><span class="eyebrow">Haryana, India · Manufacturer &amp; exporter</span><h1>Handwoven charpais, crafted for international buyers.</h1><p>Handmade charpoys, traditional wooden beds and handwoven cots with wooden or iron frames, for homes, gardens, resorts and hotels.</p>{btns(("Request an Enquiry","/contact/",0),("View Collections","/collections/",1))}
<div class="meta"><span><b>Wood &amp; iron</b>frame options</span><span><b>Handwoven</b>beds</span><span><b>Quotation</b>based supply</span></div></div>
<div class="parallax">{fig(I("wooden-3"),"Two handwoven wooden charpais on a garden lawn","r32","50% 60%","", "")}</div></div></section>
'''+sec(split(f'<span class="eyebrow">Who we are</span><h2>Traditional Indian craftsmanship with modern quality standards.</h2><p>Choudhary International Enterprises is a manufacturer and exporter of premium-quality handmade charpoys, traditional wooden beds and handwoven cots.</p><p>Each piece pairs a strong frame with an attractive handwoven pattern in vibrant colour. We aim to bring traditional Indian furniture to international markets and build long-term business relationships worldwide.</p>{btns(("About Us","/about/",1))}',fig(I("about"),"Two iron charpais with handwoven pink and black-mustard beds in a warm arched interior","r32","50% 50%"),True))+\
sec(shead("Collections","Two frames. One woven tradition.")+'<div class="grid g2" data-collections></div>','silver')+\
sec(shead("Signature designs","From our catalogue.")+'<div class="slider" data-slider><div class="track" data-products="featured"></div><div class="sbtn"><button class="prev" aria-label="Previous products">←</button><button class="next" aria-label="Next products">→</button></div></div>')+\
sec(shead("Craftsmanship &amp; process","From frame to finished weave.","The key stages of making a handwoven charpai. Details are confirmed by the company.")+feats([("Frame","Wooden or iron frames, built to carry the handwoven bed."),("Weave","Patterns woven by hand across the frame."),("Finish","Frame finish and weave edges completed to the design."),("Inspection","Checked before packing and dispatch.")],4)+btns(("Manufacturing Process","/process/",1)),'dark')+\
sec(split(f'<span class="eyebrow">Materials &amp; design</span><h2>Bold weaves on honest frames.</h2><p>Our designs pair dark wooden frames with turned or carved legs, or slim black iron frames, with geometric diamond, check and block weaves in mustard, navy, pink, red and tan.</p><p>Exact material specifications are supplied on request.</p>{btns(("Materials &amp; Quality","/materials-quality/",1))}',fig(I("wooden-1"),"Close view of a red and yellow geometric handwoven bed on a dark wooden frame","r32","50% 52%")))+\
sec(shead("Applications","Made for relaxed spaces.")+f'<div class="grid g3"><div class="rv">{fig(I("folding-balcony"),"Woven cot on a balcony","r43","50% 60%")}<h3 style="margin-top:1rem">Homes</h3><p>Daybed seating for verandas and balconies.</p></div><div class="rv">{fig(I("wooden-2"),"Wooden charpai in a garden","r43","50% 55%")}<h3 style="margin-top:1rem">Gardens &amp; outdoors</h3><p>Lawns, terraces and courtyards.</p></div><div class="rv">{fig("","","r43")}<h3 style="margin-top:1rem">Resorts &amp; hotels</h3><p>A traditional Indian seating option for hospitality.</p></div></div>'+btns(("All Applications","/applications/",1)),'silver')+\
sec(shead("Why choose us","What buyers can expect.")+feats([("Handmade product","Handwoven beds on wooden or iron frames."),("Clear communication","Product, quantity and destination discussed per enquiry."),("Bulk supply","Quotation-based supply for wholesale and bulk buyers.")]))+\
sec(split('<span class="eyebrow">Global buyers &amp; wholesale</span><h2>Sourcing for importers and distributors.</h2><p>We work with importers, wholesalers, distributors and hospitality buyers. Shipping and logistics are discussed per order.</p>'+btns(("Bulk Orders","/bulk-orders/",0),("Export","/export/",1)),fig(I("iron-1"),"Navy and white handwoven iron charpai","r32","50% 40%")),'dark')+\
sec(shead("Gallery","In their element.")+'<div class="ggrid" data-gallery="5"></div>'+btns(("Full Gallery","/gallery/",1)))+\
sec(shead("FAQs","Quick answers.")+faqb(3)+btns(("All FAQs","/faq/",1)),'silver')+enq("Homepage enquiry")
page('/',home,f'<script type="application/ld+json">{json.dumps(org)}</script><script type="application/ld+json">{json.dumps(ws)}</script>')
# ---------- ABOUT
about=phero([("About Us","/about/")],"A manufacturer of handmade charpais.",f"{N} is based in Hansi, Haryana, and makes handmade charpoys, wooden beds and handwoven cots.",fig(I("about"),"Two iron charpais in a warm arched interior","r32"),btns(("Request an Enquiry","/contact/",0)))+\
sec(split('<span class="eyebrow">Company overview</span><h2>Premium-quality handmade charpoys, traditional wooden beds and handwoven cots.</h2><p>We combine traditional Indian craftsmanship with modern quality standards to deliver durable, comfortable and beautifully designed products, with strong frames, handwoven patterns and vibrant colours.</p>'+f'<div class="note">Registration details, establishment year and team size are to be supplied by the company. {tbc()}</div>',fig(I("wooden-2"),"Mustard diamond-weave wooden charpai","r32","50% 55%"),True))+\
sec(shead("Philosophy","Tradition, made for today.")+feats([("Respect the craft","Handwoven construction is the heart of every piece."),("Keep it durable","Strong frames and carefully made beds."),("Design for the space","Patterns and colours that suit homes, gardens and hospitality settings.")]),'silver')+\
sec(split('<span class="eyebrow">Indian furniture heritage</span><h2>The charpai, a long-standing form.</h2><p>The charpai is a traditional Indian woven bed. Its frame and handwoven surface have remained recognisable across generations, and it continues to find new uses as daybed and outdoor seating.</p>',fig(I("wooden-1"),"Red and yellow handwoven wooden charpai","r32","50% 52%")))+\
sec(shead("Specialisation","What we make.")+f'<div class="grid g2"><div class="rv">{fig(I("wooden-4"),"Wooden charpai with carved legs","r43")}<h3 style="margin-top:1rem">Wooden Charpai</h3><p>Wooden frames with turned or carved legs and handwoven beds.</p><a class="btn ghost" href="/collections/wooden-charpai/">View collection</a></div><div class="rv">{fig(I("iron-4"),"Iron charpai with black and mustard weave","r43")}<h3 style="margin-top:1rem">Iron Charpai</h3><p>Slim iron frames with the same handwoven craft.</p><a class="btn ghost" href="/collections/iron-charpai/">View collection</a></div></div>','white')+\
sec(shead("Buyer-focused approach","Built around your enquiry.","Every requirement is discussed individually and answered with a quotation.")+feats([("Tell us what you need","Product, quantity, country and any requirements."),("We respond","A quotation tailored to your enquiry."),("Long-term relationships","We aim to build lasting business with buyers worldwide.")]))+\
sec(shead("Our commitment","Quality, reliable service, customer satisfaction.")+lst(["Product quality in frame, weave and finish","Reliable service and clear communication","Customer satisfaction across every order"]),'dark')+cta()
page('/about/',about,crumbs=[("About Us","/about/")])
# ---------- STORY
story=phero([("Our Story","/our-story/")],"The story of the charpai, and how we carry it forward.","Why a traditional Indian woven bed still belongs in modern spaces.",fig(I("wooden-2"),"Mustard diamond-weave wooden charpai","r32","50% 55%"))+\
sec(split('<span class="eyebrow">Brand introduction</span><h2>Handmade, with a clear purpose.</h2><p>Choudhary International Enterprises exists to bring traditional Indian furniture to international markets and to build long-term relationships with buyers.</p><div class="note">The company\'s founding story and milestones are to be supplied for publication. '+tbc()+'</div>',fig(I("about"),"Iron charpais in a warm interior","r32"),True))+\
sec(shead("Heritage","A traditional form.")+'<p>The charpai is a traditional Indian woven bed: a frame strung with a handwoven surface that is breathable and comfortable. It has long been used indoors and outdoors across India.</p>','silver')+\
sec(split('<span class="eyebrow">Evolution of design</span><h2>From everyday cot to design piece.</h2><p>Today the charpai appears as a daybed, lounger and garden seat. Bold geometric weaves, wooden and iron frames and a wide colour range suit contemporary homes and hospitality settings alike.</p>',fig(I("iron-2"),"Pink and yellow handwoven iron charpai","r32","50% 38%")))+\
sec(shead("Product philosophy","Three principles.")+feats([("Craft first","The weave is made by hand and should look it."),("Strong frames","Wooden or iron frames built for lasting use."),("Colour with intent","Vibrant colourways that stay balanced.")]),'dark')+\
sec(split('<span class="eyebrow">Vision</span><h2>Indian craft, worldwide.</h2><p>We aim to bring the beauty of traditional Indian furniture to international markets and to build long-term business relationships worldwide.</p>',fig(I("folding-balcony"),"Woven cot on a balcony at sunset","r32","50% 62%"),True))+cta()
page('/our-story/',story,crumbs=[("Our Story","/our-story/")])
# ---------- PROCESS
proc=phero([("Manufacturing Process","/process/")],"How a handwoven charpai is made.","A step-by-step view of the process, from material selection to dispatch.",fig("","","r32","50% 50%","Workshop photograph to be added"))+\
sec(split('<span class="eyebrow">Introduction</span><h2>Frame first. Weave by hand.</h2><p>Every charpai starts with a frame, wooden or iron, and is completed by a handwoven bed. The stages below describe the general process.</p><div class="note">These stages are a general description of traditional charpai making. Each step awaits confirmation of the company\'s own methods before publication. '+tbc('Pending client approval')+'</div>',fig("","","r32","50% 50%","Workshop photograph to be added"),True))+\
sec(shead("Step by step","Seven stages.")+'<div class="steps" data-process></div>','silver')+\
sec(shead("What buyers can ask for","Visibility into your order.")+feats([("Specifications","Frame, weave and finish details for your product."),("Samples","Sample arrangements discussed per enquiry."),("Packing","Packing method discussed to suit your shipping arrangement.")])+f'<div class="note">Sample, lead time and packing terms are to be confirmed. {tbc()}</div>')+cta('Discuss your requirement')
page('/process/',proc,crumbs=[("Manufacturing Process","/process/")])
# ---------- CRAFTSMANSHIP
craft=phero([("Craftsmanship","/craftsmanship/")],"Frames, weaves and finishing details.","What makes a handwoven charpai different from ordinary furniture.",fig(I("wooden-1"),"Close view of a red and yellow handwoven bed","r32","50% 55%"))+\
sec(split('<span class="eyebrow">Traditional Indian furniture</span><h2>Furniture you can read by hand.</h2><p>The pattern, tension and edges of a handwoven bed show how it was made. Our designs keep that visible.</p>',fig(I("about"),"Handwoven iron charpais in an arched interior","r32"),True))+\
sec(shead("Weaving patterns","Patterns in our catalogue.")+feats([("Diamond","Mustard, tan and navy diamond weaves."),("Check","Black and mustard check patterns."),("Geometric blocks","Red and yellow geometric weaves."),("Multicolour","Pink, red and teal block colourways.")],4),'silver')+\
sec(split('<span class="eyebrow">Wood craftsmanship</span><h2>Turned and carved wooden legs.</h2><p>Our wooden charpais have dark wooden frames with turned or carved legs that support the handwoven bed.</p>',fig(I("wooden-4"),"Wooden charpai with carved legs","r32","50% 52%")))+\
sec(split('<span class="eyebrow">Iron frame craftsmanship</span><h2>Slim black iron frames.</h2><p>Iron charpais use slim black frames with rounded ends, letting the weave take centre stage.</p>',fig(I("iron-4"),"Iron charpai with black frame and mustard check weave","r32","50% 52%"),True),'white')+\
sec(shead("Finishing","Details that finish a piece.","Frame finish, weave borders and rope detail complete each design.")+feats([("Borders","Contrasting borders frame the weave."),("Rope detail","White rope detail at the weaving ends."),("Fringe","Selected designs finish with fringe.")]))+\
sec(shead("Design philosophy","Bold, but balanced.")+'<p>We pair strong colour with clean frames so a charpai suits a home, garden or resort.</p>','dark')+cta()
page('/craftsmanship/',craft,crumbs=[("Craftsmanship","/craftsmanship/")])
# ---------- MATERIALS
mat=phero([("Materials & Quality","/materials-quality/")],"Materials and quality.","What goes into our wooden and iron charpais.",fig(I("iron-3"),"Tan and white handwoven bed on a black iron frame","r32","50% 45%"))+\
sec(split('<span class="eyebrow">Wooden furniture</span><h2>Wooden frames.</h2><p>Wooden charpais have dark wooden frames with turned or carved legs.</p><div class="note">Wood type and grade are supplied on request. '+tbc()+'</div>',fig(I("wooden-1"),"Wooden charpai frame","r32","50% 70%"),True))+\
sec(split('<span class="eyebrow">Iron &amp; metal</span><h2>Iron frames.</h2><p>Iron charpais use black iron frames with rounded end caps.</p><div class="note">Metal grade, thickness and coating are supplied on request. '+tbc()+'</div>',fig(I("iron-1"),"Iron charpai frame","r32","50% 85%")),'silver')+\
sec(shead("Rope &amp; weaving","The handwoven bed.","Beds are handwoven in geometric patterns and vibrant colours. Rope or yarn type is supplied on request.")+feats([("Pattern","Diamond, check and block designs."),("Colour","Mustard, navy, pink, red, tan and more."),("Edge","Borders and rope detail at the ends.")]))+\
sec(shead("Finishing &amp; durability","Built for use.")+f'<p>Durability depends on frame, weave and use. We discuss expected use with each buyer. {tbc()}</p>','white')+\
sec(shead("Quality inspection","Checked before dispatch.")+f'<p>Frame, weave and finish are inspected before dispatch. {tbc("Process to be confirmed")}</p>','dark')+enq("Specification enquiry","Request product specifications","Tell us the product and we will send frame, weave and finish details.")
page('/materials-quality/',mat,crumbs=[("Materials & Quality","/materials-quality/")])
# ---------- COLLECTIONS
col=phero([("Collections","/collections/")],"Wooden and iron charpais.","Two frame families, many handwoven designs. Supply is quotation-based.")+\
sec(shead("Introduction","Explore the collections.")+'<div class="grid g2" data-collections></div>')+\
sec(shead("Featured designs","Signature pieces.")+'<div class="grid g4" data-products="featured"></div>','silver')+\
sec(shead("Variations","Weaves and colourways.")+feats([("Diamond weaves","Mustard, tan, pink and navy."),("Check weaves","Black and mustard."),("Geometric blocks","Red and yellow."),("Two-tone","Navy and white.")],4))+\
sec(split('<span class="eyebrow">Applications</span><h2>Homes, gardens and hospitality.</h2><p>Browse where our charpais fit.</p>'+btns(("Applications","/applications/",1)),fig(I("folding-balcony"),"Woven cot on a balcony","r32","50% 60%")),'white')+\
sec(split('<span class="eyebrow">Customisation</span><h2>Need something specific?</h2><p>Discuss size, colour and weave requirements.</p>'+btns(("Customisation","/customisation/",1)),fig(I("iron-2"),"Pink and yellow handwoven charpai","r32","50% 38%"),True))+cta('Bulk enquiries','Share your quantity and destination for a quotation.','Bulk Orders','/bulk-orders/')
page('/collections/',col,crumbs=[("Collections","/collections/")])
def colpage(slug,name,img,pos,alt,cid,intro,hl,other):
    cr=[("Collections","/collections/"),(name,f"/collections/{slug}/")]
    b=phero(cr,name,intro,fig(img,alt,"r32",pos),btns(("Request a Quote","#enquire",0)))+\
    sec(shead("Designs",f"{name} designs.")+f'<div class="grid g4" data-products="{cid}"></div>')+\
    sec(shead("Design highlights","What to look for.")+feats(hl),'silver')+\
    sec(split(f'<span class="eyebrow">Materials</span><h2>Frame and weave.</h2><p>Each design has a {"wooden" if cid=="wooden" else "black iron"} frame and a handwoven bed. Dimensions and specifications are supplied on request.</p>{btns(("Materials & Quality","/materials-quality/",1))}',fig(img,alt,"r32",pos),True))+\
    sec(shead("Applications","Where it fits.")+lst(["Homes, verandas and balconies","Gardens and outdoor spaces","Resorts and hotels (specification to be confirmed)"]),'white')+\
    sec(split(f'<span class="eyebrow">Also available</span><h2>{other[0]}</h2><p>{other[1]}</p>{btns(("View collection",other[2],1))}',fig(other[3],other[0],"r32",other[4])),'')+\
    enq(f"{name} enquiry",f"Enquire about {name}")
    page(f'/collections/{slug}/',b,crumbs=cr)
colpage('wooden-charpai','Wooden Charpai',I('wooden-4'),'50% 50%','Wooden charpai with carved legs on a lawn','wooden',COL[0]['intro'],[("Turned legs","Dark wood legs with turned detail."),("Carved legs","Selected designs have carved legs."),("Mustard, red, navy","Handwoven colourways.")],("Iron Charpai","Slim iron frames with handwoven beds.","/collections/iron-charpai/",I('iron-4'),'50% 50%'))
colpage('iron-charpai','Iron Charpai',I('iron-4'),'50% 50%','Iron charpai with black and mustard check weave','iron',COL[1]['intro'],[("Slim black frames","Clean iron frames with rounded ends."),("Bold weaves","Navy, pink, tan and black-mustard."),("Fringe & borders","Selected designs have fringe.")],("Wooden Charpai","Wooden frames with turned or carved legs.","/collections/wooden-charpai/",I('wooden-4'),'50% 50%'))
# ---------- CUSTOMISATION
cus=phero([("Customisation","/customisation/")],"Custom charpais, discussed with you.","Tell us what you need. Available options are confirmed by the company for each requirement.",fig(I("iron-2"),"Pink and yellow handwoven iron charpai","r32","50% 38%"))+\
sec(split('<span class="eyebrow">Possibilities</span><h2>Start from a design, adapt it to your need.</h2><p>Customisation is discussed per enquiry.</p>'+f'<div class="note">All options on this page are subject to company confirmation. {tbc()}</div>',fig(I("wooden-3"),"Two colourways of the same wooden charpai","r32","50% 60%"),True))+\
sec(shead("Options","What can be discussed.")+feats([("Frame","Wooden or iron frame choices."),("Weave","Pattern and colourway of the handwoven bed."),("Size","Dimension requirements."),("Colour & finish","Frame finish and weave colours."),("Packing","Packing preferences."),("Branding","Labelling requirements.")]),'silver')+\
sec(shead("Buyer specifications","What to send us.")+lst(["Reference design or photograph","Size and frame preference","Colour and weave preference","Quantity and destination country"]),'white')+\
sec(shead("How it works","From brief to quotation.")+feats([("Send your brief","Via the enquiry form."),("We review","Feasibility and options are confirmed."),("Quotation","We reply with a quotation.")]))+\
enq("Customisation enquiry","Start a project enquiry")
page('/customisation/',cus,crumbs=[("Customisation","/customisation/")])
# ---------- APPLICATIONS
app=phero([("Applications","/applications/")],"Where handwoven charpais belong.","Homes, gardens, resorts, hotels and traditional interiors.",fig(I("folding-balcony"),"Woven cot on a balcony","r32","50% 62%"))+\
sec(shead("Introduction","One piece, many settings.","Our designs suit a range of spaces. Suitability for a specific use is confirmed per product.")+'<div class="grid g3" data-apps></div>')+\
sec(split('<span class="eyebrow">Hospitality</span><h2>Resort and hotel spaces.</h2><p>Explore how charpais work in hospitality projects.</p>'+btns(("Hospitality Furniture","/hospitality-furniture/",1)),fig("","","r32","50% 50%","Hospitality photograph to be added")),'silver')+\
sec(shead("Wholesale","Supply to retailers and distributors.")+btns(("Bulk Orders","/bulk-orders/",1)))+enq("Project enquiry","Describe your project")
page('/applications/',app,crumbs=[("Applications","/applications/")])
# ---------- HOSPITALITY
hos=phero([("Applications","/applications/"),("Hospitality Furniture","/hospitality-furniture/")],"Charpais for resorts and hotels.","A traditional Indian seating option for hospitality projects.",fig("","","r32","50% 50%","Hospitality photograph to be added"))+\
sec(split('<span class="eyebrow">Introduction</span><h2>Character that guests notice.</h2><p>A handwoven charpai brings a distinctive local feel to lawns, verandas and lounge areas.</p>',fig(I("wooden-2"),"Wooden charpai in a garden","r32","50% 55%"),True))+\
sec(shead("Settings","Where it fits.")+feats([("Gardens & lawns","Outdoor seating with a traditional character."),("Verandas & courtyards","Daybed seating."),("Lounge areas","Indoor accents in traditional interiors.")]),'silver')+\
sec(shead("Product selection","Wooden or iron.")+'<div class="grid g4" data-products="featured"></div>')+\
sec(shead("Specifications","Commercial use.","Suitability and specifications for commercial and hospitality use are confirmed per product.")+f'<div class="note">Hospitality-specific specifications are to be confirmed by the company. {tbc()}</div>','white')+\
sec(shead("Project process","From brief to quotation.")+feats([("Brief","Tell us the space and quantity."),("Selection","Choose designs and options."),("Quotation","We respond with a quotation.")]),'dark')+enq("Hospitality enquiry","Hospitality project enquiry")
page('/hospitality-furniture/',hos,crumbs=[("Applications","/applications/"),("Hospitality Furniture","/hospitality-furniture/")])
# ---------- GALLERY
gal=phero([("Gallery","/gallery/")],"Gallery.","Our charpais in garden, terrace and interior settings.")+\
sec(shead("Photography","Product and lifestyle.")+'<div class="ggrid" data-gallery></div>')+\
sec(shead("Workshop","Craftsmanship photography.","Workshop and weaving photographs will be added.")+f'<div class="grid g3">{fig("","","r43","50% 50%","Workshop photograph to be added")*3}</div>','silver')+\
sec(split('<span class="eyebrow">Wooden</span><h2>Wooden Charpai</h2>'+btns(("View",'/collections/wooden-charpai/',1)),fig(I("wooden-1"),"Wooden charpai","r32","50% 52%")),'')+\
sec(split('<span class="eyebrow">Iron</span><h2>Iron Charpai</h2>'+btns(("View",'/collections/iron-charpai/',1)),fig(I("iron-2"),"Iron charpai","r32","50% 38%"),True),'white')+cta()
page('/gallery/',gal,crumbs=[("Gallery","/gallery/")])
# ---------- BULK
bulk=phero([("Bulk & Wholesale","/bulk-orders/")],"Bulk and wholesale enquiries.","Supply for retailers, distributors, importers and hospitality buyers.",fig(I("iron-1"),"Navy and white handwoven iron charpai","r32","50% 40%"),btns(("Send enquiry","#enquire",0)))+\
sec(split('<span class="eyebrow">Introduction</span><h2>Quotation-based bulk supply.</h2><p>Pricing depends on product, quantity and destination, so every enquiry receives a quotation.</p>',fig(I("wooden-3"),"Two wooden charpais","r32","50% 60%"),True))+\
sec(shead("Product selection","Choose your designs.")+'<div class="grid g4" data-products="featured"></div>','silver')+\
sec(shead("Quantity &amp; specification","What to include.")+lst(["Products and quantity per design","Destination country","Size, colour or frame requirements","Packing preferences"])+f'<div class="note">Minimum order quantity is to be confirmed. {tbc()}</div>')+\
sec(shead("Enquiry procedure","Four steps.")+feats([("Send enquiry","Form below."),("Discussion","We confirm details."),("Quotation","We send a quotation."),("Order","Terms discussed.")],4),'dark')+\
enq("Bulk order enquiry","Bulk enquiry form")+sec(shead("FAQs","Bulk questions.")+faqb(4))
page('/bulk-orders/',bulk,crumbs=[("Bulk & Wholesale","/bulk-orders/")])
# ---------- EXPORT
exp=phero([("Export & Global Buyers","/export/")],"Export and global buyers.","Handmade Indian charpais for international markets.")+\
sec(split('<span class="eyebrow">Heritage</span><h2>Indian furniture, for the world.</h2><p>We aim to bring traditional Indian furniture to international markets and build long-term relationships with buyers worldwide.</p>',fig(I("about"),"Iron charpais in an arched interior","r32"),True))+\
sec(shead("International enquiries","How to begin.")+feats([("Share requirements","Products, quantity, country."),("Product information","Specifications on request."),("Quotation","Tailored to your market.")]),'silver')+\
sec(shead("Bulk sourcing","For importers and distributors.")+btns(("Bulk Orders","/bulk-orders/",1)))+\
sec(shead("Shipping &amp; logistics","Discussed per order.")+f'<div class="note">Shipping terms, destinations and logistics are discussed per enquiry. Export details are to be confirmed. {tbc()}</div>','white')+\
sec(shead("Buyer requirements","Tell us about your market.")+lst(["Destination country","Packing and labelling needs","Quantity and delivery timing"]),'dark')+enq("Export enquiry","Export enquiry form")
page('/export/',exp,crumbs=[("Export & Global Buyers","/export/")])
# ---------- FAQ / CONTACT / LEGAL
page('/faq/',phero([("FAQs","/faq/")],"Frequently asked questions.","Quotations, bulk supply, export and customisation.")+sec('<div class="faq rv" data-faq></div>')+sec(shead("More help","Still unsure?")+btns(("Contact Us","/contact/",0)),'silver')+cta('Ask us directly'),crumbs=[("FAQs","/faq/")])
con=phero([("Contact","/contact/")],"Contact us.","Send your requirement and we will reply with a quotation.")+\
sec(split(f'<span class="eyebrow">Get in touch</span><h2>Business enquiries</h2><ul class="ci"><li><b>Address</b><span data-company="address"></span></li><li><b>Email</b><a data-company-href="companyEmail" href="#"></a></li><li><b>Phone</b><a data-company-href="phone" href="#"></a></li></ul>','<div class="rv" data-enquiry-slot data-context="Contact enquiry"></div>'))+\
sec(shead("Location","Hansi, Haryana.")+f'<div class="fig ph r21"><span>Map to be added after location is confirmed</span></div>','silver')+\
sec(shead("International buyers","Enquiries from anywhere.")+btns(("Export","/export/",1),("Bulk Orders","/bulk-orders/",1)))+sec(shead("FAQs","Quick answers.")+faqb(4),'silver')+cta('Prefer to start with a product?','Browse our collections.','Collections','/collections/')
page('/contact/',con,crumbs=[("Contact","/contact/")])
page('/privacy-policy/',phero([("Privacy Policy","/privacy-policy/")],"Privacy policy.","How enquiry data is handled.")+sec('<div class="prose"><h2>What we collect</h2><p>When you submit an enquiry we collect the details you enter: name, company, email, phone or WhatsApp, country, product, quantity and message.</p><h2>How it is used</h2><p>We use these details only to respond to your enquiry. Enquiries are delivered by email through FormSubmit, which processes the submission on our behalf.</p><h2>Sharing and retention</h2><p>We do not sell your information. [Company to confirm retention period.]</p><h2>Your choices</h2><p>To access, correct or delete your information, email <a data-company-href="companyEmail" href="#"></a>.</p></div>'),crumbs=[("Privacy Policy","/privacy-policy/")])
page('/thank-you/','<section class="sec dark" style="min-height:70vh;display:flex;align-items:center"><div class="wrap"><span class="eyebrow">Enquiry sent</span><h1>Thank you.</h1><p>We have received your enquiry and will reply with a quotation.</p><a class="btn" href="/">Back to home</a></div></section>')
# ---------- PRODUCT PAGES
for p in PROD:
    s={"title":f"{p['name']} | {N}","description":p['shortDescription']+" Quotation-based supply for international buyers."}
    cn='Wooden Charpai' if p['category']=='wooden' else 'Iron Charpai'; cs='wooden-charpai' if p['category']=='wooden' else 'iron-charpai'
    cr=[("Collections","/collections/"),(cn,f"/collections/{cs}/"),(p['name'],f"/products/{p['slug']}/")]
    b=f'''<div data-product-page="{p['slug']}"><div class="phero solo"><div class="wrap"><div><nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/collections/">Collections</a> / <a href="/collections/{cs}/">{cn}</a> / <span aria-current="page" data-p="crumb">{p['name']}</span></nav><span class="eyebrow" data-p="cat">{cn}</span><h1 data-p="name" style="font-size:clamp(2rem,4vw,3.4rem);max-width:24ch">{p['name']}</h1></div></div></div>
<section class="sec"><div class="wrap pd"><div data-p="hero">{fig(p['images'][0],p['name'],'r43',p['pos'])}</div><div data-p="body"><p>{p['description']}</p></div></div></section>
<section class="sec silver"><div class="wrap">{shead("Applications","Where it fits.")}<ul class="list" data-p="apps"></ul></div></section>
<section class="sec" id="enquire"><div class="wrap">{split('<span class="eyebrow">Enquiry</span><h2>Request a quotation</h2><p>Supply is quotation-based. Tell us your quantity and country.</p>',f'<div class="rv" data-enquiry-slot data-context="Product enquiry" data-product="{p["name"]}"></div>')}</div></section>
<section class="sec silver"><div class="wrap">{shead("Related","More from this collection.")}<div class="grid g4" data-p="related"></div></div></section></div>'''
    page(f"/products/{p['slug']}/",b,crumbs=cr,seo=s)
# ---------- sitemap/robots
routes=[r for r in SEO if r!='/thank-you/']+[f"/products/{p['slug']}/" for p in PROD]
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+'\n'.join(f'<url><loc>{U}{r}</loc></url>' for r in routes)+'\n</urlset>\n')
open('robots.txt','w').write(f'User-agent: *\nAllow: /\nDisallow: /thank-you/\nSitemap: {U}/sitemap.xml\n')
print(len(routes)+1,'pages built')
