# Generates the-doron-website/services/*.html (one page per service) + services/services.css
# Run:  python _build/make_services.py   (from the-doron-website folder or anywhere)
import html, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'services')
os.makedirs(OUT, exist_ok=True)
LOGO = open(os.path.join(ROOT, 'brand', 'doron-logo-white.svg'), encoding='utf-8').read()
LOGO_DARKBG = LOGO.replace('#eeeae4','#0f1d18').replace('#ff7a52','#f2711c')
LOGO = LOGO.replace('#eeeae4','#ece4d2').replace('#ff7a52','#f2711c')
ICON = open(os.path.join(ROOT, 'brand', 'doron-icon.svg'), encoding='utf-8').read()

def logo(mid, h, src=None):
    s = (src or LOGO).replace('id="dcut"', f'id="{mid}"').replace('url(#dcut)', f'url(#{mid})')
    return s.replace('<svg xmlns="http://www.w3.org/2000/svg"', f'<svg xmlns="http://www.w3.org/2000/svg" class="mark" style="height:{h}px;width:auto" aria-hidden="true" focusable="false"', 1).replace(' width="428" height="128"', '')

IC = {
'ai':'<path d="M12 3l1.8 4.6L18 9l-4.2 1.4L12 15l-1.8-4.6L6 9l4.2-1.4z"/><path d="M18 15l.8 2 2 .8-2 .8-.8 2-.8-2-2-.8 2-.8z"/>',
'cloud':'<path d="M7 18a4 4 0 0 1-.6-8A6 6 0 0 1 18 9a4.5 4.5 0 0 1-.5 9z"/>',
'auto':'<circle cx="12" cy="12" r="3.5"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/>',
'web':'<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M7 6.5h.01M10 6.5h.01"/>',
'app':'<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
'webapp':'<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4M7 12l3-3 2 2 4-4"/>',
'data':'<ellipse cx="12" cy="6" rx="7" ry="3"/><path d="M5 6v12c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12c0 1.7 3.1 3 7 3s7-1.3 7-3"/>',
'grow':'<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>'}
def svg(k, cls='', sw=1.8):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IC[k]}</svg>'

# ---------- content ----------
S = [
dict(slug='ai-solutions', key='ai', title='AI solutions', h1='AI that knows <em>your business.</em>',
 lede='Assistants, document readers and forecasts built on your own data, so your team spends less time searching, typing and guessing.',
 wins=['Answers in seconds, day or night','Less manual data entry','Your data stays private'],
 deliver=[('WhatsApp and website chatbots','Answer customer questions, share order status, take enquiries and qualify leads around the clock, in English, Hindi or Gujarati.'),
  ('Internal knowledge assistant','Staff ask questions in plain language and get answers from your orders, stock, price lists and documents.'),
  ('Document AI','Read invoices, GST bills, purchase orders and delivery challans, check them and file the data into your accounts or ERP.'),
  ('Forecasting and insights','Predict demand, stock needs and cash flow from your past sales so you can plan purchases with confidence.'),
  ('AI agents for workflows','Agents that follow up on payments, draft quotes, send reminders and update records, with a person approving key steps.'),
  ('Private AI deployment','Run models on your own server or a private cloud account so business data is never used to train public models.')],
 steps=[('Find the use case','We look for the questions and paperwork that take your team the most time.'),('Connect your data','We link the assistant to the systems where your data already lives.'),('Pilot with your team','A small group uses it for two to four weeks and we tune the answers.'),('Roll out and improve','We launch it widely, monitor quality and add new skills over time.')],
 uses=[('Manufacturing','A supervisor asks which orders are pending for dispatch today and gets the list instantly.'),('Trading and distribution','Supplier invoices are read automatically and entered into purchases for approval.'),('Clinics','A WhatsApp assistant books appointments and answers common questions after hours.'),('Retail','Weekly forecasts flag which items to reorder before they run out.')],
 tech=['OpenAI','Claude','Gemini','Open-source models','Python','LangChain','Vector databases','WhatsApp Business API'],
 faqs=[('Is our data safe with AI?','Yes. We can run models privately on your own server or in a cloud account in your name, and we never send data to services that train on it.'),('Will it make mistakes?','AI can be wrong, so we design it to show its sources, stay within your data and hand over to a person when unsure. Important actions need approval.'),('Do we need a lot of data to start?','No. Most assistants work with the records you already keep. Forecasting improves with more history, and we tell you upfront what is realistic.')],
 partner=('MARKXAILABS','https://markxailabs.com','For advanced AI research, custom models and AI voice agents, we recommend our partner MARKXAILABS.')),
dict(slug='cloud-services', key='cloud', title='Cloud services', h1='Your systems, <em>safe in the cloud.</em>',
 lede='Move to the cloud without the risk, or run a private server you fully control. We set it up, secure it, back it up and keep it running.',
 wins=['Access from anywhere','Daily backups, tested restores','Lower, predictable bills'],
 deliver=[('Cloud migration','Move your software, files and databases to AWS, Microsoft Azure or Google Cloud with a planned, low-downtime cutover.'),
  ('Private and hybrid servers','Prefer to keep data in your office? We set up and manage on-premise or hybrid servers with secure remote access.'),
  ('Hosting for apps and websites','Fast, secure hosting with SSL, firewalls and automatic scaling for your websites and business apps.'),
  ('Backups and disaster recovery','Automatic daily backups kept in a separate location, with restore tests so you know they actually work.'),
  ('DevOps and monitoring','Automated deployments, uptime monitoring and alerts by email or WhatsApp when something needs attention.'),
  ('Cost reviews','We review your cloud bill, remove waste and right-size servers so you only pay for what you use.')],
 steps=[('Assess','We list your current systems, data and risks.'),('Plan','You get a target setup, a migration plan and a monthly cost estimate.'),('Migrate','We move everything in stages and test each one before switching over.'),('Manage','We monitor, patch, back up and optimise every month.')],
 uses=[('Multi-branch businesses','All branches work on the same live data instead of emailing files.'),('Manufacturing','Production and ERP data is backed up off-site every night.'),('Startups','Apps scale up automatically when traffic grows and down when it is quiet.'),('Professional services','Staff securely access files and software while travelling or working from home.')],
 tech=['AWS','Microsoft Azure','Google Cloud','Linux','Docker','Kubernetes','Terraform','Cloudflare'],
 faqs=[('Which cloud should we choose?','We compare AWS, Azure, Google Cloud and a private server against your needs and budget, then recommend the simplest option that fits.'),('Will there be downtime during migration?','We plan cutovers for quiet hours and move in stages, so most businesses see little or no disruption.'),('Who owns the cloud account?','You do. Accounts are created in your company name, and we get access only to manage them.')]),
dict(slug='automation-robotics', key='auto', title='Automation & robotics', h1='Let machines do <em>the repetitive work.</em>',
 lede='From office approvals to the shop floor, we automate the tasks that eat up your team\'s day, so people can focus on work that needs them.',
 wins=['Fewer manual errors','Hours saved every week','Work that never forgets a step'],
 deliver=[('Workflow automation','Approvals, purchase requests, leave and expense claims move automatically to the right person, with reminders.'),
  ('Automatic reports and alerts','Daily sales, stock and production reports created and sent by email or WhatsApp at a set time.'),
  ('System integrations','Connect Tally, Excel, your CRM, website forms and email so data flows between them without retyping.'),
  ('Shop-floor data capture','Collect machine, production and quality data from the floor into one dashboard.'),
  ('Robotics and machine vision','Inspection, pick-and-place and palletizing cells, delivered with our recommended partner ClearBin AI Systems.'),
  ('Process mapping','We document how work flows today and show exactly where automation will save the most time.')],
 steps=[('Map the process','We sit with your team and map each step of the work.'),('Pick quick wins','We start with the automations that save the most time for the least effort.'),('Build and test','Automations run alongside your current process until everyone trusts them.'),('Scale up','We extend automation to more teams and processes.')],
 uses=[('Accounts','Bank statements and invoices are matched automatically and exceptions flagged.'),('Sales','New website enquiries go straight into the CRM and the right salesperson gets a WhatsApp alert.'),('Production','Shift reports are generated from machine data instead of handwritten registers.'),('Packaging lines','A vision system rejects defective products before they are packed.')],
 tech=['n8n','Make','Power Automate','Python','Tally integration','PLC and IoT gateways','WhatsApp Business API','Machine vision'],
 faqs=[('What should we automate first?','Tasks that are repetitive, rule-based and done often, such as data entry, approvals and reports. We help you pick them in the first meeting.'),('Will automation replace our staff?','It takes over the boring parts of their jobs, so your team can spend time on customers, quality and growth.'),('Do you do physical robotics?','Yes, for robotic arms, inspection and palletizing we work with our recommended partner ClearBin AI Systems.')],
 partner=('ClearBin AI Systems','https://clearbin.ai','For robotic arms, vision inspection and palletizing on production lines, we recommend our partner ClearBin AI Systems.')),
dict(slug='website-building', key='web', title='Website building', h1='A website that <em>brings in business.</em>',
 lede='Fast, modern websites that explain clearly what you do, look great on every phone and turn visitors into enquiries.',
 wins=['Loads fast on any phone','Found on Google','Easy for you to update'],
 deliver=[('Company websites','A professional site that tells your story, shows your products and services and builds trust.'),
  ('Product catalogues','Organised product pages with photos, specifications and enquiry buttons.'),
  ('Landing pages','Focused pages for campaigns, launches and ads that are built to convert.'),
  ('E-commerce','Online stores with payments, order tracking and inventory linked to your systems.'),
  ('SEO and speed','Clean code, fast loading and search-friendly structure so customers find you.'),
  ('Content management','Update text, photos and products yourself, without calling a developer.')],
 steps=[('Brief','We learn about your business, customers and goals.'),('Design','You see the design for key pages before we build.'),('Build','We develop, write or polish content and connect enquiry forms.'),('Launch','We go live, set up analytics and train you to update it.')],
 uses=[('Manufacturers','A product catalogue that sends enquiries straight to the sales team.'),('Service businesses','Clear service pages with WhatsApp and call buttons on every page.'),('Retail','An online store linked to the same stock as the shop.'),('Startups','A launch site that explains the product and collects early sign-ups.')],
 tech=['HTML and CSS','React','Next.js','WordPress','Shopify','Google Analytics','Search Console','Cloudflare'],
 faqs=[('How long does a website take?','A company website typically takes two to four weeks, depending on the number of pages and how ready the content is.'),('Can you write the content?','Yes. We can write or polish text and arrange product photography if needed.'),('Do you provide hosting and domain?','Yes. We can host the site, set up your domain and business email, and keep everything updated.')]),
dict(slug='web-applications', key='webapp', title='Web applications', h1='Software built around <em>how you work.</em>',
 lede='Browser-based applications made for your process, usable from any computer or phone, with secure logins for every role.',
 wins=['One source of truth','Works on any device','Grows with your business'],
 deliver=[('Customer and vendor portals','Let customers track orders and download invoices, and let vendors update dispatch details themselves.'),
  ('CRM and sales tools','Track leads, quotes, follow-ups and orders in one place, built for how your team sells.'),
  ('Booking and order systems','Online booking, order taking and scheduling linked to your stock and staff.'),
  ('Dashboards','Live dashboards that show owners and managers what is happening right now.'),
  ('Roles and permissions','Secure logins where each person sees and edits only what their role allows.'),
  ('Integrations and APIs','Connect the app to accounting, payment, email, WhatsApp and other software you use.')],
 steps=[('Discover','We map your users, screens and data.'),('Design','Clickable screen designs you can try before we code.'),('Build in stages','Working software every one to two weeks, starting with the most useful part.'),('Launch and support','We go live, move your old data across and keep improving.')],
 uses=[('Distribution','A dealer portal where dealers place orders and see their outstanding balance.'),('Manufacturing','A job-card system that tracks each order through production stages.'),('Education','An admissions and fee management system for staff and parents.'),('Services','A field-job system that assigns work and records completion with photos.')],
 tech=['React','Next.js','Node.js','Python','PostgreSQL','MySQL','REST APIs','Docker'],
 faqs=[('Why not just use off-the-shelf software?','Ready-made software is great when it fits. When it forces you to change how you work or needs many workarounds, a custom app is often simpler and cheaper over time.'),('Who owns the code?','You do. You get the source code and full access to your data.'),('Can it work on phones?','Yes. Every web app we build is responsive, and we can add a mobile app later if needed.')]),
dict(slug='mobile-desktop-apps', key='app', title='Mobile & desktop apps', h1='Apps your team and customers <em>love to use.</em>',
 lede='Android, iOS and Windows apps for staff in the field, on the shop floor or for your customers, designed to be simple and fast.',
 wins=['Works offline','Notifications that get attention','Simple for every user'],
 deliver=[('Field and sales apps','Sales visits, orders, collections and site reports captured on the phone with GPS and photos.'),
  ('Customer apps','Ordering, loyalty, bookings and support in an app with your brand on it.'),
  ('Shop-floor and warehouse apps','Barcode and QR scanning for stock, production and dispatch on rugged phones or tablets.'),
  ('Windows desktop software','Desktop tools for billing counters, machines and offices that need to work without the internet.'),
  ('Offline mode with sync','Work continues without a network and syncs automatically when the connection returns.'),
  ('Push notifications','Timely alerts for new orders, approvals, offers and reminders.')],
 steps=[('Plan','We define users, key screens and which devices you need.'),('Prototype','A clickable prototype you can try on your phone.'),('Build and test','We build for Android, iOS or Windows and test with real users.'),('Publish','We publish to the Play Store and App Store, or install on your devices.')],
 uses=[('Sales teams','Reps take orders at the shop and the warehouse sees them instantly.'),('Warehouses','Staff scan barcodes to receive, move and dispatch goods.'),('Service companies','Technicians close jobs with photos and customer signatures.'),('Retail brands','Customers order again in two taps and get offer notifications.')],
 tech=['Flutter','React Native','Kotlin','Swift','.NET','SQLite','Firebase','Barcode and QR'],
 faqs=[('Android, iOS or both?','We usually build one app that runs on both using Flutter or React Native, which saves time and cost.'),('Can the app work without internet?','Yes. We design offline mode so work is saved on the device and synced later.'),('Will you publish it to the app stores?','Yes, we handle Play Store and App Store submission and updates.')]),
dict(slug='data-server-management', key='data', title='Data & server management', h1='Your daily data, <em>organised and safe.</em>',
 lede='Custom apps that maintain your daily records and keep company data in one secure place, on your own servers or in the cloud.',
 wins=['Enter once, use everywhere','Role-based access','Nothing lost, ever'],
 deliver=[('Daily record systems','Replace registers and scattered spreadsheets for inventory, production, attendance, dispatch and more.'),
  ('Central database','One clean, structured database that every department and app reads from.'),
  ('Dashboards and reports','Owner and manager dashboards with daily, weekly and monthly reports generated automatically.'),
  ('Server setup and management','Set-up, security hardening, updates and monitoring of your office or cloud servers.'),
  ('Access control and audit trails','Each user sees only what they need, and every change is recorded with who made it and when.'),
  ('Data migration and cleanup','Move years of old spreadsheets and software data into the new system, cleaned and de-duplicated.')],
 steps=[('Audit your data','We list where your data lives today and who uses it.'),('Design the structure','We design one clean data model for the whole company.'),('Build and migrate','We build the screens and reports, then move your old data in.'),('Secure and maintain','Backups, access control and updates are handled every month.')],
 uses=[('Manufacturing','Raw material, production and finished goods tracked in one system.'),('HR','Attendance, leave and payroll inputs collected in one place.'),('Trading','Stock across godowns visible live to sales and purchase teams.'),('Management','Owners see yesterday\'s numbers on their phone every morning.')],
 tech=['PostgreSQL','MySQL','SQL Server','Linux servers','Windows Server','Power BI','Metabase','Automated backups'],
 faqs=[('Can we keep the server in our office?','Yes. We can set up and manage an office server, a cloud server, or both with automatic sync.'),('What happens to our old Excel files?','We clean and import them, so your history is available in the new system from day one.'),('How do you keep the data secure?','Role-based logins, encrypted connections, regular updates, off-site backups and an audit trail of changes.')]),
dict(slug='growth-support', key='grow', title='Growth & support', h1='We stay after launch, <em>and help you grow.</em>',
 lede='Ongoing care for your website, apps and systems: monitoring, fixes, updates, training and new features as your business changes.',
 wins=['One team that knows your system','Fast response when it matters','Steady improvements'],
 deliver=[('Maintenance and security updates','Regular updates to software, servers and plugins so everything stays secure and stable.'),
  ('Monitoring and backups','We watch uptime and backups and act before small problems become big ones.'),
  ('Performance and SEO','Speed improvements and search optimisation to keep your website competitive.'),
  ('New features','A monthly allowance for improvements and new features your team asks for.'),
  ('Training','Onboarding for new staff and refresher sessions when features change.'),
  ('Technology advice','A trusted partner to review new tools, vendors and ideas before you spend on them.')],
 steps=[('Health check','We review your current systems and fix urgent issues.'),('Choose a plan','Pick the level of support and response time you need.'),('Monthly care','Updates, monitoring, backups and small improvements every month.'),('Quarterly review','We meet to review performance and plan what to improve next.')],
 uses=[('Growing companies','New features are added each month as processes evolve.'),('Busy owners','One number to call for anything related to technology.'),('Seasonal businesses','Systems are checked and scaled before peak season.'),('Teams with turnover','New staff are trained quickly on the systems.')],
 tech=['Uptime monitoring','Error tracking','Automated backups','Google Analytics','Search Console','Ticketing','WhatsApp support','Monthly reports'],
 faqs=[('Do you support systems you did not build?','Yes, after a health check we can take over support for most websites and business apps.'),('How fast do you respond?','Response times depend on the plan you choose, with faster response for critical issues.'),('Is there a long contract?','Support is monthly or yearly, and we keep it flexible.')]),
]

CSS = r'''/* Shared styles for service pages. VOICE/IDEA follow the home page: warm black, stone, brick, ember; Schibsted Grotesk */
:root{color-scheme:light dark;--bg:light-dark(#07110e,#e6dcc6);--ink:light-dark(#e6dcc6,#0f1d18);--mute:light-dark(#a7b2ab,#6f7d76);--panel:light-dark(#ffffff,#e6dcc6);--line:light-dark(#22342c,#e6dcc6);--brick:light-dark(#e0a24a,#7d8a83);--ember:#8a6a36;--dark:#ece4d2;--dk2:#e6dcc6;--dkline:#d9c9a6;--on:#0f1d18;--onm:#6f7d76;--soft:light-dark(#0f1d18,#e6dcc6)}
:root[data-theme=light]{color-scheme:light}
:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
html{scroll-behavior:smooth;scroll-padding-top:76px}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 "Schibsted Grotesk",system-ui,-apple-system,"Segoe UI",sans-serif;overflow-x:clip}
a{color:inherit}
button,input,select,textarea{font:inherit}
h1,h2,h3{font-weight:800;letter-spacing:-.02em;line-height:1.05;margin:0;text-wrap:balance}
h1{font-size:clamp(40px,6vw,76px);font-weight:900;letter-spacing:-.035em}
h1 em{font-style:normal;color:var(--ember)}
h2{font-size:clamp(28px,3.6vw,44px)}
h3{font-size:20px;line-height:1.2;letter-spacing:-.01em}
p{margin:0}
.wrap{max-width:1240px;margin:0 auto}
.band{padding-block:clamp(52px,7vw,100px);padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}
.lede{font-size:clamp(17px,1.6vw,20px);color:var(--mute);max-width:60ch}
.dark{background:var(--dark);color:var(--on)}
.dark .lede{color:var(--onm)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:48px;padding:0 22px;border-radius:999px;font-weight:600;font-size:16px;text-decoration:none;border:1.5px solid currentColor;background:transparent;color:inherit;transition:transform .15s,box-shadow .15s;white-space:nowrap}
.btn:hover{transform:translateY(-2px)}
.btn.solid{background:var(--brick);border-color:var(--brick);color:#fff}
.btn.solid:hover{box-shadow:0 10px 30px -10px var(--brick)}
:focus-visible{outline:3px solid var(--ember);outline-offset:3px}
.head{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:20px 64px;align-items:end;margin-bottom:clamp(28px,4vw,48px)}
.nav{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--dark) 88%,transparent);backdrop-filter:blur(10px);color:var(--on);border-bottom:1px solid var(--dkline)}
.nav .wrap{display:flex;align-items:center;gap:20px;min-height:68px;padding-inline:max(5vw,16px)}
.logo{display:flex;align-items:center;text-decoration:none;flex:none}
.links{display:flex;gap:2px;margin-left:auto;overflow-x:auto;scrollbar-width:none}
.links a{flex:none;text-decoration:none;padding:10px 12px;border-radius:8px;font-weight:500;color:var(--onm)}
.links a:hover,.links a[aria-current]{color:var(--on);background:var(--dk2)}
.nav .btn{min-height:42px;padding:0 18px}
.crumb{font-size:15px;color:var(--onm);margin-bottom:22px}
.crumb a{color:var(--onm)}
.crumb a:hover{color:var(--on)}
.hero{position:relative;overflow:hidden}
.hero::before{content:"";position:absolute;inset:auto -10% -45% -10%;height:85%;background:radial-gradient(ellipse at 60% 30%,color-mix(in srgb,var(--brick) 38%,transparent),transparent 65%);pointer-events:none}
.hero .wrap{position:relative;display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:32px clamp(24px,5vw,80px);align-items:center}
.hero-txt{display:grid;gap:22px}
.actions{display:flex;flex-wrap:wrap;gap:12px}
.wins{display:flex;flex-wrap:wrap;gap:8px;margin:0;padding:0;list-style:none}
.wins li{padding:8px 14px;border-radius:999px;background:var(--dk2);border:1px solid var(--dkline);font-weight:600;font-size:15px}
.orb{position:relative;aspect-ratio:1;width:min(100%,440px);justify-self:center}
.orb svg.rings{position:absolute;inset:0;width:100%;height:100%}
.orb .core{position:absolute;inset:27%;border-radius:50%;background:radial-gradient(circle at 35% 30%,#7d8a83,#d9a650);display:grid;place-items:center;box-shadow:0 0 0 14px rgba(220,220,225,.18),0 30px 80px -20px rgba(180,180,188,.7);color:#fff}
.orb .core svg{width:48%;height:48%}
.spin{transform-origin:200px 200px;animation:spin 40s linear infinite}
.spin.r{animation-duration:60s;animation-direction:reverse}
@keyframes spin{to{transform:rotate(360deg)}}
.grid3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:26px;display:grid;gap:10px;align-content:start;transition:transform .2s,border-color .2s,box-shadow .2s}
.card:hover{transform:translateY(-4px);border-color:var(--brick);box-shadow:0 22px 40px -28px rgba(0,0,0,.5)}
.card .n{width:40px;height:40px;border-radius:12px;background:var(--soft);color:var(--brick);display:grid;place-items:center;font-weight:800}
.card p{color:var(--mute)}
.route{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));position:relative}
.route::before{content:"";position:absolute;left:10px;right:10px;top:21px;height:3px;background:repeating-linear-gradient(90deg,var(--brick) 0 14px,transparent 14px 22px)}
.step{position:relative;padding-right:24px}
.dot{width:44px;height:44px;border-radius:50%;background:var(--brick);color:#fff;display:grid;place-items:center;font-weight:800;margin-bottom:18px;box-shadow:0 0 0 6px var(--dark);position:relative}
.step h3{margin-bottom:8px}
.step p{color:#6f7d76;font-size:15px}
.uses{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0;border-top:2px solid var(--ink)}
.uses div{display:grid;grid-template-columns:minmax(0,200px) minmax(0,1fr);gap:20px;padding:20px 0;border-bottom:1px solid var(--line)}
.uses div:nth-child(odd){padding-right:32px}
.uses b{font-size:18px}
.uses p{color:var(--mute)}
.tech{display:flex;flex-wrap:wrap;gap:10px;margin-top:28px}
.tech span{padding:10px 16px;border-radius:999px;background:var(--panel);border:1px solid var(--line);font-weight:600}
.partner{margin-top:28px;background:var(--dark);color:var(--on);border-radius:20px;padding:clamp(22px,3vw,32px);display:flex;flex-wrap:wrap;gap:16px 32px;align-items:center;justify-content:space-between}
.partner p{color:var(--onm);max-width:62ch}
.partner b{color:var(--on)}
.faq{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:clamp(24px,4vw,64px)}
details{border-top:1px solid var(--line)}
details:last-child{border-bottom:1px solid var(--line)}
summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:16px;align-items:center;padding:18px 0;font-weight:700;font-size:18px}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";font-size:26px;color:var(--brick);font-weight:500;flex:none;transition:transform .2s}
details[open] summary::after{transform:rotate(45deg)}
details p{color:var(--mute);padding:0 0 18px;max-width:64ch}
.cta{background:var(--brick);color:#fff}
.cta .wrap{display:flex;flex-wrap:wrap;gap:24px 48px;align-items:center;justify-content:space-between}
.cta p{color:#e6dcc6;font-size:18px;margin-top:12px;max-width:52ch}
.cta .btn{background:#0d1a16;color:var(--brick);border-color:#fff}
.others{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.others a{display:flex;align-items:center;gap:12px;padding:14px 16px;border-radius:14px;background:var(--panel);border:1px solid var(--line);text-decoration:none;font-weight:600;transition:border-color .2s,transform .2s}
.others a:hover{border-color:var(--brick);transform:translateY(-2px)}
.others svg{width:24px;height:24px;color:var(--brick);flex:none}
footer{background:var(--dark);color:var(--onm);font-size:15px}
footer .wrap{display:flex;flex-wrap:wrap;gap:16px 40px;justify-content:space-between;align-items:center}
footer nav{display:flex;flex-wrap:wrap;gap:6px 20px}
footer a{text-decoration:none}
footer a:hover{color:var(--on)}
@media(max-width:980px){.grid3{grid-template-columns:repeat(2,minmax(0,1fr))}.others{grid-template-columns:repeat(2,minmax(0,1fr))}.route{grid-template-columns:minmax(0,1fr);gap:24px}.route::before{left:20px;right:auto;top:10px;bottom:10px;width:3px;height:auto;background:repeating-linear-gradient(180deg,var(--brick) 0 14px,transparent 14px 22px)}.step{display:grid;grid-template-columns:44px minmax(0,1fr);gap:0 18px}.step .dot{grid-row:span 2;margin:0}.uses{grid-template-columns:minmax(0,1fr)}.uses div:nth-child(odd){padding-right:0}}
@media(max-width:860px){.hero .wrap,.head,.faq{grid-template-columns:minmax(0,1fr)}.links{display:none}.nav .btn{margin-left:auto}.orb{width:min(70%,300px);order:-1}}
@media(max-width:600px){.grid3,.others{grid-template-columns:minmax(0,1fr)}.uses div{grid-template-columns:minmax(0,1fr);gap:4px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}.spin{animation:none}.card,.btn,.others a{transition:none}}
/* classic navy & gold overrides */
/* liquid grey */
:root{--grey:#c8963e;--grey-ink:#e0a24a;--liquid:linear-gradient(115deg,#8a6a36 0%,#ffd28a 18%,#fff0c8 32%,#c8963e 48%,#16261f 64%,#8a6a36 82%,#ffd28a 100%)}
@keyframes liquid{0%{background-position:0% 50%}100%{background-position:200% 50%}}
.btn.solid,.dot{background:var(--liquid);background-size:200% 100%;animation:liquid 7s linear infinite;border-color:transparent;color:#ece4d2}
.btn.solid:hover{box-shadow:0 10px 30px -10px #c8963e}
h1 em{background:var(--liquid);background-size:200% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:liquid 7s linear infinite}
@media(prefers-reduced-motion:reduce){.btn.solid,.dot,h1 em{animation:none}}
.cta{background:var(--liquid);background-size:200% 100%;animation:liquid 7s linear infinite}
.orb .core{background:var(--liquid);background-size:200% 100%;animation:liquid 7s linear infinite}
/* light & rich */
:root{color-scheme:light;--bg:#07110e;--ink:#e6dcc6;--mute:#a7b2ab;--panel:#ffffff;--line:#22342c;--brick:#e0a24a;--ember:#d9a650;--dark:#0f1d18;--dk2:#ffffff;--dkline:#22342c;--on:#ece4d2;--onm:#a7b2ab;--soft:#0f1d18}
:root[data-theme=dark],:root[data-theme=light]{color-scheme:light}
.nav{background:color-mix(in srgb,#ffffff 90%,transparent);border-bottom-color:#22342c}
.hero{background:linear-gradient(180deg,#0f1d18 0%,#0f1d18 70%,#07110e 100%)}
.crumb,.crumb a{color:#a7b2ab}
.wins li{background:#0d1a16;border-color:#22342c}
.orb svg.rings g[stroke]{stroke:#6f7d76}
section.dark:not(.hero){background:#ece4d2;color:#0f1d18}
section.dark:not(.hero) .lede{color:#6f7d76}
section.dark:not(.hero) .step p{color:#6f7d76}
.dot{box-shadow:0 0 0 6px #ece4d2}
.partner{background:#ece4d2;color:#0f1d18}
.partner p{color:#6f7d76}
.partner b{color:#fff}
footer{background:#ece4d2;color:#6f7d76}
footer a:hover{color:#fff}
.btn.solid{background:#c8963e;border-color:#c8963e;color:#ece4d2}
.btn.solid:hover{box-shadow:0 10px 30px -10px #c8963e}
.dot{color:#ece4d2;background:#c8963e}
.cta{background:#c8963e;color:#ece4d2}
.cta .btn{background:#ece4d2;color:#fff;border-color:#ece4d2}
.orb .core{color:#ece4d2}
/* no dark themes: everything light */
section.dark:not(.hero){background:#11201a;color:#ece4d2}
section.dark:not(.hero) .lede{color:#a7b2ab}
section.dark:not(.hero) .step p{color:#a7b2ab}
.dot{box-shadow:0 0 0 6px #11201a}
.partner{background:#0d1a16;color:#ece4d2;border:1px solid #24382f}
.partner p{color:#a7b2ab}
.partner b{color:#ece4d2}
footer{background:#11201a;color:#a7b2ab;border-top:1px solid #24382f}
footer a:hover{color:#ece4d2}
h1 em{background-image:linear-gradient(115deg,#d9a650 0%,#b9a27a 25%,#b9a27a 50%,#7d8a83 75%,#d9a650 100%)}
/* smooth fonts and graphics */
html{-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale;text-rendering:optimizeLegibility}
body{font-family:"Hanken Grotesk",system-ui,-apple-system,"Segoe UI",sans-serif;letter-spacing:0}
h1,h2,h3,h4,.tp-title,.big{font-family:"Newsreader",Georgia,"Times New Roman",serif;letter-spacing:-.015em}
h1,h2,h3,h4,.tp-title{font-weight:500!important}
.logo{font-family:"Hanken Grotesk",sans-serif}
h1{font-weight:700}
h2,h3,.tp-title{font-weight:700}
b,strong{font-weight:650}
svg{shape-rendering:geometricPrecision}
a,button,.btn,.chip,.tab,.card,.co-art,.tp-grid article,.tp-steps li,input,select,textarea{transition:background-color .35s cubic-bezier(.22,.8,.24,1),color .35s cubic-bezier(.22,.8,.24,1),border-color .35s cubic-bezier(.22,.8,.24,1),box-shadow .45s cubic-bezier(.22,.8,.24,1),transform .45s cubic-bezier(.22,.8,.24,1)}
.btn:hover,.card:hover,.tp-grid article:hover{transform:translateY(-3px)}
.tp-grid article:hover{box-shadow:0 18px 36px -24px rgba(15,37,64,.28);border-color:#c8963e}
.card,.tpanel,.chat,.co,.panel,.detail,.tp-grid article,.tp-steps li{box-shadow:0 1px 2px rgba(15,37,64,.04),0 12px 32px -22px rgba(15,37,64,.22)}
.tpanel{animation:tpin .6s cubic-bezier(.22,.8,.24,1)}
@keyframes tpin{from{opacity:0;transform:translateY(14px) scale(.995)}to{opacity:1;transform:none}}
@keyframes liquid{0%{background-position:0% 50%}50%{background-position:100% 50%}100%{background-position:0% 50%}}
.btn.solid,.chip[aria-pressed=true],.m.you,.dot,.contact,.c2,.hero h1 em,.tab[aria-selected=true],.tp-steps span{animation-duration:12s;animation-timing-function:ease-in-out}
.net .spoke{transition:opacity .5s ease,stroke-width .5s ease}
.net .node circle.r{transition:fill .5s ease,stroke .5s ease}
@keyframes pulse{0%{opacity:.6;transform:scale(1)}100%{opacity:0;transform:scale(1.9)}}
.net .node.on .pulse{animation:pulse 2.6s cubic-bezier(.22,.8,.24,1) infinite}
.m{animation:msgin .45s cubic-bezier(.22,.8,.24,1)}
@keyframes msgin{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
input[type=range]::-webkit-slider-thumb{transition:transform .25s ease}
input[type=range]:active::-webkit-slider-thumb{transform:scale(1.12)}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{transition:none !important;animation:none !important}}
'''

def rings():
    ticks = ''.join(f'<line x1="200" y1="14" x2="200" y2="{24 if i%5 else 32}" transform="rotate({i*6} 200 200)"/>' for i in range(60))
    dots = ''.join(f'<circle cx="200" cy="58" r="{7 if i==0 else 5}" fill="{"#c8963e" if i%2==0 else "#ece4d2"}" transform="rotate({i*60} 200 200)"/>' for i in range(6))
    return (f'<svg class="rings" viewBox="0 0 400 400" aria-hidden="true">'
            f'<g class="spin" stroke="#d9c9a6" stroke-width="2">{ticks}</g>'
            f'<circle cx="200" cy="200" r="142" fill="none" stroke="#d9c9a6" stroke-width="2" stroke-dasharray="4 10"/>'
            f'<g class="spin r"><circle cx="200" cy="200" r="142" fill="none" stroke="#8a6a36" stroke-width="3" stroke-dasharray="120 800" stroke-linecap="round"/>{dots}</g></svg>')

def e(t): return html.escape(t, quote=False)

def page(s):
    others = ''.join(f'<a href="{o["slug"]}.html">{svg(o["key"])}<span>{e(o["title"])}</span></a>' for o in S if o is not s)
    partner = ''
    if s.get('partner'):
        n, u, t = s['partner']
        partner = f'<div class="partner"><p><b>Recommended partner.</b> {e(t)}</p><a class="btn" href="{u}" target="_blank" rel="noopener">Visit {e(n)} <span aria-hidden="true">↗</span></a></div>'
    plain = re.sub('<[^>]+>', '', s['h1'])
    search = f'{s["title"]} service page of The Doron website: {plain} Lists what is delivered, the four-step process, example uses by industry, tools used and common questions, with a call to book a free consultation. Warm black and stone design with a brick-red accent.'
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(s["title"])} | The Doron</title>
<meta name="claude:search" content="{html.escape(search)}">
<meta name="description" content="{html.escape(s["lede"])}">
<link rel="icon" type="image/png" sizes="32x32" href="../images/favicon-32.png">
<link rel="apple-touch-icon" href="../images/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,400;6..72,500;6..72,600&family=Hanken+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="services.css">
</head>
<body>
<header class="nav"><div class="wrap">
<a class="logo" href="../index.html" aria-label="The Doron home">{logo("dcutNav",40)}</a>
<nav class="links" aria-label="Main"><a href="../services.html">Services</a><a href="../services.html#tab-ai">AI demo</a><a href="../services.html#tab-auto">Savings</a><a href="../partners.html">Partners</a><a href="../faq.html">FAQ</a><a href="../contact.html">Contact</a></nav>
<a class="btn solid" href="../contact.html">Start a project</a>
</div></header>
<main>
<section class="band dark hero"><div class="wrap">
<div class="hero-txt">
<p class="crumb"><a href="../index.html">Home</a> / <a href="../services.html">Services</a> / {e(s["title"])}</p>
<h1>{s["h1"]}</h1>
<p class="lede">{e(s["lede"])}</p>
<ul class="wins">{''.join(f"<li>{e(w)}</li>" for w in s["wins"])}</ul>
<div class="actions"><a class="btn solid" href="../contact.html">Book a free consultation</a><a class="btn" href="#deliver">What we deliver</a></div>
</div>
<div class="orb" aria-hidden="true">{rings()}<div class="core">{svg(s["key"], sw=1.6)}</div></div>
</div></section>

<section class="band" id="deliver"><div class="wrap">
<div class="head"><h2>What we deliver</h2><p class="lede">Every project is shaped around your business. These are the {e(s["title"].lower())} services clients ask us for most.</p></div>
<div class="grid3">{''.join(f'<article class="card"><span class="n">{i+1}</span><h3>{e(t)}</h3><p>{e(d)}</p></article>' for i,(t,d) in enumerate(s["deliver"]))}</div>
{partner}
</div></section>

<section class="band dark"><div class="wrap">
<div class="head"><h2>How we work</h2><p class="lede">Four clear steps, with something you can see and test at each one.</p></div>
<div class="route">{''.join(f'<div class="step"><div class="dot">{i+1}</div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i,(t,d) in enumerate(s["steps"]))}</div>
</div></section>

<section class="band"><div class="wrap">
<div class="head"><h2>Where it helps</h2><p class="lede">Examples of how businesses like yours use {e(s["title"].lower())}.</p></div>
<div class="uses">{''.join(f'<div><b>{e(t)}</b><p>{e(d)}</p></div>' for t,d in s["uses"])}</div>
<div class="tech" aria-label="Tools and technologies">{''.join(f"<span>{e(t)}</span>" for t in s["tech"])}</div>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap faq">
<div><h2>Questions about {e(s["title"].lower())}</h2></div>
<div>{''.join(f'<details{" open" if i==0 else ""}><summary>{e(q)}</summary><p>{e(a)}</p></details>' for i,(q,a) in enumerate(s["faqs"]))}</div>
</div></section>

<section class="band cta"><div class="wrap">
<div><h2>Let’s talk about {e(s["title"].lower())}</h2><p>Tell us what you need. The first consultation is free, and you get a clear plan and quote before any work starts.</p></div>
<a class="btn" href="../contact.html">Start a project</a>
</div></section>

<section class="band"><div class="wrap">
<h2 style="margin-bottom:24px">Explore other services</h2>
<div class="others">{others}</div>
</div></section>
</main>
<footer class="band" style="padding-block:36px"><div class="wrap">
<a class="logo" href="../index.html" aria-label="The Doron home">{logo("dcutFoot",44)}</a>
<nav aria-label="Footer"><a href="../services.html">Services</a><a href="../services.html#tab-ai">AI demo</a><a href="../partners.html">Partners</a><a href="../faq.html">FAQ</a><a href="../contact.html">Contact</a></nav>
<span>© 2026 The Doron. All rights reserved.</span>
</div></footer>
</body>
</html>
'''

CIRCUIT = r'''/* circuit-board theme everywhere (2026-12-10): dark soldermask ground with a dot grid, copper and amber accents, cream text */
:root{--liquid:linear-gradient(115deg,#b07d2e 0%,#e0a24a 18%,#ffd28a 32%,#c8963e 48%,#f3c46e 64%,#a8742a 82%,#e0a24a 100%);--pcb:#07110e;--pcb2:#0d1a16;--pcb3:#11201a;--cu:#c8963e;--amber:#ffb347;--cream:#ece4d2;--dim:#a7b2ab;--trace:rgba(200,150,62,.22)}
html,body{background:#07110e !important;color:var(--cream)}
body{background-image:radial-gradient(rgba(120,190,160,.07) 1px,transparent 1px) !important;background-size:16px 16px !important}
.nav{background:rgba(7,17,14,.9) !important;border-bottom:1px solid var(--trace) !important}
.links a{color:var(--dim)}
.links a:hover{color:var(--cream);background:var(--pcb3)}
.marq{background:#0b1813 !important;border-color:var(--trace) !important}
.marq-in{color:var(--dim)}
.marq-in span::after{background:var(--cu)}
.card,.co,.app,.tabs,.tp-panel,.panel,.cell,.chat,form,details,.tp-grid article,.tp-steps li,.side-card,.tp-side>div{background:var(--pcb2) !important;border-color:var(--trace) !important;color:var(--cream)}
.tp-grid article:hover{border-color:var(--cu) !important;box-shadow:0 0 0 1px rgba(200,150,62,.35),0 18px 36px -24px rgba(0,0,0,.8) !important}
.tp-grid span,.tp-ic,.card .ic,.ai-list i{background:var(--pcb3) !important;color:var(--amber) !important;border-color:var(--trace) !important}
.btn.solid,.tab[aria-selected=true],.m.you,.tp-steps span,.chip[aria-pressed=true]{color:#1a1208 !important}
.btn:not(.solid){color:var(--cream);border-color:rgba(236,228,210,.45)}
.btn:not(.solid):hover{border-color:var(--amber);color:var(--amber)}
.tab{color:var(--dim)}
.tab:hover{color:var(--cream)}
.chip{background:var(--pcb3) !important;border-color:var(--trace) !important;color:var(--cream) !important}
.chip:hover{border-color:var(--cu) !important}
.m.bot{background:var(--pcb3) !important;border-color:var(--trace) !important;color:var(--cream) !important}
input:not([type=range]),select,textarea{background:#0a1612 !important;border-color:rgba(200,150,62,.3) !important;color:var(--cream) !important}
input::placeholder,textarea::placeholder{color:#7d8a83}
input:focus,select:focus,textarea:focus{border-color:var(--amber) !important;outline:none}
.contact{background:#0b1813 !important;animation:none !important;border-top:1px solid var(--trace);border-bottom:1px solid var(--trace);color:var(--cream) !important}
.contact .lede,.contact .reach span{color:var(--dim) !important}
.contact .reach a{color:var(--amber)}
.c2{background:var(--pcb2) !important;animation:none !important;color:var(--cream) !important}
.co-art{background:#0a1612 !important;box-shadow:0 18px 40px -18px rgba(0,0,0,.9) !important}
summary{color:var(--cream)}
summary::after{color:var(--amber) !important}
details p,.lede,.tp-grid p,.tp-steps p,.card p{color:var(--dim) !important}
h1,h2,h3,h4,.tp-title{color:#f6efe0}
.tp-title em,h2 em,.head em{background:none !important;-webkit-text-fill-color:currentColor;color:var(--amber) !important}
a{color:inherit}
.by a,.tp-partner a{color:var(--amber) !important}
footer{background:#050c0a !important;color:var(--dim) !important;border-top:1px solid var(--trace)}
footer a:hover{color:var(--amber)}
.legend{background:rgba(7,17,14,.82)}
::selection{background:rgba(255,179,71,.35);color:#fff}
.tabs,.tp-grid,.tp-steps,*{scrollbar-color:#8a6a36 #0b1813}
::-webkit-scrollbar{height:6px;width:8px;background:#0b1813}
::-webkit-scrollbar-thumb{background:#8a6a36;border-radius:4px}
'''
NAVROW = r'''
/* phone/tablet: nav links as a scrollable row under the logo */
@media(max-width:860px){.nav .wrap{flex-wrap:wrap;row-gap:0;min-height:60px}.nav .links{display:flex;order:3;flex:1 0 100%;margin:0 -7px;padding-bottom:6px;justify-content:space-between}.nav .links a{padding:6px 7px;font-size:13.5px}.nav .links a[href$="tab-auto"]{display:none}html{scroll-padding-top:92px}}'''
open(os.path.join(OUT, 'services.css'), 'w', encoding='utf-8').write(CSS + "\n" + CIRCUIT + NAVROW)
for s in S:
    open(os.path.join(OUT, s['slug'] + '.html'), 'w', encoding='utf-8').write(page(s))
print('wrote', len(S), 'pages to', OUT)

# ---------- data for the home page service tabs ----------
import json
KEYMAP = {s['key']: dict(slug=s['slug'], title=s['title'], h1=s['h1'], lede=s['lede'], wins=s['wins'],
           deliver=s['deliver'], steps=s['steps'], uses=s['uses'],
           partner=list(s['partner']) if s.get('partner') else None) for s in S}
open(os.path.join(OUT, 'tabs-data.js'), 'w', encoding='utf-8').write(
    '// generated by _build/make_services.py\nwindow.DORON_SVC=' + json.dumps(KEYMAP, ensure_ascii=False) + ';\n')
print('wrote tabs-data.js')
