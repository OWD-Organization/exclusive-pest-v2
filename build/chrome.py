# -*- coding: utf-8 -*-
"""Chrome shared by every page: head, utility bar, nav, mobile action bar,
CTA and footer. A single source for all 6 files."""
import re, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TEL   = "+16026006746"
TELD  = "(602) 600-6746"
MAIL  = "hello@exclusivepest.co"
# Absolute base for og:url and og:image. Social crawlers reject relative
# paths, so this has to be a real host. Swap it when the site moves to its
# production domain, and the whole site's link previews follow.
SITE   = "https://exclusive-pest-v2.vercel.app"
SUFFIX = " | Exclusive Pest Solutions"

def head(title, desc, extra_css="", page=None):
    """Reuses the home page's stylesheet verbatim and appends the inner-page
    one, so the system can't drift apart. `page` is this file's own name,
    used for og:url; without it the page would inherit the home page's."""
    src = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    h = src[:src.index("</head>")]
    h = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", h, count=1, flags=re.S)
    h = re.sub(r'(<meta name="description" content=")[^"]*(">)',
               lambda m: m.group(1) + desc + m.group(2), h, count=1)
    # the Open Graph block is copied from index.html with the home page's own
    # values: each one has to be rewritten, or every preview claims to be the home
    og_title = title[:-len(SUFFIX)] if title.endswith(SUFFIX) else title
    h = re.sub(r'(<meta property="og:title" content=")[^"]*(">)',
               lambda m: m.group(1) + og_title + m.group(2), h, count=1)
    h = re.sub(r'(<meta property="og:description" content=")[^"]*(">)',
               lambda m: m.group(1) + desc + m.group(2), h, count=1)
    if page:
        h = re.sub(r'(<meta property="og:url" content=")[^"]*(">)',
                   lambda m: m.group(1) + f"{SITE}/{page}" + m.group(2), h, count=1)
    h = h.replace('EXCLUSIVE PEST SOLUTIONS , about page', 'EXCLUSIVE PEST SOLUTIONS')
    h = h.replace('EXCLUSIVE PEST SOLUTIONS , home, v2 "desert daylight"',
                  'EXCLUSIVE PEST SOLUTIONS\n   System inherited from home v2 "desert daylight".')
    if extra_css:
        i = h.rindex("</style>")
        h = h[:i] + extra_css + h[i:]
    return h + "</head>\n"

def chrome_top(current=None):
    from navpatch import nav_links
    links = nav_links(current, home_anchors=False)
    return f'''<body>

<!-- ===================== UTILITY BAR ===================== -->
<div class="util">
  <div class="shell">
    <div class="util-right">
      <span><span class="stars" aria-hidden="true">★★★★★</span> 4.9 on Google</span>
      <span class="util-hours">Mon to Sat: 7:00 AM to 3:00 PM</span>
      <a class="util-tel" href="tel:{TEL}">{TELD}</a>
    </div>
  </div>
</div>

<!-- ===================== NAV ===================== -->
<header class="nav">
  <div class="shell">
    <a class="brand" href="index.html" aria-label="Exclusive Pest Solutions, home">
      <picture>
        <source srcset="build-assets/logo-word.webp" type="image/webp">
        <img src="build-assets/logo-word.png" alt="Exclusive Pest Solutions" width="560" height="127">
      </picture>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav-links" aria-label="Open menu">
      <span class="nav-toggle-bars" aria-hidden="true"><i></i><i></i><i></i></span>
    </button>
{links}
    <a class="btn" href="#contact">Get your custom quote</a>
  </div>
</header>
'''

def crumbs(trail):
    """trail: list of (text, href or None). The last one is the current page."""
    out = []
    for i, (label, href) in enumerate(trail):
        last = i == len(trail) - 1
        if last:
            out.append(f'      <li aria-current="page">{label}</li>')
        else:
            out.append(f'      <li><a href="{href}">{label}</a></li>')
    return ('<!-- ===================== BREADCRUMBS ===================== -->\n'
            '<nav class="crumbs" aria-label="Breadcrumb">\n  <div class="shell">\n'
            '    <ol>\n' + "\n".join(out) + '\n    </ol>\n  </div>\n</nav>\n')

ACTIONBAR = f'''
<!-- ===================== ACTION BAR (mobile only) ===================== -->
<div class="actionbar" role="group" aria-label="Quick actions">
  <a class="actionbar-tel" href="tel:{TEL}" aria-label="Call {TELD}">
    <svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none"
         stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
      <path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .3 1.9.6 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.1a2 2 0 0 1 2.1-.5c.9.3 1.8.5 2.8.6a2 2 0 0 1 1.7 2z"/>
    </svg>
  </a>
  <a class="btn btn--gold actionbar-cta" href="#contact">Get your custom quote</a>
</div>
'''

SUN = '''  <svg class="sun" viewBox="0 0 200 200" aria-hidden="true">
    <g fill="none" stroke="#2d1c10" stroke-width="5" stroke-linecap="round">
      <path d="M100 8 V30"/><path d="M100 170 V192"/>
      <path d="M8 100 H30"/><path d="M170 100 H192"/>
      <path d="M35 35 L50 50"/><path d="M150 150 L165 165"/>
      <path d="M165 35 L150 50"/><path d="M50 150 L35 165"/>
    </g>
    <circle cx="100" cy="100" r="58" fill="#ffbf40" stroke="#2d1c10" stroke-width="5"/>
  </svg>
'''

def cactus(variant):
    return f'''  <picture class="cactus cactus--{variant}">
    <source srcset="build-assets/cactus-mark2.webp" type="image/webp">
    <img src="build-assets/cactus-mark2.png" alt="" width="520" height="737" loading="lazy" aria-hidden="true">
  </picture>
'''

OWL = '  <img class="hero-owl" src="build-assets/owl-mark.png" alt="" width="448" height="425" aria-hidden="true">\n'

DUNES = '''  <svg class="dunes" viewBox="0 0 1440 150" preserveAspectRatio="none" aria-hidden="true">
    <path d="M0 84 C180 30 300 108 480 72 C660 36 760 100 960 62 C1140 28 1290 84 1440 56 V150 H0 Z" fill="#ffbf40"/>
    <path d="M0 108 C200 68 340 126 540 98 C740 70 880 130 1080 92 C1250 62 1350 108 1440 88 V150 H0 Z" fill="#f67c16"/>
    <path d="M0 132 C240 112 420 146 660 128 C900 110 1080 148 1440 122 V150 H0 Z" fill="#2d1c10"/>
  </svg>
'''

def cta(heading, body, facts=None, creds=False):
    facts = facts or [("Working hours", "Mon to Sat, 7 AM to 3 PM"),
                      ("Sunday", "Emergency service"),
                      ("AZ Dept. of Ag", "License #10150"),
                      ("Google rating", '4.9 <span class="stars" aria-hidden="true">★★★★★</span>')]
    rows = "\n".join(f'      <div class="cta-fact"><span>{a}</span><b>{b}</b></div>' for a, b in facts)
    cr = ''
    return f'''
<!-- ===================== CTA ===================== -->
<section class="cta pad" id="contact">
  <div class="shell cta-grid">
    <div class="stack reveal" style="--s:1.4rem">
      <div>
        <span class="tag tag--paper">Ready to start</span>
        <h2>{heading}</h2>
      </div>
      <div class="prose" style="max-width:52ch">
        <p>{body}</p>
      </div>
      <div class="hero-actions">
        <a class="btn btn--lg btn--paper" href="tel:{TEL}">Call {TELD}</a>
        <a class="btn-link" style="border-bottom-color:var(--c-ink)" href="mailto:{MAIL}">{MAIL}</a>
      </div>{cr}
    </div>
    <div class="cta-facts reveal" style="--d:100ms">
{rows}
    </div>
  </div>
</section>
'''

FOOTER = f'''
<!-- ===================== FOOTER ===================== -->
<footer class="foot">
  <div class="shell foot-top">
    <div>
      <span class="foot-lic">AZ Dept. of Agriculture License #10150</span>
    </div>
    <div>
      <h3>Valley Pest Alerts</h3>
      <p>Get seasonal tips for Phoenix Valley homes.</p>
      <form class="foot-news" method="post" data-endpoint="https://services.leadconnectorhq.com/hooks/KCmBOjUkZa5LiCujjaS1/webhook-trigger/FU3DYIr59YlaGC7tjqF1">
        <label for="nl" style="font-weight:900;font-size:var(--step--2);letter-spacing:var(--tr-label);text-transform:uppercase;color:var(--c-sky)">Email</label>
        <input id="nl" type="email" name="email" placeholder="you@example.com" autocomplete="email" required>
        <div class="olly-hp" aria-hidden="true">
          <label for="nl-web">Website</label>
          <input id="nl-web" name="website" type="text" tabindex="-1" autocomplete="off">
        </div>
        <p class="nl-error" role="alert" hidden></p>
        <button class="btn btn--gold" type="submit">Subscribe</button>
      </form>
      <noscript><p>JavaScript is required to subscribe. Call {TELD}.</p></noscript>
    </div>
  </div>
  <div class="shell foot-grid">
    <div>
      <h3>Quick Links</h3>
      <ul>
        <li><a href="/">Home</a></li>
        <li><a href="/about">About</a></li>
        <li><a href="/#services">Services</a></li>
        <li><a href="/#process">Our Process</a></li>
        <li><a href="#contact">Contact</a></li>
      </ul>
    </div>
    <div>
      <h3>Our Services</h3>
      <ul>
        <li><a href="/scorpion-control">Scorpion Control</a></li>
        <li><a href="/general-pest-control">General Pest Control</a></li>
        <li><a href="/mosquito-control">Eco-Friendly Mosquito Control</a></li>
        <li><a href="/rodent-control">Rodent Control</a></li>
        <li><a href="/ant-control">Ant Control</a></li>
      </ul>
    </div>
    <div>
      <h3>Working Hours</h3>
      <ul>
        <li>Monday to Saturday: 7:00 AM to 5:00 PM</li>
      </ul>
    </div>
    <div>
      <h3>Contact</h3>
      <ul>
        <li>Call Us<br><a href="tel:{TEL}">{TELD}</a></li>
        <li>Email Us<br><a href="mailto:{MAIL}">{MAIL}</a></li>
      </ul>
    </div>
  </div>
  <div class="shell foot-legal">
    <span>© 2026 Exclusive Pest Solutions. All Rights Reserved.</span>
    <span class="sep"><a href="/privacy-policy">Privacy Policy</a></span>
    <span><a href="/terms-of-service">Terms of Service</a></span>
    <span>Made by <a href="https://outworkemdigital.com/" target="_blank" rel="noopener noreferrer">Outwork'em Digital</a></span>
  </div>
</footer>
'''

def scripts():
    """Every closing script from the home page, not just the last one: rindex
    left out the mobile menu and the reveal observer."""
    src = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    i = src.index("</footer>")
    return src[src.index("<script>", i):]

def nodash(s):
    return (s.replace("—", ",").replace("–", ",")
             .replace(" ,", ",").replace(",,", ","))
