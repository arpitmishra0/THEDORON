/* Project assistant on the FAQ page: answers from the FAQ list, asks a few
   follow-up questions about a project, tags the enquiry, and sends it on WhatsApp. */
{
const $=id=>document.getElementById(id);
if($('asLog')){
const WA='919106732966';
const log=$('asLog'),opts=$('asOpts'),tx=$('asTx');
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const SV=window.DORON_SERVICES||['AI solutions','Cloud services','Automation & robotics','Website building','Web applications','Mobile & desktop apps','Data & server management','Growth & support'];
const FAQ=[...document.querySelectorAll('#faqs details')].map(d=>({q:d.querySelector('summary').textContent,a:d.querySelector('p').textContent,k:(d.dataset.k||'')}));
const STOP=new Set('a an the is are do does did can could you your we our us i me my to of for in on and or with it this that what how which who when will would should be have has there any about please'.split(' '));
const words=s=>s.toLowerCase().replace(/[^a-z0-9ऀ-૿ ]/g,' ').split(/\s+/).filter(w=>w.length>1&&!STOP.has(w));
const stem=w=>w.replace(/(ing|es|s)$/,'');
const bestFaq=t=>{const W=words(t).map(stem);let best=null,score=0;
  for(const f of FAQ){const K=new Set(words(f.k+' '+f.q).map(stem));let s=0;W.forEach(w=>{if(K.has(w))s++});if(s>score){score=s;best=f}}
  return score?best:null};
const SVKEY=[[/\b(ai|chat ?bot|bot|assistant|gpt|forecast|document ai|invoice)/i,0],[/\b(cloud|aws|azure|hosting|migrat)/i,1],[/\b(automat|robot|plc|vision|machine)/i,2],[/\b(website|site|landing|seo)/i,3],[/\b(portal|crm|web app|booking|erp|software)/i,4],[/\b(mobile|android|ios|app)\b/i,5],[/\b(data|server|inventory|dashboard|record|backup)/i,6]];
const INTENT=/\b(need|want|looking for|require|build|make|develop|create|automate|set ?up|project|quote|start)\b/i;
const QWORD=/^(how|what|which|is|are|do|does|can|could|will|why|when|where)\b|\?$/i;

let mode='idle',step=0,D={};
const scroll=()=>{log.scrollTop=log.scrollHeight};
const say=(who,html)=>{const d=document.createElement('div');d.className='as-m '+who;d.innerHTML=html;log.appendChild(d);scroll();return d};
const bot=(html,choices,delay)=>{opts.innerHTML='';const t=say('bot','<span class="as-dots"><i></i><i></i><i></i></span>');
  setTimeout(()=>{t.innerHTML=html;setOpts(choices||[]);scroll()},delay==null?450:delay)};
const setOpts=c=>{opts.innerHTML=c.map(o=>typeof o==='string'?`<button type="button">${esc(o)}</button>`:o.html).join('')};
opts.addEventListener('click',e=>{const b=e.target.closest('button');if(b)user(b.textContent)});

const STEPS=[
 {k:'service',q:'Which service do you need?',o:()=>[...SV,'Not sure yet']},
 {k:'stage',q:'Where are you starting from?',o:()=>['Starting something new','Improving an existing system','Automating a manual process','Just exploring ideas']},
 {k:'industry',q:'What kind of business is it? Pick one or type your own.',o:()=>['Manufacturing','Steel & metals','Trading & distribution','Retail','Healthcare','Services']},
 {k:'start',q:'When would you like to start?',o:()=>['As soon as possible','In 1 to 3 months','Later this year','Just researching']},
 {k:'details',q:'In one line, what should it do? For example: "customers get order status on WhatsApp". You can skip this.',o:()=>['Skip']},
 {k:'name',q:'Thanks. What is your name, and your company name?',o:()=>[]},
 {k:'contact',q:'And the best phone number or email to reach you?',o:()=>[]}];
const ask=()=>{while(step<STEPS.length&&D[STEPS[step].k])step++;
  if(step>=STEPS.length)return finish();const s=STEPS[step];bot(esc(s.q),s.o())};
const startProject=(text)=>{mode='project';step=0;D={};
  if(text){for(const [re,i] of SVKEY)if(re.test(text)){D.service=SV[i];break}if(text.length>25)D.first=text}
  bot((D.service?`Great, ${esc(D.service)} it is. `:'Great. ')+'A few quick questions so the right person can reply.',[],350);
  setTimeout(ask,700)};
const finish=()=>{mode='done';
  const ready=/soon|1 to 3/i.test(D.start||'')&&!/exploring/i.test(D.stage||'');
  D.tag=ready?'Ready to start':'Exploring options';
  const rows=[['Service',D.service],['Starting point',D.stage],['Business',D.industry],['Start',D.start],['Details',[D.first,D.details].filter(x=>x&&x!=='Skip').join(' | ')||'-'],['Name',D.name],['Contact',D.contact]];
  const txt='New enquiry from the website assistant\nEnquiry type: '+D.tag+'\n'+rows.map(r=>r[0]+': '+r[1]).join('\n');
  const url='https://wa.me/'+WA+'?text='+encodeURIComponent(txt);
  bot(`Here is your enquiry:<dl class="as-sum">${rows.map(r=>`<dt>${r[0]}</dt><dd>${esc(r[1])}</dd>`).join('')}</dl>Press the button to send it to our team on WhatsApp. We usually reply within one working day.`,
   [{html:`<a class="btn wa" href="${url}" target="_blank" rel="noopener">Send on WhatsApp</a>`},'Start over']);
};
const contactOk=t=>/\d{8}/.test(t.replace(/\D/g,''))||/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(t.trim());

const user=t=>{t=t.trim();if(!t)return;say('you',esc(t));tx.value='';
  if(/^start over$/i.test(t)){mode='idle';D={};return bot('Sure. Ask a question, or tell me about your project.',['I have a project in mind','How much does it cost?','How long does it take?'])}
  if(/^send (my )?question/i.test(t))return;
  if(mode==='project'){const s=STEPS[step];
    if(s.k==='contact'&&!contactOk(t))return bot('That does not look like a phone number or email. Could you check it?',[]);
    D[s.k]=t;step++;return ask()}
  if(mode==='done'&&!QWORD.test(t)){mode='idle'}
  if(/project in mind|discuss (a|my) project|get a quote/i.test(t))return startProject('');
  const f=bestFaq(t);
  if(f&&(QWORD.test(t)||!INTENT.test(t)))return bot(`<b>${esc(f.q)}</b><br>${esc(f.a)}`,['I have a project in mind','Ask another question']);
  if(/^ask another question$/i.test(t))return bot('Go ahead, type your question below.',[]);
  if(INTENT.test(t)||t.split(/\s+/).length>6)return startProject(t);
  const url='https://wa.me/'+WA+'?text='+encodeURIComponent('Question from the website: '+t);
  bot('I do not have a ready answer for that. Our team can reply directly.',[{html:`<a class="btn wa" href="${url}" target="_blank" rel="noopener">Send question on WhatsApp</a>`},'I have a project in mind']);
};
$('asGo').addEventListener('click',()=>user(tx.value));
tx.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();user(tx.value)}});
bot('Hi, I am The Doron\'s project assistant. Ask me a question, or tell me about your project and I will ask a few quick questions, then send it to our team.',['I have a project in mind','How much does it cost?','Is our data safe with AI?','How long does it take?'],0);
}
}
