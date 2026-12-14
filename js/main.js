(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const j=u=>fetch(u).then(r=>{if(!r.ok)throw new Error(u);return r.json()});
const t=(s,o)=>s.replace(/{{(\w+)}}/g,(_,k)=>o[k]??'');
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const path=location.pathname.replace(/index\.html$/,'');
const fig=(src,alt,ratio,pos,label='Photograph to be added',cls='')=>src?`<div class="fig ${ratio} ${cls}" style="--pos:${pos||'50% 50%'}"><img src="${src}" alt="${alt}" loading="lazy"></div>`:`<div class="fig ph ${ratio}"><span>${label}</span></div>`;
const small=s=>s.replace('.webp','-sm.webp');
const pcard=(p,C)=>`<a class="card rv" href="/products/${p.slug}/">${fig(small(p.images[0]),p.name,'r43',p.pos)}<div class="tx"><span class="tag">${p.category==='iron'?'Iron Charpai':'Wooden Charpai'}</span><h3>${p.name}</h3><p>${p.shortDescription}</p><span class="more">Request details →</span></div></a>`;

async function boot(){
 let C,N,P,COL,G,F,PR,AP;
 try{[C,N,P,COL,G,F,PR,AP]=await Promise.all(['company','navigation','products','collections','gallery','faq','process','applications'].map(n=>j(`/data/${n}.json`)));}
 catch(e){document.body.insertAdjacentHTML('afterbegin','<p style="padding:2rem">Content failed to load. Run the site through a local server (see README).</p>');return}
 const [h,f]=await Promise.all([fetch('/components/Header.html').then(r=>r.text()),fetch('/components/Footer.html').then(r=>r.text())]);
 const cur=l=>l.href===path||(l.href!=='/'&&path.startsWith(l.href));
 const lk=l=>`<a href="${l.href}"${l.href===path?' aria-current="page"':''}>${l.label}</a>`;
 const chev='<svg viewBox="0 0 10 10" aria-hidden="true"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>';
 const nav=N.main.map(l=>l.children?`<div class="dd"><button class="dt" aria-expanded="false"${cur(l)?' data-cur':''}>${l.label}${chev}</button><div class="menu">${l.children.map(lk).join('')}</div></div>`:lk(l)).join('');
 $('#site-header').innerHTML=t(h,{...C,links:nav,ctaHref:N.cta.href,ctaLabel:N.cta.label});
 $('#site-footer').innerHTML=t(f,{...C,year:new Date().getFullYear(),phoneTel:C.phone.replace(/[^+\d]/g,''),navLinks:N.footerNav.map(l=>`<li>${lk(l)}</li>`).join(''),colLinks:N.footerCollections.map(l=>`<li>${lk(l)}</li>`).join(''),legal:N.legal.map(lk).join(''),social:(C.social||[]).map(s=>`<li><a href="${s.url}">${s.label}</a></li>`).join('')});
 const b=$('.burger');
 b.onclick=()=>{const o=document.body.classList.toggle('nav-open');b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Close menu':'Open menu')};
 $$('.dt').forEach(d=>d.addEventListener('click',()=>{const dd=d.parentNode,o=dd.classList.toggle('open');d.setAttribute('aria-expanded',o);$$('.dd').forEach(x=>{if(x!==dd){x.classList.remove('open');$('.dt',x).setAttribute('aria-expanded',false)}})}));
 addEventListener('keydown',e=>{if(e.key==='Escape'){$$('.dd.open').forEach(x=>x.classList.remove('open'));if(document.body.classList.contains('nav-open'))b.click()}});
 addEventListener('click',e=>{if(!e.target.closest('.dd'))$$('.dd.open').forEach(x=>x.classList.remove('open'))});
 // data-driven blocks
 $$('[data-products]').forEach(el=>{const k=el.dataset.products;let l=P.products;if(k==='featured')l=l.filter(p=>p.featured);else if(k!=='all')l=l.filter(p=>p.category===k);el.innerHTML=l.map(p=>pcard(p,C)).join('')});
 $$('[data-collections]').forEach(el=>el.innerHTML=COL.map(c=>`<a class="ccard rv" href="/collections/${c.slug}/">${fig(c.image,c.name,'r54',c.pos)}<div class="tx"><h3>${c.name}</h3><p>${c.intro}</p></div></a>`).join(''));
 $$('[data-gallery]').forEach(el=>{const n=+el.dataset.gallery||G.length;el.innerHTML=G.slice(0,n).map((g,i)=>`<button class="${g.wide?'w':''}" data-i="${i}" aria-label="Enlarge: ${g.alt}">${fig(g.src,g.alt,'',g.pos)}</button>`).join('')});
 $$('[data-faq]').forEach(el=>el.innerHTML=F.slice(0,+el.dataset.faq||F.length).map(x=>`<details><summary>${x.q}</summary><p>${x.a}</p></details>`).join(''));
 $$('[data-process]').forEach(el=>{const n=+el.dataset.process||PR.length;el.innerHTML=PR.slice(0,n).map((s,i)=>`<div class="step rv"><div><span class="num">${String(i+1).padStart(2,'0')}</span><h3>${s.title}</h3><p>${s.text}</p></div>${fig(s.image,s.title,'r32','50% 50%','Workshop photograph to be added')}</div>`).join('')});
 $$('[data-apps]').forEach(el=>el.innerHTML=AP.map(a=>`<div class="rv">${fig(a.image,a.title,'r43',a.pos,'Photograph to be added')}<h3 style="margin-top:1rem">${a.title}</h3><p>${a.text}</p></div>`).join(''));
 $$('[data-company]').forEach(el=>el.textContent=C[el.dataset.company]);
 $$('[data-company-href]').forEach(el=>{const k=el.dataset.companyHref;el.textContent=C[k];el.href=k==='phone'?'tel:'+C.phone.replace(/[^+\d]/g,''):'mailto:'+C[k]});
 $$('[data-slider]').forEach(s=>{const tr=$('.track',s);$('.prev',s).onclick=()=>tr.scrollBy({left:-tr.clientWidth*.8,behavior:'smooth'});$('.next',s).onclick=()=>tr.scrollBy({left:tr.clientWidth*.8,behavior:'smooth'})});
 const pd=$('[data-product-page]');if(pd)product(pd,P,C);
 lightbox(G);forms(C,P);motion();
}
function product(el,P,C){
 const p=P.products.find(x=>x.slug===el.dataset.productPage);if(!p){el.innerHTML='<p>Product not found.</p>';return}
 const col=p.category==='iron'?'Iron Charpai':'Wooden Charpai';
 $('[data-p=hero]').innerHTML=fig(p.images[0],p.name,'r43',p.pos);
 $('[data-p=name]').textContent=p.name;$('[data-p=cat]').textContent=col;
 $('[data-p=body]').innerHTML=`<p>${p.description}</p><dl class="spec">${Object.entries(p.specifications).map(([k,v])=>`<div><dt>${k}</dt><dd>${v||'Available on request'}</dd></div>`).join('')}<div><dt>Variations</dt><dd>${p.variations.join(', ')}</dd></div></dl><p>Supply is quotation-based. Tell us the quantity and your country.</p><div class="btns"><a class="btn" href="#enquire">Request a Quote</a><a class="btn ghost" href="/collections/${p.category==='iron'?'iron-charpai':'wooden-charpai'}/">View ${col}s</a></div>`;
 $('[data-p=apps]').innerHTML=p.applications.map(a=>`<li>${a}</li>`).join('');
 $('[data-p=related]').innerHTML=P.products.filter(x=>x.category===p.category&&x.id!==p.id).slice(0,4).map(x=>pcard(x,C)).join('');
 $('[data-enquiry-slot]').dataset.product=p.name;
 $('[data-p=crumb]').textContent=p.name;
}
function lightbox(G){const m=$('.ggrid');if(!m)return;
 const lb=document.createElement('div');lb.className='lb';lb.setAttribute('role','dialog');lb.setAttribute('aria-modal','true');lb.innerHTML='<button aria-label="Close">×</button><img alt="">';document.body.append(lb);
 const close=()=>lb.classList.remove('on');
 m.addEventListener('click',e=>{const bt=e.target.closest('button');if(!bt)return;const g=G[bt.dataset.i];$('img',lb).src=g.src;$('img',lb).alt=g.alt;lb.classList.add('on');$('button',lb).focus()});
 lb.addEventListener('click',close);addEventListener('keydown',e=>e.key==='Escape'&&close())}
function formHTML(sel,P,ctx){
 const o=['<option value="">Select a product</option>',...P.products.map(p=>`<option${p.name===sel?' selected':''}>${p.name}</option>`),'<option>Multiple products / custom design</option>'].join('');
 return `<form class="form" novalidate data-enquiry data-context="${ctx||'General enquiry'}"><input class="hp" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
 <div><label for="f-name">Full name *</label><input id="f-name" name="Full Name" required autocomplete="name"><span class="err"></span></div>
 <div><label for="f-co">Company name</label><input id="f-co" name="Company" autocomplete="organization"></div>
 <div><label for="f-em">Business email *</label><input id="f-em" name="email" type="email" required autocomplete="email"><span class="err"></span></div>
 <div><label for="f-ph">Phone / WhatsApp *</label><input id="f-ph" name="Phone" type="tel" required autocomplete="tel"><span class="err"></span></div>
 <div><label for="f-cn">Country *</label><input id="f-cn" name="Country" required autocomplete="country-name"><span class="err"></span></div>
 <div><label for="f-qty">Quantity required</label><input id="f-qty" name="Quantity"></div>
 <div class="full"><label for="f-pr">Product of interest *</label><select id="f-pr" name="Product" required>${o}</select><span class="err"></span></div>
 <div class="full"><label for="f-msg">Message / requirements</label><textarea id="f-msg" name="Message"></textarea></div>
 <div class="full"><button class="btn" type="submit">Send enquiry</button><div role="status" aria-live="polite" class="status" hidden></div></div></form>`}
function forms(C,P){
 $$('[data-enquiry-slot]').forEach(s=>s.innerHTML=formHTML(s.dataset.product||'',P,s.dataset.context));
 $$('form[data-enquiry]').forEach(f=>f.addEventListener('submit',async e=>{e.preventDefault();
  const st=$('.status',f),btn=$('button[type=submit]',f);let ok=true;
  $$('[required]',f).forEach(i=>{const bad=!i.value.trim()||(i.type==='email'&&!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(i.value));i.setAttribute('aria-invalid',bad);$('.err',i.parentNode).textContent=bad?'Please enter a valid value.':'';if(bad)ok=false});
  if(!ok){$('[aria-invalid=true]',f).focus();return}
  if($('.hp',f).value||btn.disabled)return;
  btn.disabled=true;btn.textContent='Sending…';st.hidden=false;st.className='status';st.textContent='Sending your enquiry…';
  const d=new FormData(f);d.delete('_honey');d.append('Enquiry type',f.dataset.context);d.append('_subject',`${f.dataset.context}: ${d.get('Product')}`);d.append('_template','table');d.append('_captcha','false');
  try{const r=await fetch(C.formSubmitEndpoint+C.inquiryEmail,{method:'POST',headers:{Accept:'application/json'},body:d});const x=await r.json().catch(()=>({}));
   if(r.ok&&(x.success===true||x.success==='true')){location.href='/thank-you/';return}throw new Error(x.message||'failed')}
  catch(err){st.className='status bad';st.textContent='We could not send your enquiry. Please try again, or email us at '+C.companyEmail+'.';btn.disabled=false;btn.textContent='Send enquiry'}}))}
function motion(){
 if(reduce||!window.gsap||!window.ScrollTrigger){document.documentElement.classList.add('reduce');return}
 gsap.registerPlugin(ScrollTrigger);
 gsap.from('main',{opacity:0,duration:.6,ease:'power1.out'});
 gsap.from('.hero .wrap > *,.phero .wrap > *',{y:30,opacity:0,duration:1,stagger:.12,ease:'power3.out',delay:.1});
 $$('.rvimg').forEach(f=>ScrollTrigger.create({trigger:f,start:'top 88%',once:true,onEnter:()=>f.classList.add('in')}));
 ScrollTrigger.batch('.rv',{start:'top 90%',once:true,onEnter:els=>gsap.to(els,{opacity:1,y:0,duration:.8,stagger:.09,ease:'power3.out'})});
 $$('.parallax img').forEach(i=>gsap.fromTo(i,{yPercent:-5},{yPercent:5,ease:'none',scrollTrigger:{trigger:i.parentNode,scrub:true}}));
}
boot();
})();
