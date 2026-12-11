{
const $=id=>document.getElementById(id);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
const IC={
ai:'<path d="M12 3l1.8 4.6L18 9l-4.2 1.4L12 15l-1.8-4.6L6 9l4.2-1.4z"/><path d="M18 15l.8 2 2 .8-2 .8-.8 2-.8-2-2-.8 2-.8z"/>',
cloud:'<path d="M7 18a4 4 0 0 1-.6-8A6 6 0 0 1 18 9a4.5 4.5 0 0 1-.5 9z"/>',
auto:'<circle cx="12" cy="12" r="3.5"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/>',
web:'<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M7 6.5h.01M10 6.5h.01"/>',
app:'<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
webapp:'<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4M7 12l3-3 2 2 4-4"/>',
data:'<ellipse cx="12" cy="6" rx="7" ry="3"/><path d="M5 6v12c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12c0 1.7 3.1 3 7 3s7-1.3 7-3"/>',
grow:'<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>'};
const svg=(k,w)=>`<svg viewBox="0 0 24 24" width="${w||28}" height="${w||28}" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${IC[k]}</svg>`;

/* services: key, title, short, bullets, hero position, featured, [partner company, url] */
const PG={ai:'ai-solutions',cloud:'cloud-services',auto:'automation-robotics',web:'website-building',webapp:'web-applications',app:'mobile-desktop-apps',data:'data-server-management',grow:'growth-support'};
const more=(s,c)=>`<a class="${c}" href="services/${PG[s[0]]}.html">Explore ${s[1].replace(' & ',' &amp; ')} <span aria-hidden="true">→</span></a>`;
const by=s=>s[6]?`<p class="by">Recommended partner: <a href="${s[6][1]}" target="_blank" rel="noopener">${s[6][0]} ↗</a></p>`:'';
const S=[
['ai','AI solutions','Assistants and tools that read, answer and predict using your own data.',['WhatsApp and website chatbots','Document AI for invoices and GST bills','Sales and stock forecasting','Private AI on your own server'],[600,62],1,['MARKXAILABS','https://markxailabs.com']],
['cloud','Cloud services','Move to the cloud safely, or run a private server you fully control.',['Migration to AWS, Azure or Google Cloud','Hosting, backups and disaster recovery','DevOps, monitoring and uptime alerts','Cost reviews to cut cloud bills'],[930,110],1],
['auto','Automation & robotics','Software and machines that do the repetitive work, from office approvals to the shop floor.',['Workflow and approval automation','Robotics, PLC and machine vision','Links between Tally, Excel, CRM and more'],[270,110],0,['ClearBin AI Systems','https://clearbin.ai']],
['web','Website building','Fast, modern websites that explain what you do and bring in enquiries.',['Company and product websites','SEO-ready and mobile-first','Content you can edit yourself'],[160,330]],
['webapp','Web applications','Browser-based software built around your process, usable from anywhere.',['Customer and vendor portals','CRM, booking and order systems','Secure logins with user roles'],[420,410]],
['app','Mobile & desktop apps','Android, iOS and Windows apps for field staff, the shop floor or customers.',['Sales and field service apps','Customer apps with notifications','Offline mode with sync'],[780,410]],
['data','Data & server management','Apps that maintain daily records and keep company data organised and safe.',['Inventory, production and HR records','Dashboards for owners and managers','Role-based access and audit trails'],[1040,330]],
['grow','Growth & support','We stay after launch and keep improving the system as you grow.',['Maintenance and security updates','Performance and SEO improvements','Team training and new features'],null]];

if($('sv'))$('sv').innerHTML=S.map(s=>`<option>${s[1]}</option>`).join('')+'<option>Not sure yet, need advice</option>';

if($('net')){
/* hero network: drawn like the Doron logo, a D whose curve holds the services, wired to the centre */
const N=S.filter(s=>s[4]),cx=300,cy=330,RO=310,RI=214,RN=262,STO=cx-170,STI=cx-78;
const ang=N.map((_,i)=>(-80+i*160/(N.length-1))*Math.PI/180);
const NP=N.map((_,i)=>[cx+RN*Math.cos(ang[i]),cy+RN*Math.sin(ang[i])]);
let net=`<defs><linearGradient id="rg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8a6a36"/><stop offset=".3" stop-color="#16261f"/><stop offset=".5" stop-color="#c8963e"/><stop offset=".72" stop-color="#fff0c8"/><stop offset="1" stop-color="#8a6a36"/>${calm?'':'<animateTransform attributeName="gradientTransform" type="rotate" values="0 .5 .5;360 .5 .5" dur="9s" repeatCount="indefinite"/>'}</linearGradient></defs>`;
const CH=70;NP.forEach(([x,y],i)=>{const dx=x-cx,dy=y-cy;let d;
 if(Math.abs(dy)<=dx-CH){const sy=cy+Math.max(-CH*.75,Math.min(CH*.75,dy*.3)),r=Math.abs(y-sy),mx=Math.max(cx+CH+12,x-r);d=`M${cx} ${sy.toFixed(1)}L${mx.toFixed(1)} ${sy.toFixed(1)}L${x.toFixed(1)} ${y.toFixed(1)}`}
 else{const sg=Math.sign(dy),sx=cx+Math.max(-CH*.75,Math.min(CH*.75,dx*.45)),r=Math.abs(x-sx),my=y-sg*r;d=`M${sx.toFixed(1)} ${cy}L${sx.toFixed(1)} ${(sg>0?Math.max(cy+CH+12,my):Math.min(cy-CH-12,my)).toFixed(1)}L${x.toFixed(1)} ${y.toFixed(1)}`}
 net+=`<path class="spoke wire" id="w${i}" d="${d}"/>`});
NP.forEach((_,i)=>{const d=(2.6+i*.3).toFixed(1);net+=`<circle r="5" fill="#fff"><animateMotion dur="${d}s" repeatCount="indefinite"><mpath href="#w${i}"/></animateMotion></circle>`});
{let pins='';for(let k=0;k<9;k++){const o=-56+k*14;pins+=`<rect x="${cx+o-3}" y="${cy-CH-10}" width="6" height="10"/><rect x="${cx+o-3}" y="${cy+CH}" width="6" height="10"/><rect x="${cx-CH-10}" y="${cy+o-3}" width="10" height="6"/><rect x="${cx+CH}" y="${cy+o-3}" width="10" height="6"/>`}
net+=`<g class="core"><rect class="halo" x="${cx-CH-26}" y="${cy-CH-26}" width="${2*CH+52}" height="${2*CH+52}" rx="26"/><g class="pins">${pins}</g><rect class="chip" x="${cx-CH}" y="${cy-CH}" width="${2*CH}" height="${2*CH}" rx="12"/><rect class="die" x="${cx-CH+12}" y="${cy-CH+12}" width="${2*CH-24}" height="${2*CH-24}" rx="6"/><circle class="dot1" cx="${cx-CH+20}" cy="${cy-CH+20}" r="4"/><text x="${cx}" y="${cy+6}" style="font-size:18px">Organization</text><text class="part" x="${cx}" y="${cy+30}">DRN-01</text></g>`;}
N.forEach((s,i)=>{const[x,y]=NP[i],lx=cx+(RO+22)*Math.cos(ang[i]),ly=cy+(RO+22)*Math.sin(ang[i])+7;net+=`<g class="node" data-i="${i}"><circle class="pulse" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="35"/><circle class="r" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="35"/><g transform="translate(${(x-15).toFixed(1)} ${(y-15).toFixed(1)}) scale(1.25)">${IC[s[0]]}</g><text class="lb" x="${lx.toFixed(1)}" y="${ly.toFixed(1)}">${s[1].replace(' & ',' &amp; ')}</text></g>`});
$('net').innerHTML=net;
$('legend').innerHTML=N.map((s,i)=>`<button type="button" data-i="${i}"><svg viewBox="0 0 24 24" fill="none" stroke="#e0a24a" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${IC[s[0]]}</svg>${s[1]}</button>`).join('');
$('legend').addEventListener('click',e=>{const b=e.target.closest('button');if(b)location.href='services/'+PG[N[+b.dataset.i][0]]+'.html'});
const fitVB=()=>$('net').setAttribute('viewBox',innerWidth<600?'110 -20 540 700':'60 -10 900 680');fitVB();addEventListener('resize',fitVB);

/* circuit-board hero: a living PCB. Copper traces, vias, pads and silkscreen; signals race along buses into the Organization chip; the pointer lights the copper like a torch */
{const cv=$('storm'),hero=document.querySelector('.hero');hero.prepend(cv);
 const g=cv.getContext('2d'),st=document.createElement('canvas'),sg=st.getContext('2d');
 let W=0,H=0,dpr=1,seed=11,traces=[],sig=[],mx=-999,my=-999,G=16;
 const R=()=>{seed=seed*16807%2147483647;return (seed-1)/2147483646};
 const DIRS=[[1,0],[1,1],[0,1],[-1,1],[-1,0],[-1,-1],[0,-1],[1,-1]];
 const len=p=>{let L=0;for(let k=1;k<p.length;k++)L+=Math.hypot(p[k][0]-p[k-1][0],p[k][1]-p[k-1][1]);return L};
 const at=(p,d)=>{for(let k=1;k<p.length;k++){const a=p[k-1],b=p[k],l=Math.hypot(b[0]-a[0],b[1]-a[1]);if(d<=l){const t=d/l;return [a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t]}d-=l}return p[p.length-1]};
 const path=(c,p)=>{c.beginPath();p.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y))};
 const via=(c,x,y,r)=>{c.fillStyle='#b9863a';c.beginPath();c.arc(x,y,r,0,6.283);c.fill();c.fillStyle='#07110e';c.beginPath();c.arc(x,y,r*.45,0,6.283);c.fill()};
 const size=()=>{dpr=Math.min(devicePixelRatio||1,2);W=hero.clientWidth;H=hero.clientHeight;G=W<600?14:16;
   for(const c of [cv,st]){c.width=W*dpr;c.height=H*dpr}g.setTransform(dpr,0,0,dpr,0,0);sg.setTransform(dpr,0,0,dpr,0,0);seed=11;
   const hb=hero.getBoundingClientRect(),cb=document.querySelector('#net .core .chip').getBoundingClientRect();
   const ox=cb.left+cb.width/2-hb.left,oy=cb.top+cb.height/2-hb.top,hw=cb.width/2;
   let gr=sg.createRadialGradient(ox,oy,0,ox,oy,Math.max(W,H)*.9);gr.addColorStop(0,'#0f2a22');gr.addColorStop(.55,'#0a1a15');gr.addColorStop(1,'#050c0a');sg.fillStyle=gr;sg.fillRect(0,0,W,H);
   sg.fillStyle='rgba(120,190,160,.06)';for(let x=G/2;x<W;x+=G)for(let y=G/2;y<H;y+=G)sg.fillRect(x,y,1,1);
   traces=[];
   const walk=(x,y,d,n)=>{const p=[[x,y]];for(let k=0;k<n;k++){if(R()<.35)d=(d+(R()<.5?1:7))%8;const s=(2+(R()*6|0))*G;x+=DIRS[d][0]*s;y+=DIRS[d][1]*s;p.push([x,y]);if(x<-40||x>W+40||y<-40||y>H+40)break}return p};
   const n=W<600?30:70;for(let k=0;k<n;k++){const x=Math.round(R()*W/G)*G+G/2,y=Math.round(R()*H/G)*G+G/2;if(Math.hypot(x-ox,y-oy)<hw*1.6)continue;traces.push({p:walk(x,y,R()*8|0,3+(R()*5|0)),w:R()<.2?3:1.6,bus:false})}
   const pins=W<600?6:9,sp=(hw*1.6)/(pins-1);
   for(const side of [-1])for(let k=0;k<pins;k++){const py=oy-hw*.8+k*sp,sx=ox+side*hw,p=[[sx,py]];const run=(W<600?30:70)+k*6,bx=sx+side*run;p.push([bx,py]);const dy=(k-(pins-1)/2)*G*1.4,ex=bx+side*Math.abs(dy);p.push([ex,py+dy]);p.push([side<0?-20:W+20,py+dy]);traces.push({p:p.reverse().map(q=>q.slice()),w:2,bus:true})}
   for(let k=0;k<pins;k++){const px=ox-hw*.8+k*sp,sy=oy+hw,p=[[px,sy],[px,sy+40+k*5],[px+(k-(pins-1)/2)*G*1.2,sy+40+k*5+Math.abs((k-(pins-1)/2)*G*1.2)],[px+(k-(pins-1)/2)*G*1.2,H+20]];traces.push({p:p.reverse(),w:2,bus:true})}
   sg.lineJoin='round';sg.lineCap='round';
   for(const t of traces){path(sg,t.p);sg.strokeStyle=t.bus?'rgba(200,150,62,.55)':'rgba(200,150,62,.2)';sg.lineWidth=t.w;sg.stroke();const e=t.p[t.p.length-1],s0=t.p[0];if(!t.bus){via(sg,s0[0],s0[1],3.2);via(sg,e[0],e[1],3.2)}t.L=len(t.p)}
   for(let k=0;k<(W<600?14:34);k++){const x=R()*W,y=R()*H;if(Math.hypot(x-ox,y-oy)<hw*2)continue;const r=R()<.5;sg.fillStyle='rgba(185,134,58,.55)';
     if(r){sg.fillRect(x,y,7,9);sg.fillRect(x+13,y,7,9);sg.strokeStyle='rgba(225,225,215,.35)';sg.lineWidth=1;sg.strokeRect(x-3,y-3,26,15)}else{sg.fillStyle='rgba(20,24,22,.9)';sg.fillRect(x,y,26,18);sg.fillStyle='rgba(185,134,58,.6)';for(let q=0;q<4;q++){sg.fillRect(x+3+q*6,y-3,3,3);sg.fillRect(x+3+q*6,y+18,3,3)}}
     sg.fillStyle='rgba(225,225,215,.38)';sg.font='9px "Hanken Grotesk",monospace';sg.fillText((r?['R','C','L','D']:['U','Q','IC'])[R()*(r?4:3)|0]+(1+(R()*48|0)),x,y-6)}
   sig=Array.from({length:W<600?16:34},(_,k)=>{const t=traces[(R()*traces.length)|0];return {t,d:R()*t.L,v:(t.bus?2.2:1.2)+R()*1.6}})};
 const frame=()=>{g.drawImage(st,0,0,W,H);
   if(mx>-999){g.save();g.globalCompositeOperation='lighter';const L=g.createRadialGradient(mx,my,0,mx,my,170);L.addColorStop(0,'rgba(255,170,80,.22)');L.addColorStop(1,'rgba(255,170,80,0)');g.fillStyle=L;g.fillRect(mx-170,my-170,340,340);g.restore()}
   g.lineCap='round';
   for(const s of sig){if(!calm){s.d+=s.v;if(s.d>s.t.L){const t=traces[(Math.random()*traces.length)|0];s.t=t;s.d=0;s.v=(t.bus?2.2:1.2)+Math.random()*1.6}}
     const a=at(s.t.p,s.d),b=at(s.t.p,Math.max(0,s.d-46));const gr=g.createLinearGradient(a[0],a[1],b[0],b[1]);gr.addColorStop(0,'rgba(255,210,140,1)');gr.addColorStop(1,'rgba(255,120,40,0)');
     g.strokeStyle=gr;g.lineWidth=s.t.w+1.4;g.beginPath();const steps=6;for(let q=0;q<=steps;q++){const pt=at(s.t.p,Math.max(0,s.d-46*q/steps));q?g.lineTo(pt[0],pt[1]):g.moveTo(pt[0],pt[1])}g.stroke();
     g.fillStyle='#fff3dd';g.beginPath();g.arc(a[0],a[1],s.t.w*.9+.6,0,6.283);g.fill()}
   if(!calm)requestAnimationFrame(frame)};
 hero.addEventListener('pointermove',e=>{const b=hero.getBoundingClientRect();mx=e.clientX-b.left;my=e.clientY-b.top});hero.addEventListener('pointerleave',()=>{mx=my=-999});
 const ro=new ResizeObserver(()=>{size();if(calm)frame()});ro.observe(hero);
 size();calm?frame():requestAnimationFrame(frame);}
if(calm)$('net').querySelectorAll('animateMotion').forEach(a=>a.parentNode.remove());

let cur=0,auto=null;
const pick=i=>{cur=i;
  document.querySelectorAll('#net .node').forEach(g=>g.classList.toggle('on',g.dataset.i==i));
  document.querySelectorAll('#net .wire').forEach((w,k)=>w.classList.toggle('on',k==i));};
const stop=()=>{clearInterval(auto);auto=null};
$('net').addEventListener('click',e=>{const g=e.target.closest('.node');if(g){stop();location.href='services/'+PG[N[+g.dataset.i][0]]+'.html'}});
pick(0);
if(!calm)auto=setInterval(()=>pick((cur+1)%N.length),4000);
}

/* marquee */
const T=['AWS','Microsoft Azure','Google Cloud','OpenAI','Claude','Gemini','n8n','React','Next.js','Flutter','Node.js','Python','PostgreSQL','MySQL','Docker','Linux servers','WhatsApp Business API','Tally integration'];
const run=T.map(t=>`<span>${t}</span>`).join('');
if($('marq'))$('marq').innerHTML=run+run;

if($('tabs')){
/* AI chat demo */
const Q=[
['Where is order #1044?','Order #1044 for Om Engineering is packed and waiting for payment of ₹93,400.\nI have sent a payment reminder on WhatsApp. Want me to notify dispatch once it clears?'],
['How were sales today?','Sales today: ₹4,82,300 from 48 orders.\nThat is 12% above your average for a Wednesday. Top item: MS round bar 12 mm.'],
['Which items are low on stock?','3 items are below reorder level:\n• Bearing 6204: 14 left (reorder 50)\n• Hydraulic oil 68: 2 drums (reorder 6)\n• Welding rod 3.15: 9 packets (reorder 25)\nShall I draft purchase orders?'],
['Read this GST invoice','Done. Supplier: Navkar Plastics, GSTIN 24AABCN1234F1Z5, invoice NP/2026/881, taxable ₹26,150 + GST 18% = ₹30,857.\nI have entered it in purchases and flagged it for approval.']];
const msgs=$('msgs');
const add=(cls,html)=>{const d=document.createElement('div');d.className='m '+cls;d.innerHTML=html;msgs.appendChild(d);return d};
add('bot','Hi, I am your operations assistant. I know your orders, stock, sales and invoices. Ask me anything.');
$('ask').innerHTML=Q.map((q,i)=>`<button class="chip" type="button" data-i="${i}">${q[0]}</button>`).join('');
let busy=false;
$('ask').addEventListener('click',e=>{
  const b=e.target.closest('.chip');if(!b||busy)return;busy=true;
  const [q,a]=Q[+b.dataset.i];add('you',esc(q));
  const t=add('bot','<span class="dots"><i></i><i></i><i></i></span>');
  setTimeout(()=>{
    if(calm){t.textContent=a;busy=false;return}
    t.textContent='';let n=0;const tick=setInterval(()=>{n+=3;t.textContent=a.slice(0,n);if(n>=a.length){clearInterval(tick);busy=false}},18);
  },calm?0:700);
});

/* service tabs */
const D=window.DORON_SVC||{};
const ORDER=S.map(x=>x[0]).filter(k=>D[k]);
const WIDGET={ai:['w-chat','Try it: ask the assistant'],auto:['w-evolve','How AI and automation are changing work'],data:['w-cmp','Before and after']};
$('tabs').innerHTML=ORDER.map(k=>`<button class="tab" role="tab" type="button" id="tab-btn-${k}" data-k="${k}" aria-selected="false" aria-controls="tpanel">${svg(k,20)}<span>${esc(D[k].title)}</span></button>`).join('');
let curTab=null;
const openTab=(k,scroll)=>{if(!D[k])return;
  const hold=$('widgets');['w-chat','w-evolve','w-cmp'].forEach(id=>{const w=$(id);if(w&&w.parentNode!==hold)hold.appendChild(w)});
  const d=D[k],sv=S.find(x=>x[0]===k);
  const side=WIDGET[k]?`<div class="tp-wtitle">${WIDGET[k][1]}</div><div class="tp-slot"></div>`:`<div class="tp-wtitle">Where it helps</div><div class="tp-uses">${d.uses.map(u=>`<div><b>${esc(u[0])}</b><p>${esc(u[1])}</p></div>`).join('')}</div>`;
  const partner=d.partner?`<div class="tp-partner"><span>Recommended partner</span><a href="${d.partner[1]}" target="_blank" rel="noopener">${esc(d.partner[0])} ↗</a></div>`:'';
  $('tpanel').innerHTML=`<div class="tp-top"><div class="tp-main"><div class="tp-ic">${svg(k,30)}</div><h3 class="tp-title">${d.h1}</h3><p class="lede">${esc(d.lede)}</p><ul class="tp-wins">${d.wins.map(w=>`<li>${esc(w)}</li>`).join('')}</ul>${partner}<div class="actions"><a class="btn solid" href="services/${d.slug}.html">Explore ${esc(d.title)} <span aria-hidden="true">→</span></a><a class="btn" href="contact.html">Start a project</a></div></div><div class="tp-side">${side}</div></div>
  <h4 class="tp-h">What we deliver</h4><div class="tp-grid">${d.deliver.map((x,i)=>`<article><span>${i+1}</span><b>${esc(x[0])}</b><p>${esc(x[1])}</p></article>`).join('')}</div>
  <h4 class="tp-h">How we work</h4><ol class="tp-steps">${d.steps.map((x,i)=>`<li><span>${i+1}</span><b>${esc(x[0])}</b><p>${esc(x[1])}</p></li>`).join('')}</ol>`;
  if(WIDGET[k])$('tpanel').querySelector('.tp-slot').appendChild($(WIDGET[k][0]));
  document.querySelectorAll('#tabs .tab').forEach(b=>{const on=b.dataset.k===k;b.setAttribute('aria-selected',on);b.tabIndex=on?0:-1;if(on&&scroll!==false)b.scrollIntoView({block:'nearest',inline:'center',behavior:'instant'})});
  curTab=k;if(scroll)$('services').scrollIntoView({behavior:calm?'auto':'smooth'});};
$('tabs').addEventListener('click',e=>{const b=e.target.closest('.tab');if(b){openTab(b.dataset.k);history.replaceState(null,'','#tab-'+b.dataset.k)}});
$('tabs').addEventListener('keydown',e=>{if(e.key!=='ArrowRight'&&e.key!=='ArrowLeft')return;const i=ORDER.indexOf(curTab),n=ORDER[(i+(e.key==='ArrowRight'?1:ORDER.length-1))%ORDER.length];openTab(n);$('tab-btn-'+n).focus()});
const fromHash=()=>{const m=location.hash.match(/^#tab-(\w+)$/);if(m&&D[m[1]]){openTab(m[1],true);return true}return false};
addEventListener('hashchange',fromHash);
if(!fromHash())openTab(ORDER[0],false);

/* compare */
const CMP=[['Order entry','Typed into a register, then again into Excel','Entered once on a phone, visible to every department instantly'],['Customer questions','Staff call around to find the status','AI assistant answers on WhatsApp in seconds'],['Supplier invoices','Checked and keyed in by hand','Document AI reads them and files the entries for approval'],['Daily reports','Someone stays late to compile them','Generated automatically and sent at 7 pm'],['Data safety','Files on one office PC','Encrypted cloud or private server with daily backups']];
$('cmp').innerHTML=CMP.map(r=>`<tr><td>${r[0]}</td><td class="was">${r[1]}</td><td class="now">${r[2]}</td></tr>`).join('');

/* process */
const P=[['Discover','A free call or visit to learn how you work and where time and money leak.'],['Plan & design','A written scope, screen designs and a fixed quote before any work starts.'],['Build','Short cycles with working software to test every week or two.'],['Launch','We move your data, set up cloud or servers and train your team.'],['Support & grow','Maintenance, monitoring and new features whenever you need them.']];
$('route').innerHTML=P.map((s,i)=>`<div class="step"><div class="dot">${i+1}</div><h3>${s[0]}</h3><p>${s[1]}</p></div>`).join('');

}
/* faq */
const F=[["How much does a project cost?", "It depends on what you need. After a free first consultation you get a written scope and a fixed quote before any work starts, so there are no surprises.", "price cost budget quote charge fee rate expensive cheap money"], ["How long does a project take?", "A company website typically takes two to four weeks. Automation, AI and app projects take from six weeks upward and are delivered in stages, so you can start using parts early.", "time timeline long week weeks month duration deadline fast quick soon"], ["Is our business data safe if we use AI?", "Yes. AI can run on your own server or a private cloud account in your name, so your business data is never used to train public models.", "safe safety security secure private privacy data confidential leak"], ["Can you connect to the software we already use?", "Usually, yes. We connect to tools you already use, such as Tally, Excel, email and WhatsApp, so you keep your past data and do not have to start over.", "tally excel erp existing software integrate integration connect crm sap busy"], ["Can you build a WhatsApp or website chatbot?", "Yes. A chatbot can answer customer questions, share order status and take enquiries around the clock, in English, Hindi or Gujarati.", "whatsapp chatbot bot chat hindi gujarati language customer support reply"], ["Can you help a factory or trading business?", "Yes. Many of our services are built for factories, traders and distributors: order and stock records, document reading, dashboards and shop-floor automation. For robotics and machine vision we work with our partner ClearBin AI Systems.", "factory manufacturing manufacturer steel metal plant production trading trader distributor distribution industry industrial robot robotics"], ["Which cloud should we choose?", "We compare AWS, Azure, Google Cloud and a private server for your needs and budget, and recommend the simplest option that meets them.", "cloud aws azure google server hosting host"], ["Can you take over a system someone else built?", "Yes. After a health check we can take over support for most websites and business apps.", "existing old take over maintain fix redesign another agency built"], ["What happens after launch?", "Support plans cover monitoring, fixes, updates, backups and small improvements, plus training for new staff.", "support maintenance after launch update updates training help"], ["How do we get started?", "Message us on WhatsApp, use the project assistant on this page or send the enquiry form. The first consultation is free.", "start begin contact call meet meeting consultation enquiry talk"]];
if($('faqs'))$('faqs').innerHTML=F.map((q,i)=>`<details data-k="${q[2]}"${i?'':' open'}><summary>${q[0]}</summary><p>${q[1]}</p></details>`).join('');

/* contact form: sends the enquiry on WhatsApp */
window.DORON_SERVICES=S.map(s=>s[1]);
if($('cf')){
const v=id=>$(id).value.trim(),bad=(m,id)=>{$('er').textContent=m;$(id).focus()};
$('cf').addEventListener('submit',e=>{
  e.preventDefault();
  if(!v('nm'))return bad('Please add your name.','nm');
  if(!/\d{8}/.test(v('ph').replace(/\D/g,''))&&!v('em'))return bad('Please add a phone number or email so we can reply.','ph');
  if(v('em')&&!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v('em')))return bad('Please check the email address.','em');
  $('er').textContent='';
  const txt=`New enquiry from the website\nName: ${v('nm')}\nCompany: ${v('co')||'-'}\nEmail: ${v('em')||'-'}\nPhone: ${v('ph')||'-'}\nService: ${v('sv')}\nRequirement: ${v('rq')}\nStart: ${v('tm')}`+(v('ms')?`\nDetails: ${v('ms')}`:'');
  window.open('https://wa.me/919106732966?text='+encodeURIComponent(txt),'_blank','noopener');
});
}
}
