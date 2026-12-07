import os, json, html
R = '/home/claude/codera'
EMAIL = 'codera048@gmail.com'

SYM = '<svg class="sym" viewBox="0 0 190 190" aria-hidden="true"><path fill="currentColor" d="M14 0H176Q190 0 190 14V38Q190 52 176 52H64Q50 52 50 66V124Q50 138 64 138H176Q190 138 190 152V176Q190 190 176 190H14Q0 190 0 176V14Q0 0 14 0Z"/><rect x="87" y="73" width="103" height="44" rx="22" fill="var(--bar,#3568F0)"/></svg>'
def logo(): return f'<span class="logo">{SYM}<span class="wm"><b>Codera</b><i>Software Agency</i></span></span>'

FIL = ['All Projects','UI/UX Design','Frontend Development','Backend Development','Full Stack','AI & Automation','Desktop Applications']
P = [
 dict(slug='capsulty', name='Capsulty', sub='Smart Medication Reminder App', type='UI/UX case study · Mobile app', cats=['UI/UX Design'], tags=['Product Design','Mobile Applications'],
  desc='A medication reminder app for older adults and busy professionals, with an accessible interface for managing daily doses.',
  kind='design', link='https://www.behance.net/gallery/258854707/Capsulty-Medicine-Reminder-App-UIUX-Case-Study', ll='View Case Study on Behance', cover='capsulty-cover.webp',
  what='Capsulty is a medicine reminder app designed for older adults and busy professionals. It helps people manage their medications and daily doses through timely reminders and an interface that stays easy to read and use.',
  problem='Missed or confused doses are easy when routines are busy or interfaces are hard to read. The design focuses on clear reminders, readable screens, and simple actions for taking, snoozing, or skipping a dose.',
  feats=['Daily reminders with taken, snooze, and missed states','Medicine details with schedule, pills left, and adherence','Weekly view and dose history','Refill reminder when stock runs low','Light mode, dark mode, and Arabic RTL support'],
  tech=['Research & personas','Empathy mapping','User flows','Visual identity','UI design system'], info=[('Category','UI/UX Design'),('Type','Design case study (not a shipped product)'),('Platform','Mobile app'),('Presented on','Behance')]),
 dict(slug='lingoland', name='LingoLand', sub='Learn. Play. Grow.', type='UI/UX case study · Web platform', cats=['UI/UX Design'], tags=['Product Design','EdTech','Web Platform'],
  desc='A gamified English-learning platform for children aged 5–12, with dashboards for students, parents, teachers, and administrators.',
  kind='design', link='https://www.behance.net/gallery/259473333/LingoLand-Learn-Play-Grow?platform=direct', ll='View Case Study on Behance', cover='lingoland-cover.webp',
  what='LingoLand is a gamified English-learning platform for children aged 5–12. It combines interactive games, phonics, AI speaking practice, rewards, and stories, with dedicated dashboards for students, parents, teachers, and administrators.',
  problem='Young learners need practice that feels like play, while parents and teachers need clear ways to follow progress. The design connects all four roles in one platform.',
  feats=['Interactive games and phonics','AI speaking practice','Rewards and stories','Dashboards for students, parents, teachers, and administrators'],
  tech=['Research & personas','Empathy mapping','User journeys','User flows','Wireframes','UI design & design system','Prototyping'], info=[('Category','UI/UX Design'),('Type','Design case study (not a shipped product)'),('Platform','Web platform'),('Context','Code Plus UI/UX Design Internship'),('Presented on','Behance')]),
 dict(slug='dvld', name='DVLD', sub='Driving & Vehicle License Department', type='Desktop application', cats=['Desktop Applications'], tags=['Database'],
  desc='A desktop application for the full driver licensing lifecycle: people, users, tests, licenses, renewals, and detainment.',
  kind='repo', link='https://github.com/moatazX69/DVLD-Project', ll='View on GitHub', cover='dvld-cover.webp',
  what='DVLD is a desktop application for managing the complete driver licensing lifecycle, including people, user accounts, driving tests, local and international licenses, renewals, and license detainment and release.',
  problem='Licensing involves many linked records and steps. DVLD keeps them in one system so each application, test, and license can be tracked from start to finish.',
  feats=['People and user account management','Test types and test appointments','Local and international driving licenses','License renewal','Detain and release license'],
  tech=['SQL Server'], info=[('Category','Desktop Applications'),('Type','Desktop application, v1.0.0'),('Database','SQL Server'),('Source','GitHub repository')],
  gal=[(10,'Login screen'),(9,'Add new person'),(4,'Add new user'),(7,'New local driving license application'),(5,'International license application'),(2,'Renew license application'),(11,'Detain license'),(6,'Release detained license'),(12,'Manage test types'),(3,'Database tables in SQL Server')]),
 dict(slug='complaint-automation', name='Customer Complaint Automation System', sub='n8n · AI Agent · Automation', type='Workflow automation', cats=['AI & Automation'], tags=['Workflow Automation'],
  desc='An n8n workflow that validates complaints, detects duplicates with an AI Agent, routes them to departments, and notifies by Gmail.',
  kind='repo', link='https://github.com/ahmedtarek30/complaint-Form-project-', ll='View on GitHub', cover='complaint-cover.webp',
  what='An automated customer complaint management workflow built with n8n, JavaScript, and an AI Agent. It takes a submission from the complaint form through to resolution.',
  problem='Complaints arrive unevenly, repeat, and need to reach the right team quickly. The workflow removes the manual sorting and keeps a record of every case.',
  feats=['Validates submissions and rejects invalid ones with a log entry','AI-assisted detection of genuine duplicate complaints','Classifies and routes complaints to Finance, Delivery, Quality, Technical, or Customer Support','Handles priorities and escalations','Logs records in Google Sheets and sends Gmail notifications'],
  tech=['n8n','JavaScript','AI Agent','Google Sheets','Gmail'], info=[('Category','AI & Automation'),('Type','Workflow automation'),('Stack','n8n, JavaScript, AI Agent'),('Source','GitHub repository')]),
 dict(slug='sparksmotor', name='SparksMotor', sub='Where Legends Live', type='Website · Live demo', cats=['Frontend Development'], tags=['Web Development'],
  desc='A multi-brand automotive showroom website for hypercars, luxury SUVs, and electric vehicles, with a dark neon-cyan identity.',
  kind='live', link='https://mhyaldynbdalrhmn1-cloud.github.io/STARK-MOTOR/#home', ll='View Live Project', cover='sparksmotor-cover.webp',
  what='A premium multi-brand automotive showroom website featuring hypercars, luxury SUVs, and electric vehicles.',
  problem='A showroom site has to sell the feeling of the cars before the specs. The design uses a full-screen automotive hero and a dark identity with neon-cyan accents.',
  feats=['Full-screen automotive hero','Showroom section','About and contact sections','Booking call to action'],
  tech=['Responsive web design','GitHub Pages (live demo)'], info=[('Category','Frontend Development'),('Type','Website, live demo'),('Hosting','GitHub Pages')]),
 dict(slug='spanish-cafe', name='Spanish Cafe', sub='Crafting the Perfect Spanish Brew', type='Website · Live demo', cats=['Frontend Development'], tags=['Web Development'],
  desc='A responsive website for a premium Spanish café with a warm dark identity, gold accents, and refined serif typography.',
  kind='live', link='https://mhyaldynbdalrhmn1-cloud.github.io/spanish-cafe/', ll='View Live Project', cover='spanish-cafe-cover.webp',
  what='An elegant responsive website for a premium Spanish café.',
  problem='A café site should feel as warm as the room. The design pairs a dark palette and gold accents with a refined serif.',
  feats=['Hero, story, menu, gallery, and contact sections','Warm dark visual identity with gold accents','Responsive layout'],
  tech=['Responsive web design','GitHub Pages (live demo)'], info=[('Category','Frontend Development'),('Type','Website, live demo'),('Hosting','GitHub Pages')]),
 dict(slug='stark-production', name='Stark Production', sub='Smart devices store · Arabic RTL', type='Website · Live demo', cats=['Frontend Development'], tags=['Web Development','Arabic RTL'],
  desc='An Arabic RTL e-commerce landing page for smart devices and electronics, with a modern purple and dark identity.',
  kind='live', link='https://mhyaldynbdalrhmn1-cloud.github.io/Stark/', ll='View Live Project', cover='stark-cover.webp',
  what='An Arabic right-to-left e-commerce landing page for smart devices and electronics.',
  problem='An Arabic storefront needs layout, hierarchy, and type designed for RTL from the start, not mirrored afterwards.',
  feats=['Arabic RTL interface','Product and services sections','About and contact sections','Modern purple and dark visual identity'],
  tech=['Responsive web design','Arabic RTL layout','GitHub Pages (live demo)'], info=[('Category','Frontend Development'),('Type','Website, live demo'),('Language','Arabic (RTL)'),('Hosting','GitHub Pages')]),
 dict(slug='creative-agency', name='Creative Agency', sub='Responsive landing page', type='Website · Live demo', cats=['Frontend Development'], tags=['Web Development'],
  desc='A responsive landing page for a creative agency with hero, portfolio, latest news, call to action, and contact details.',
  kind='live', link='https://hossam942.github.io/creative-agency/', ll='View Live Project', cover='creative-agency-cover.webp',
  what='A responsive landing page for a creative agency.',
  problem='An agency landing page needs to show its work and make contact easy. This one is organized around a hero, portfolio, news, and a contact call to action.',
  feats=['Hero section','Portfolio section','Latest news','Call to action and contact information'],
  tech=['Responsive web design','GitHub Pages (live demo)'], info=[('Category','Frontend Development'),('Type','Website, live demo'),('Hosting','GitHub Pages')]),
 dict(slug='hotel-management', name='Hotel Management System', sub='Rooms · Reservations · Guests', type='Management system', cats=[], tags=['Management Systems'],
  desc='A hotel management application that organizes rooms, reservations, and guest information in one central system.',
  kind='repo', link='https://github.com/mhyaldynbdalrhmn1-cloud/hotel-management-system', ll='View on GitHub', cover='hotel-cover.webp',
  what='A hotel management application designed to organize rooms, reservations, and guest information through a centralized management system.',
  problem='Front-desk work depends on knowing which rooms are free, who is booked, and who is staying. The system brings that into one dashboard.',
  feats=['Room overview','Reservations','Guest information','Dashboard'],
  tech=['Technology stack not yet verified'], info=[('Category','Management Systems'),('Type','Management system'),('Stack','To be confirmed from the repository'),('Source','GitHub repository')]),
]
for i,p in enumerate(P):
    p['i']=i
    if p['kind']=='design': p['note']='This is a design case study and prototype, not a live application.'
    elif p['kind']=='live': p['note']='This is a live demo hosted on GitHub Pages.'
    else: p['note']='The source code is available in the GitHub repository.'

NAV=[('index.html','Home'),('about.html','About'),('services.html','Services'),('process.html','Process'),('portfolio.html','Portfolio'),('contact.html','Contact')]
def head(title,desc,p,og='assets/og.jpg'):
    t=html.escape(title); d=html.escape(desc)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title><meta name="description" content="{d}">
<meta property="og:type" content="website"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:image" content="{p}{og}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0C1F4D"><link rel="icon" href="{p}assets/logo/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Outfit:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}css/style.css"></head>'''
def header(p,act):
    links=''.join(f'<a href="{p}{h}"{" aria-current=page" if h==act else ""}>{n}</a>' for h,n in NAV[1:])
    return f'''<a class="skip" href="#main">Skip to content</a><header class="hd"><div class="wrap hdin"><a href="{p}index.html" aria-label="CODERA home">{logo()}</a>
<button class="mt" aria-expanded="false" aria-controls="nv" aria-label="Menu"><span></span><span></span></button>
<nav id="nv" class="nv" aria-label="Main">{links}<a class="btn sm" href="{p}contact.html">Let’s Talk</a></nav></div></header>'''
def footer(p):
    sv=''.join(f'<li><a href="{p}services.html#{a}">{n}</a></li>' for a,n in SV_LIST)
    nv=''.join(f'<li><a href="{p}{h}">{n}</a></li>' for h,n in NAV)
    return f'''<footer class="ft dark"><div class="wrap fgrid"><div>{logo()}<p class="mut">Your Technology Partner for Startups.<br>From Idea to Digital Product.</p></div>
<div><h4>Pages</h4><ul>{nv}</ul></div><div><h4>Services</h4><ul>{sv}</ul></div>
<div><h4>Contact</h4><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{p}contact.html">Start a conversation</a></li></ul></div></div>
<div class="wrap fb"><span>© 2026 CODERA Software Agency</span><span>Selected work and case studies.</span></div></footer>
<script src="{p}js/main.js" defer></script></body></html>'''
SV_LIST=[('ui-ux','UI/UX Design'),('web','Web Development'),('mobile','Mobile App Development'),('backend','Backend & Software Systems'),('ai','AI & Automation')]
def page(fn,title,desc,body,act=None,p=''):
    out=head(title,desc,p)+f'<body>{header(p,act or fn)}<main id="main">{body}</main>'+footer(p)
    open(f'{R}/{fn}','w').write(out)

def card(p_,pre='',cls=''):
    cats=''.join(f'<span>{c}</span>' for c in p_['cats']+p_['tags'])
    tech=' · '.join(p_['tech'][:3])
    return f'''<article class="pc {cls}" data-cats="{'|'.join(p_['cats'])}"><a href="{pre}projects/{p_['slug']}.html" class="pci"><div class="pim"><img src="{pre}assets/projects/{p_['cover']}" alt="{p_['name']} project cover" width="1600" height="800" loading="lazy"></div>
<div class="pb"><div class="tags">{cats}</div><h3>{p_['name']}</h3><p>{p_['desc']}</p><div class="pf"><small>{tech}</small><span class="lk">View Project</span></div></div></a></article>'''

CTA='''<section class="dark cta"><div class="wrap"><h2>Have an Idea? Let’s Build It Together.</h2><p>Tell us what you want to make. We’ll help you shape it into a product that can be designed, built, and launched.</p><a class="btn lt" href="{p}contact.html">Let’s Talk</a></div></section>'''
STAGES=[('Discovery','Understanding the idea, business needs, target users, and objectives.','Discovery notes and requirements'),
('Planning','Defining requirements, features, priorities, and technical direction.','Scope, assumptions, and milestones'),
('Product Design','Research, user experience, wireframes, interface design, and prototyping.','Flows, wireframes, and a clickable prototype'),
('Development','Building the frontend, backend, database, and required integrations.','Milestone builds for review'),
('Launch & Growth','Testing, deployment, delivery, and continuous improvement.','Accepted delivery and handover')]
SERV=[
('ui-ux','UI/UX Design','Interfaces people understand on the first try.','We research the people who will use your product, map how they move through it, and design interfaces and systems that are clear and consistent.',['User Research','User Flows','Wireframing','Prototyping','Interface Design','Design Systems'],'lingoland-cover.webp','LingoLand web platform case study'),
('web','Web Development','Websites and web apps that load fast and read well.','From a launch-ready landing page to a full web application, built to work on every screen size.',['Business Websites','Landing Pages','Web Applications','Responsive Interfaces'],'sparksmotor-cover.webp','SparksMotor showroom site'),
('mobile','Mobile App Development','Mobile products designed and built together.','We design the product experience for the phone first, then build it as a cross-platform application.',['Mobile Product Design','Application Development','Cross-platform Solutions'],'capsulty-cover.webp','Capsulty mobile app case study'),
('backend','Backend & Software Systems','The systems that keep your product running.','Databases, architecture, and integrations for products that manage real records, such as the licensing system below.',['Database Design','Backend Architecture','Management Systems','API Integration'],'dvld-3.webp','DVLD database tables in SQL Server'),
('ai','AI & Automation','Specific workflows, automated.','We pick a concrete, measurable workflow and automate it, with AI where it genuinely helps.',['AI-powered Solutions','Workflow Automation','AI Agent Integration','Business Process Optimization'],'complaint-cover.webp','Complaint automation workflow')]

# ---------- HOME
sel=''.join(card(P[i],'') for k,i in enumerate([0,1,2,3,4,5]))
svh=''.join(f'<a class="sv" href="services.html#{a}"><h3>{n}</h3><p>{d}</p></a>' for a,n,d,*_ in [(s[0],s[1],s[3]) for s in SERV])
steps=''.join(f'<li><span class="n">{k+1:02d}</span><div><h3>{s[0]}</h3><p>{s[1]}</p></div></li>' for k,s in enumerate(STAGES))
home=f'''<section class="hero dark"><div class="bg" aria-hidden="true"><div><img src="assets/projects/dvld-10.webp" alt="" width="1200" height="800"><img src="assets/projects/dvld-2.webp" alt="" width="1200" height="800"><img src="assets/projects/dvld-5.webp" alt="" width="1200" height="800"></div><div><img src="assets/projects/dvld-12.webp" alt="" width="1200" height="800"><img src="assets/projects/dvld-7.webp" alt="" width="1200" height="800"><img src="assets/projects/dvld-9.webp" alt="" width="1200" height="800"></div></div><div class="wrap hg"><div class="hl"><p class="kick">Software agency for startups</p><h1>Turning Ideas Into Digital Products.</h1>
<p class="lead">We partner with startups and ambitious founders to design, build, and launch digital products that solve real problems.</p>
<div class="acts"><a class="btn" href="portfolio.html">Explore Our Work</a><a class="btn ghost" href="contact.html">Let’s Talk</a></div></div><a class="bgcap" href="projects/dvld.html">DVLD · Desktop application <span>View project</span></a>
</div></section>
<section class="sec"><div class="wrap split"><div><h2>Who we are</h2></div><div><p class="big">CODERA is a software agency and technology partner for startups. We help founders shape an idea, design it, and build it, with one team thinking about the product and the code together.</p><a class="tl" href="about.html">About CODERA</a></div></div></section>
<section class="sec tint"><div class="wrap"><h2>What we do</h2><p class="mut sub">Five services that cover a product from first sketch to working software.</p><div class="svg5">{svh}</div></div></section>
<section class="sec"><div class="wrap"><div class="sh"><div><h2>Selected work</h2><p class="mut">Case studies, websites, and systems we have designed and built.</p></div><a class="tl" href="portfolio.html">All 9 projects</a></div><div class="pg home">{sel}</div></div></section>
<section class="sec dark"><div class="wrap"><h2>Our process</h2><ol class="steps">{steps}</ol><a class="btn lt" href="process.html">See how we work</a></div></section>
<section class="sec"><div class="wrap"><h2>Why CODERA</h2><div class="why"><div><h3>Product first</h3><p>We start from the problem and the person using the product, then choose the simplest solution that works.</p></div><div><h3>Practical collaboration</h3><p>Clear scope, regular reviews, and one point of contact who keeps design and development aligned.</p></div><div><h3>Built to be useful</h3><p>We care about usability, performance, and maintainability, and we are honest about scope and trade-offs.</p></div></div></div></section>'''+CTA.format(p='')
page('index.html','CODERA | Software Agency, Your Technology Partner for Startups','CODERA designs, builds, and launches digital products with startups and founders. From idea to digital product.',home)

# ---------- ABOUT
about=f'''<section class="ph"><div class="wrap"><p class="kick">About</p><h1>A technology partner for startups.</h1><p class="lead">CODERA helps startup teams turn ideas into digital products through product discovery, design, and software development.</p></div></section>
<section class="sec"><div class="wrap split"><h2>Who we are</h2><p class="big">We are a software agency that works alongside founders, not just for them. One coordinated team covers product thinking, UI/UX design, web and mobile development, backend systems, and automation.</p></div></section>
<section class="sec tint"><div class="wrap two"><div class="bx"><h2>Our vision</h2><p>To become a trusted technology partner that empowers businesses and entrepreneurs to innovate, grow, and compete in an increasingly digital world.</p></div><div class="bx"><h2>Our mission</h2><p>To design and develop reliable, scalable, and user-centered digital solutions that help founders and businesses turn challenges and ideas into valuable digital products.</p></div></div></section>
<section class="sec"><div class="wrap"><h2>What makes us different</h2><div class="why"><div><h3>One guided process</h3><p>From discovery to delivery, rather than disconnected tasks handed between separate freelancers.</p></div><div><h3>Design and code together</h3><p>Interface decisions and technical decisions are made in the same conversation, with the end user in mind.</p></div><div><h3>A clear point of contact</h3><p>One person is responsible for communication and coordination throughout the project.</p></div></div></div></section>
<section class="sec dark"><div class="wrap"><h2>Our approach to building digital products</h2><div class="why"><div><h3>Understand first</h3><p>The user, the business goal, and the constraints come before any solution.</p></div><div><h3>Keep it simple</h3><p>We choose the simplest suitable solution and avoid unnecessary complexity.</p></div><div><h3>Be clear about scope</h3><p>Scope, milestones, assumptions, and changes are agreed in writing.</p></div></div></div></section>
<section class="sec"><div class="wrap"><h2>Our work</h2><p class="big">The projects in our portfolio are presented honestly as selected work and case studies. Each page says whether it is a live demo, a repository, or a design case study.</p><a class="btn" href="portfolio.html">Explore Our Work</a></div></section>'''+CTA.format(p='')
page('about.html','About CODERA | Technology Partner for Startups','Learn about CODERA, a software agency helping startups turn ideas into digital products.',about)

# ---------- SERVICES
sec=''
for k,(a,n,h,d,items,img,alt) in enumerate(SERV):
    lis=''.join(f'<li>{x}</li>' for x in items)
    sec+=f'''<section class="sec svs{' tint' if k%2 else ''}" id="{a}"><div class="wrap svr{' rev' if k%2 else ''}"><div><h2>{n}</h2><p class="big">{h}</p><p>{d}</p><ul class="chips">{lis}</ul><a class="btn" href="contact.html">Talk about {n}</a></div><figure class="fig"><img src="assets/projects/{img}" alt="{alt}" loading="lazy" width="1600" height="800"><figcaption>{alt}</figcaption></figure></div></section>'''
page('services.html','Services | CODERA','UI/UX design, web and mobile development, backend systems, and AI automation from CODERA.',f'<section class="ph"><div class="wrap"><p class="kick">Services</p><h1>Design, build, and automate.</h1><p class="lead">Five service lines that cover a product from first sketch to working software.</p></div></section>{sec}'+CTA.format(p=''))

# ---------- PROCESS
tabs=''.join(f'<button role="tab" aria-selected="{"true" if k==0 else "false"}" aria-controls="pp{k}" id="pt{k}"><span>{k+1:02d}</span>{s[0]}</button>' for k,s in enumerate(STAGES))
pans=''.join(f'<div role="tabpanel" id="pp{k}" aria-labelledby="pt{k}"{"" if k==0 else " hidden"}><h2>{s[0]}</h2><p class="big">{s[1]}</p><p class="out"><b>Output</b> {s[2]}</p></div>' for k,s in enumerate(STAGES))
page('process.html','Our Process | CODERA','From discovery to launch: how CODERA turns an idea into a digital product.',f'''<section class="ph"><div class="wrap"><p class="kick">Our process</p><h1>From idea to launch in five stages.</h1><p class="lead">A clear method, agreed milestones, and client reviews along the way.</p></div></section>
<section class="sec"><div class="wrap proc"><div class="tabs" role="tablist" aria-label="Process stages">{tabs}</div><div class="panes">{pans}</div></div></section>
<section class="sec tint"><div class="wrap"><h2>How we keep it on track</h2><div class="why"><div><h3>Scope in writing</h3><p>Deliverables, exclusions, and timeline are agreed before work begins.</p></div><div><h3>Milestone reviews</h3><p>You review approved outputs at each milestone, not only at the end.</p></div><div><h3>Clean handover</h3><p>Files, documentation, and ownership are handed over as agreed.</p></div></div></div></section>'''+CTA.format(p=''))

# ---------- PORTFOLIO
chips=''.join(f'<button class="fc" data-f="{f}" aria-pressed="{"true" if k==0 else "false"}">{f}</button>' for k,f in enumerate(FIL))
grid=''.join(card(p_,'') for k,p_ in enumerate(P))
page('portfolio.html','Portfolio | CODERA','Selected CODERA projects: UI/UX case studies, websites, a desktop application, and an automation workflow.',f'''<section class="ph"><div class="wrap"><p class="kick">Portfolio</p><h1>Selected work and case studies.</h1><p class="lead">Nine projects across design, web, desktop, and automation. Each page states what it is and links to the original.</p></div></section>
<section class="sec pt"><div class="wrap"><div class="fbar" role="group" aria-label="Filter projects">{chips}</div><p class="cnt" aria-live="polite"><span id="cn">{len(P)}</span> projects</p><div class="pg" id="pgrid">{grid}</div><p class="empty" id="em" hidden>No projects in this category yet.</p></div></section>'''+CTA.format(p=''))

# ---------- CONTACT
opts=''.join(f'<option>{n}</option>' for _,n in SV_LIST)+'<option>Not sure yet</option>'
page('contact.html','Contact | CODERA','Have an idea or a product you want to bring to life? Contact CODERA.',f'''<section class="ph"><div class="wrap"><p class="kick">Contact</p><h1>Let’s Build Something Meaningful.</h1><p class="lead">Have an idea, a challenge, or a product you want to bring to life? Let’s talk.</p></div></section>
<section class="sec"><div class="wrap cg"><form id="cf" novalidate><label>Name<input name="name" required autocomplete="name"></label><label>Email<input type="email" name="email" required autocomplete="email"></label>
<label>Company / Project<input name="project"></label><label>Service required<select name="service">{opts}</select></label><label class="full">Message<textarea name="message" rows="6" required></textarea></label>
<button class="btn" type="submit">Send message</button><p class="fs" id="fs" role="status">Sending opens your email app with this message ready to send to {EMAIL}.</p></form>
<aside class="bx"><h2>Prefer email?</h2><p>Write to us directly.</p><p><a class="big" href="mailto:{EMAIL}">{EMAIL}</a></p><p class="mut">Tell us about the idea, who it is for, and what a good first version would do.</p></aside></div></section>''')

# ---------- PROJECT PAGES
for p_ in P:
    gal=''
    if p_.get('gal'):
        gal='<section class="sec tint"><div class="wrap"><h2>Project gallery</h2><div class="gal">'+''.join(f'<figure><img src="../assets/projects/dvld-{n}.webp" alt="DVLD: {c}" loading="lazy"><figcaption>{c}</figcaption></figure>' for n,c in p_['gal'])+'</div></div></section>'
    rel=[q for q in P if q is not p_ and set(q['cats']+q['tags'])&set(p_['cats']+p_['tags'])][:3]
    if len(rel)<3: rel+= [q for q in P if q is not p_ and q not in rel][:3-len(rel)]
    nx=P[(p_['i']+1)%len(P)]
    body=f'''<section class="ph ph2"><div class="wrap"><a class="tl" href="../portfolio.html">Portfolio</a><p class="kick">{p_['type']}</p><h1>{p_['name']}</h1><p class="lead">{p_['sub']}. {p_['desc']}</p></div></section>
<section class="wrap"><figure class="hero-img"><img src="../assets/projects/{p_['cover']}" alt="{p_['name']} cover" width="1600" height="800" fetchpriority="high"></figure></section>
<section class="sec"><div class="wrap two"><div><h2>Overview</h2><p class="big">{p_['what']}</p><p>{p_['problem']}</p><p class="note">{p_['note']}</p></div><div><h2>Key features</h2><ul class="ls">{''.join(f'<li>{f}</li>' for f in p_['feats'])}</ul></div></div></section>
<section class="sec tint"><div class="wrap two"><div><h2>Technologies & tools</h2><ul class="chips">{''.join(f'<li>{t}</li>' for t in p_['tech'])}</ul></div><div><h2>Project information</h2><dl class="info">{''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a,b in p_['info'])}</dl></div></div></section>{gal}
<section class="sec dark cta"><div class="wrap"><h2>{p_['name']}</h2><p>{p_['note']}</p><a class="btn lt" href="{p_['link']}" target="_blank" rel="noopener noreferrer">{p_['ll']}</a></div></section>
<section class="sec"><div class="wrap"><h2>Related projects</h2><div class="pg three">{''.join(card(q,'../') for q in rel)}</div></div></section>
<section class="sec tint"><div class="wrap"><a class="nxt" href="{nx['slug']}.html"><small>Next project</small><b>{nx['name']}</b></a></div></section>'''
    page(f"projects/{p_['slug']}.html",f"{p_['name']} | CODERA Portfolio",p_['desc'],body,act='portfolio.html',p='../')

# ---------- 404
page('404.html','Page not found | CODERA','This page does not exist.','<section class="ph"><div class="wrap"><p class="kick">404</p><h1>This page doesn’t exist.</h1><p class="lead">The link may be old or mistyped.</p><a class="btn" href="/index.html">Back to home</a></div></section>',act='')

# ---------- logos / favicon
open(f'{R}/assets/logo/favicon.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 190 190"><rect width="190" height="190" rx="44" fill="#0C1F4D"/><g transform="translate(40 40) scale(.58)"><path fill="#fff" d="M14 0H176Q190 0 190 14V38Q190 52 176 52H64Q50 52 50 66V124Q50 138 64 138H176Q190 138 190 152V176Q190 190 176 190H14Q0 190 0 176V14Q0 0 14 0Z"/><rect x="87" y="73" width="103" height="44" rx="22" fill="#5C8CFF"/></g></svg>')

CSS=open('/home/claude/style.css').read(); JS=open('/home/claude/main.js').read()
open(f'{R}/css/style.css','w').write(CSS); open(f'{R}/js/main.js','w').write(JS)
open(f'{R}/README.md','w').write('# CODERA website\nStatic HTML/CSS/JS. Deploy on Cloudflare Pages: build command none, output directory `/`.\nRegenerate pages: edit `build.py` and run `python3 build.py`.\nReplace the inline Block C SVG and favicon with the official vector logo exports when available.\n')
os.system(f'cp /home/claude/build.py {R}/build.py')
print('ok')
