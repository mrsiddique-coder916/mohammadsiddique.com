#!/usr/bin/env python3
"""Build the blog from _blog_src/*.html.

Each source file starts with an HTML comment holding a JSON block (title, description,
date, photo, photo_alt, kicker, read, summary, faq) followed by the post body as HTML.
Run from the repository root:  python3 _tools/build_blog.py
It writes blog/<slug>.html, blog/index.html, blog/feed.xml, sitemap.xml and the post list in llms.txt.
A post with "draft": true in its JSON block is skipped. With no published posts, no blog pages are written.
"""
import datetime, glob, html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://1percenthomes.com'
os.chdir(ROOT)

index = open('index.html').read()
VER = re.search(r'css/club\.css\?v=([0-9a-z]+)', index).group(1)
footer = index[index.index('<footer class="foot">'):index.index('</footer>') + 9]
footer = re.sub(r'href="#(savings|included|how|join)"', r'href="../index.html#\1"', footer)
footer = re.sub(r'href="(?!https?:|mailto:|tel:|\.\./|#)([^"]+)"', r'href="../\1"', footer)

HEAD = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#050505">
<meta property="og:type" content="{ogtype}">
<meta property="og:site_name" content="Mohammad Siddique, 1% Homes">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{image}">
<meta name="twitter:card" content="summary_large_image">
{ld}
<link rel="alternate" type="application/rss+xml" title="Mohammad Siddique, 1% Homes: the 1% Club blog" href="{site}/blog/feed.xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:ital,opsz,wght@0,14..32,200..600;1,14..32,200..400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../css/club.css?v={ver}">
<link rel="stylesheet" href="../css/blog.css?v={ver}">
</head>
<body class="benefit-page blog">
<a class="skip" href="#main">Skip to content</a>

<header class="top is-solid" id="top">
  <a href="../index.html" class="brand" aria-label="Mohammad Siddique, home">
    <svg viewBox="0 0 26 30" fill="none" stroke="#c8a45c" stroke-width="1.4" aria-hidden="true"><path d="M2 29V14l11-9 11 9v15"/><path d="M9 29V18h8v11"/><path d="M13 5V1"/></svg>
    <span class="brand-txt"><span>Mohammad Siddique<i>.</i></span><small class="brand-agent">1% Homes &middot; CalDRE #01372236 &middot; FX Realty</small></span>
  </a>
  <button class="menu-btn" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
  <nav class="nav" id="nav" aria-label="Main">
    <a href="../index.html#savings">Savings</a>
    <a href="../index.html#included">Member benefits</a>
    <a href="selling.html" class="nav-opt">Selling</a>
    <a href="index.html" class="nav-opt">Blog</a>
    <a href="../about.html" class="nav-opt">About</a>
    <a href="../contact.html" class="nav-opt">Contact</a>
    <a href="../index.html#join" class="nav-gold">Join the 1% Club</a>
  </nav>
</header>

<main id="main">
'''
TAIL = '''
</main>

{footer}

<script src="../js/club.js?v={ver}" defer></script>
</body>
</html>
'''
DISCLOSE = ('Mohammad Siddique, CalDRE #01372236, FX Realty, CalDRE #02161418. Real estate commissions are not set by law '
            'and are fully negotiable. This article is general information from a licensed agent, not legal, tax or financial advice, '
            'and nothing in it is a guarantee of a sale or a price.')
AUTHOR = {"@type": "Person", "@id": SITE + "/#agent", "name": "Mohammad Siddique", "url": SITE + "/about.html",
          "jobTitle": "Real estate agent", "identifier": "CalDRE #01372236"}

def e(s): return html.escape(s, quote=True)
def savings_top(label, hid, intro=''):
    kick = f'<p class="b-calc-kicker">{e(label)}</p>' if label else ''
    return f'''    <div class="b-calc b-calc-top" id="calculator">
      <div class="b-calc-in">
        {kick}<h1 id="{hid}">Full service for 1%. <span>Keep the difference.</span></h1>
        <div class="b-slide-label"><label for="price-range">Your home's sale price</label><output for="price-range" id="price-out">$750,000</output></div>
        <input type="range" id="price-range" min="200000" max="3000000" step="5000" value="750000" aria-valuetext="$750,000" aria-describedby="calc-note">
      </div>
      <dl class="b-calc-out" aria-live="polite">
        <div><dt>1% Club fee</dt><dd data-out="one">$7,500</dd></div>
        <div><dt>5% commission</dt><dd data-out="five">$37,500</dd></div>
        <div class="b-keep"><dt>You keep</dt><dd data-out="keep">$30,000</dd></div>
      </dl>
      <p id="calc-note">Full service either way: pricing, marketing, showings, negotiation and managing escrow, paid at closing. Escrow and title fees are paid by the seller in either case. The 5% is an example; commissions are not set by law and are fully negotiable.</p>
    </div>
'''

def one_box(p):
    t = BOXES.get(p['slug'])
    if not t:
        return ''
    return f'''  <aside class="post-one" aria-label="What the 1% means here">
    <div class="kicker"><b>1%</b><i></i><span class="label">What the 1% means here</span></div>
    <p class="post-one-text">{e(t)}</p>
    <div class="post-one-figs">
      <div><span>1% Club fee</span><strong>$7,500</strong></div>
      <div><span>5% example</span><strong>$37,500</strong></div>
      <div class="keep"><span>You keep</span><strong>$30,000 more</strong></div>
    </div>
    <p class="post-one-fine">On a $750,000 example sale. Real estate commissions are not set by law and are fully negotiable. <a href="index.html#calculator">Try your own price</a></p>
  </aside>'''

SUFFIX = ' | Mohammad Siddique, 1% Homes'
def seo_title(t, limit=65):
    """Search titles over about 60 characters are cut off; keep the name before a colon when needed."""
    if len(t + SUFFIX) <= limit:
        return t + SUFFIX
    head = t.split(':')[0].strip()
    if len(head + SUFFIX) <= limit:
        return head + SUFFIX
    short = re.split(r',| - ', head)[0].strip()
    if len(head) > limit and len(short + SUFFIX) <= limit:
        return short + SUFFIX
    if len(head) <= limit:
        return head
    if '?' in head:
        q = head.split('?')[0] + '?'
        return q + SUFFIX if len(q + SUFFIX) <= limit else q
    cut = head[:limit].rsplit(' ', 1)[0]
    while cut.rsplit(' ', 1)[-1].lower() in ('for', 'and', 'the', 'of', 'in', 'a', 'to', 'with', 'or'):
        cut = cut.rsplit(' ', 1)[0]
    return cut

def seo_desc(d, limit=160):
    """Meta descriptions over about 160 characters are cut off; keep whole sentences."""
    sents = re.split(r'(?<!vs\.)(?<=[.!?])\s+(?=[A-Z0-9$])', d.strip())
    out = ''
    for x in sents:
        if len((out + ' ' + x).strip()) > limit:
            break
        out = (out + ' ' + x).strip()
    if len(out) < 120 and len(d) > len(out):
        # Too short to describe the page: run on into the next sentence and cut at a word.
        out = d.strip()
        if len(out) > limit:
            out = out[:limit - 3].rsplit(' ', 1)[0].rstrip(',;:') + '...'
    return out

def thumb(photo, w):
    """Path of the smaller tile copy of a blog photo, made by make_thumbs.py."""
    d, n = photo.rsplit('/', 1)
    return f'{d}/w{w}/{n}'

def nice(d): return datetime.date.fromisoformat(d).strftime('%B %-d, %Y')

__import__('sys').path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from one_percent_boxes import BOXES
import make_thumbs
print('thumbnails made:', make_thumbs.make())

from zoneinfo import ZoneInfo
TODAY = os.environ.get('BUILD_DATE') or datetime.datetime.now(ZoneInfo('America/Los_Angeles')).date().isoformat()
scheduled = []
posts = []
for path in sorted(glob.glob('_blog_src/*.html')):
    raw = open(path).read()
    m = re.match(r'\s*<!--\s*(\{.*?\})\s*-->\s*(.*)', raw, re.S)
    meta = json.loads(m.group(1)); meta['body'] = m.group(2).strip()
    meta['slug'] = os.path.splitext(os.path.basename(path))[0]
    meta['url'] = f"{SITE}/blog/{meta['slug']}.html"
    meta['updated'] = meta.get('updated', meta['date'])
    if meta.get('draft'):
        continue
    if meta['date'] > TODAY:  # scheduled: goes live on its date (Pacific time)
        scheduled.append(meta['slug'])
        continue
    posts.append(meta)
posts.sort(key=lambda p: (p['date'], p.get('order', 0)), reverse=True)
pillars = sorted([p for p in posts if p.get('pillar')], key=lambda p: -p.get('order', 0))
posts = pillars + [p for p in posts if not p.get('pillar')]



CLOCK = '<svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="6.5" fill="none" stroke="currentColor" stroke-width="1.3"/><path d="M8 4.5V8l2.4 1.6" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/></svg>'

def topic_slug(k): return re.sub(r'[^a-z0-9]+', '-', k.lower()).strip('-')

# Blog tabs: All, then one landing page per category. A post can sit in several.
CATS = [
    ('Selling', 'selling', 'Selling Your Home: Step-by-Step Guides',
     'Everything about selling your home in the Sacramento area, from inspections and pricing to offers, escrow and closing. Full service for 1% of the sale price: on a $750,000 example sale, you keep $30,000 more than at a 5% commission.'),
    ('Buying', 'buying', 'Buying Your Next Home: Guides',
     'Buying your next home: the loan process from pre-approval to funding, what an underwriter checks, the lender\'s appraisal, rate buydowns, inspections, 55 and older communities, and taking your property tax base with you.'),
    ('Repair and Remodeling', 'repair-and-remodeling', 'Repairs, Remodeling and Inspections: Guides',
     'Repairs, remodeling and inspections: what inspectors look for, what is worth fixing before you sell, and how to check a contractor or inspector before you hire one.'),
    ('Disclosures', 'disclosures', 'California Seller Disclosures: Guides',
     'What California sellers must disclose, when each form is due, and how inspection reports and disclosures work together.'),
    ('Property Taxes', 'property-taxes', 'California Property Taxes: Guides',
     'California property tax rules for long-time owners: Proposition 19, the homeowners\' exemption, relief programs, and the tax on a gain when you sell.'),
]
def tabs(active=''):
    links = [('All', 'index.html')] + [(c[0], c[1] + '.html') for c in CATS]
    return '<div class="b-topics" role="navigation" aria-label="Blog topics">' + ''.join(
        f'<a href="{h}"{" aria-current=\"page\"" if n == active else ""}>{e(n)}</a>' for n, h in links) + '</div>'

def tile(p, cls='', hidden=False):
    return f'''      <li class="b-tile{cls}" data-topic="{topic_slug(p['kicker'])}" data-text="{e((p['title'] + ' ' + p['summary'] + ' ' + p['description'] + ' ' + p['kicker']).lower())}"{' hidden' if hidden else ''}>
        <a href="{p['slug']}.html">
          <span class="b-tile-img"><img src="../assets/photos/{thumb(p['photo'], 900)}" srcset="../assets/photos/{thumb(p['photo'], 600)} 600w, ../assets/photos/{thumb(p['photo'], 900)} 900w, ../assets/photos/{thumb(p['photo'], 1200)} 1200w, ../assets/photos/{p['photo']} 1400w" sizes="(max-width: 734px) 100vw, (max-width: 1068px) 50vw, 34vw" alt="{e(p['photo_alt'])}" width="700" height="394" loading="lazy" decoding="async"></span>
          <span class="b-tile-body">
            <span class="b-cat">{e(p['kicker'])}</span>
            <h3>{e(p['title'])}</h3>
            <span class="b-date">{CLOCK}<time datetime="{p['date']}">{nice(p['date'])}</time></span>
          </span>
        </a>
      </li>'''

for p in posts:
    image = f"{SITE}/assets/photos/{p['photo']}"
    ld = [{"@context": "https://schema.org", "@type": "BlogPosting", "headline": p['title'], "description": p['description'],
           "datePublished": p['date'], "dateModified": p['updated'], "image": image, "mainEntityOfPage": p['url'],
           "author": AUTHOR, "publisher": AUTHOR}]
    if p.get('faq'):
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p['faq']]})
    faq = ''
    if p.get('faq'):
        items = '\n'.join(f'      <details>\n        <summary>{e(q)}</summary>\n        <p>{e(a)}</p>\n      </details>' for q, a in p['faq'])
        faq = f'''
<section class="section">
  <div class="wrap post-wrap">
    <div class="kicker"><b>Q</b><i></i><span class="label">Quick answers</span></div>
    <div class="faq">
{items}
    </div>
  </div>
</section>
'''
    others = [o for o in posts if o is not p][:3]
    more = ''
    if others:
        more = '<ul class="post-list">\n' + '\n'.join(
            f'      <li><a href="{o["slug"]}.html"><span class="label">{e(o["kicker"])} &middot; {nice(o["date"])}</span><h3>{e(o["title"])}</h3></a></li>' for o in others) + '\n    </ul>'
    out = HEAD.format(title=e(seo_title(p.get('seo_title') or p['title'])), desc=e(seo_desc(p['description'])), url=p['url'], ogtype='article',
                      image=image, ld='<script type="application/ld+json">' + json.dumps(ld) + '</script>', site=SITE, ver=VER)
    rel_p = [o for o in posts if o.get('pillar') and o is not p][:2]
    rel_o = [o for o in posts if not o.get('pillar') and o is not p][:1]
    related = '\n'.join(tile(o) for o in rel_p + rel_o)
    faqblk = ''
    if p.get('faq'):
        items = '\n'.join(f'      <details>\n        <summary>{e(q)}</summary>\n        <p>{e(a)}</p>\n      </details>' for q, a in p['faq'])
        faqblk = f'''
  <section class="b-faq" aria-labelledby="faq-h">
    <h2 id="faq-h">Quick answers</h2>
    <div class="faq">
{items}
    </div>
  </section>'''
    out += f'''
<nav class="b-localnav" aria-label="Blog">
  <div class="b-wrap">
    <a class="b-title" href="index.html">Blog</a>
    {tabs((p.get('categories') or [''])[0])}
  </div>
</nav>
<article class="b-article">
  <header class="b-article-head">
    <p class="b-crumb"><a href="../index.html">The 1% Club</a> &rsaquo; <a href="index.html">Blog</a></p>
    <span class="b-cat">{e(p['kicker'])}</span>
    <div class="b-meta"><time datetime="{p['date']}">{nice(p['date'])}</time><span>{e(p['read'])}</span></div>
    <h1>{e(p['title'])}</h1>
    <p class="b-sub">{e(p['summary'])}</p>
    <p class="b-by">By <a href="../about.html">Mohammad Siddique</a>, CalDRE #01372236</p>
  </header>
{one_box(p)}
  <figure class="b-article-photo"><img src="../assets/photos/{p['photo']}" srcset="../assets/photos/{thumb(p['photo'], 600)} 600w, ../assets/photos/{thumb(p['photo'], 900)} 900w, ../assets/photos/{thumb(p['photo'], 1200)} 1200w, ../assets/photos/{p['photo']} 1400w" sizes="(max-width: 980px) 100vw, 980px" alt="{e(p['photo_alt'])}" width="1400" height="788"></figure>
  <div class="post-body">
{p['body']}
  </div>
  <div class="b-author">
    <div class="b-author-box">
      <img src="../assets/photos/mohammad-siddique.webp" alt="Mohammad Siddique" width="96" height="96" loading="lazy">
      <p><strong>Mohammad Siddique</strong> is a California real estate agent, CalDRE #01372236, licensed since 2003 and held under FX Realty in Elk Grove. He has owned and remodeled property for more than 35 years and is the founder of the 1% Club. <a class="b-link" href="../about.html">More about Mohammad</a></p>
    </div>
  </div>
{faqblk}
</article>
<section class="b-section" aria-labelledby="more-h">
  <div class="b-wrap">
    <div class="b-section-head"><h2 id="more-h">More from the blog</h2><a class="b-link" href="index.html">View all guides</a></div>
    <ul class="b-grid">
{related}
    </ul>
  </div>
</section>
<section class="b-section">
  <div class="b-wrap">
    <div class="b-about" style="grid-template-columns: 1fr;">
      <div class="b-card b-card-dark">
        <h2>Full service for 1%. <em>Keep the difference.</em></h2>
        <p>On a $750,000 example sale, the 1% Club fee is $7,500. A 5% commission would be $37,500. You keep $30,000, with the same full service: pricing, marketing, showings, negotiation and managing escrow through closing. Escrow and title fees are paid by the seller, as in any sale.</p>
        <a href="../index.html#join" class="btn btn-gold">Get your member rate in writing</a>
        <a href="one-percent-versus-five-percent-at-every-price.html" class="b-link b-link-light">See the saving at your price &rsaquo;</a>
      </div>
    </div>
    <p class="b-fine">{DISCLOSE}</p>
  </div>
</section>
'''
    out += TAIL.format(footer=footer, ver=VER)
    open(f"blog/{p['slug']}.html", 'w').write(out)

# Blog index
if posts:
  os.makedirs('blog', exist_ok=True)

featured = next((p for p in posts if p.get('featured')), posts[0] if posts else None)
pill_rest = [p for p in posts if p.get('pillar') and p is not featured]
rest = [p for p in posts if not p.get('pillar') and p is not featured]
counts = {}
for p in rest:
    counts[p['kicker']] = counts.get(p['kicker'], 0) + 1
topics = sorted(counts, key=lambda k: (-counts[k], k))
topic_btns = '\n'.join(f'      <button type="button" data-topic="{topic_slug(k)}" aria-pressed="false">{e(k)}</button>' for k in topics)

def rows(items):
    # Rows alternate two wide tiles, then three
    out = []; i = 0; row = 0
    while i < len(items):
        size = 2 if row % 2 == 0 else 3
        for p in items[i:i + size]:
            out.append(tile(p, ' w3' if size == 2 else ''))
        i += size; row += 1
    return '\n'.join(out)
all_grid = rows(([featured] if featured else []) + pill_rest + rest)

hero = ''
if featured:
    f = featured
    hero = f'''    <a class="b-hero" href="{f['slug']}.html">
      <span class="b-hero-img"><img src="../assets/photos/{f['photo']}" srcset="../assets/photos/{thumb(f['photo'], 600)} 600w, ../assets/photos/{thumb(f['photo'], 900)} 900w, ../assets/photos/{thumb(f['photo'], 1200)} 1200w, ../assets/photos/{f['photo']} 1400w" sizes="(max-width: 1068px) 100vw, 66vw" alt="{e(f['photo_alt'])}" width="1400" height="788" fetchpriority="high"></span>
      <span class="b-hero-body">
        <span class="b-cat">Start here &middot; {e(f['kicker'])}</span>
        <h2>{e(f['title'])}</h2>
        <p>{e(f['summary'])}</p>
        <span class="b-date">{CLOCK}<time datetime="{f['date']}">{nice(f['date'])}</time></span>
      </span>
    </a>'''

calc = '''    <div class="b-calc" id="calculator">
      <div class="b-calc-in">
        <h2>1% or 5%: what you keep</h2>
        <label for="price">Your home's sale price</label>
        <div class="b-calc-field"><span aria-hidden="true">$</span><input id="price" inputmode="numeric" autocomplete="off" value="750,000" aria-describedby="calc-note"></div>
        <p id="calc-note">Full service either way: pricing, marketing, showings, negotiation and managing escrow. Escrow and title fees are paid by the seller in either case. The 5% is an example; commissions are not set by law and are fully negotiable.</p>
      </div>
      <dl class="b-calc-out" aria-live="polite">
        <div><dt>1% Club fee</dt><dd data-out="one">$7,500</dd></div>
        <div><dt>5% commission</dt><dd data-out="five">$37,500</dd></div>
        <div class="b-keep"><dt>You keep</dt><dd data-out="keep">$30,000</dd></div>
      </dl>
    </div>'''

def short(a):
    return ' '.join(re.split(r'(?<=[.!?])\s+', a)[:2])
qa = [(p, p['faq'][0]) for p in posts if p.get('faq')][:8]
qa_html = '\n'.join(f'''      <div class="b-qa-item">
        <h3>{e(q)}</h3>
        <p>{e(short(a))}</p>
        <a href="{p['slug']}.html">Read the guide &rsaquo;</a>
      </div>''' for p, (q, a) in qa)

n = len(posts)
ld = [{"@context": "https://schema.org", "@type": "Blog", "@id": SITE + "/blog/#blog", "name": "The 1% Club blog",
       "description": "Guides for long-time California homeowners on selling and buying, taxes, Medicare and everyday savings, with sources.",
       "url": SITE + "/blog/", "inLanguage": "en-US", "author": AUTHOR, "publisher": AUTHOR,
       "blogPost": [{"@type": "BlogPosting", "headline": p['title'], "url": p['url'], "datePublished": p['date'],
                     "dateModified": p['updated'], "image": f"{SITE}/assets/photos/{p['photo']}", "author": {"@id": SITE + "/#agent"}} for p in posts]},
      {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
          {"@type": "ListItem", "position": i + 1, "url": p['url'], "name": p['title']} for i, p in enumerate(posts)]},
      {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
          {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
          {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog/"}]}]
out = HEAD.format(title=e(seo_title('1% vs 5%: What You Keep When You Sell')),
                  desc=seo_desc(f'Full service for 1% of the sale price. On a $750,000 sale you keep $30,000 more than at 5%. {n} sourced guides from licensed agent Mohammad Siddique on the 1% Club, selling, taxes and keeping more of your money in California.'),
                  url=SITE + '/blog/', ogtype='website', image=SITE + '/assets/photos/' + (featured['photo'] if featured else 'home-with-porch.webp'),
                  ld='<script type="application/ld+json">' + json.dumps(ld) + '</script>', site=SITE, ver=VER)
out += f'''
<nav class="b-localnav" aria-label="Blog">
  <div class="b-wrap">
    <a class="b-title" href="index.html">Blog</a>
    {tabs('All')}
    <form class="b-search" role="search" action="#latest" hidden>
      <label for="q" class="sr">Search the blog</label>
      <svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="7" cy="7" r="5" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M11 11l3.5 3.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>
      <input id="q" type="search" placeholder="Search" autocomplete="off">
    </form>
  </div>
</nav>

<section class="b-section b-first" id="latest" aria-labelledby="latest-h">
  <div class="b-wrap">
{savings_top('', 'latest-h')}
    <ul class="b-grid">
{all_grid}
    </ul>
    <p class="b-empty" hidden>No guide matches that yet. <a href="../contact.html">Ask me the question</a> and I will answer it.</p>
  </div>
</section>

<section class="b-section" aria-labelledby="qa-h">
  <div class="b-wrap">
    <div class="b-section-head"><h2 id="qa-h">Quick answers</h2></div>
    <div class="b-qa">
{qa_html}
    </div>
  </div>
</section>

<section class="b-section">
  <div class="b-wrap">
    <div class="b-about">
      <div class="b-card">
        <div class="b-person"><img src="../assets/photos/mohammad-siddique.webp" alt="Mohammad Siddique" width="96" height="96" loading="lazy"><div><strong>Mohammad Siddique</strong><span>CalDRE #01372236 &middot; FX Realty, Elk Grove</span></div></div>
        <p>Licensed since 2003, and an owner who has repaired and sold property for more than 35 years. Every guide lists its sources at the end: the IRS, the State Board of Equalization, the Franchise Tax Board, Medicare and Social Security, Fannie Mae, Freddie Mac, NAR and California law. Tax and health topics are general information; confirm with your CPA, doctor or plan.</p>
        <a class="b-link" href="../about.html">More about Mohammad &rsaquo;</a>
      </div>
      <div class="b-card b-card-dark">
        <h2>Full service for 1%. <em>Keep the difference.</em></h2>
        <p>One fee, 1% of the sale price, paid at closing. On a $750,000 example sale, you keep $30,000 more than at a 5% commission. Free to join.</p>
        <a href="../index.html#join" class="btn btn-gold">Get your member rate in writing</a>
      </div>
    </div>
    <p class="b-fine">{DISCLOSE}</p>
  </div>
</section>
<script src="../js/blog.js?v={VER}" defer></script>
'''
out += TAIL.format(footer=footer, ver=VER)
if posts:
    open('blog/index.html', 'w').write(out)

# Category pages, one per tab. The 1% guides lead every page, then the rest, newest first.
for name, cslug, ctitle, cintro in CATS:
    items = [q for q in posts if name in q.get('categories', [])]
    items = [q for q in items if q.get('pillar')] + [q for q in items if not q.get('pillar')]
    curl = f"{SITE}/blog/{cslug}.html"
    cld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": ctitle, "description": cintro, "url": curl,
            "isPartOf": {"@id": SITE + "/blog/#blog"}, "author": AUTHOR,
            "mainEntity": {"@type": "ItemList", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "url": q['url'], "name": q['title']} for i, q in enumerate(items)]}},
           {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
               {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
               {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog/"},
               {"@type": "ListItem", "position": 3, "name": name, "item": curl}]}]
    page = HEAD.format(title=e(seo_title(ctitle)), desc=e(seo_desc(cintro)), url=curl, ogtype='website',
                       image=SITE + '/assets/photos/' + items[0]['photo'], ld='<script type="application/ld+json">' + json.dumps(cld) + '</script>',
                       site=SITE, ver=VER)
    page += f'''
<nav class="b-localnav" aria-label="Blog">
  <div class="b-wrap">
    <a class="b-title" href="index.html">Blog</a>
    {tabs(name)}
  </div>
</nav>

<section class="b-section b-first" aria-labelledby="cat-h">
  <div class="b-wrap">
{savings_top(name + ' · ' + str(len(items)) + ' guides', 'cat-h')}
    <ul class="b-grid">
{rows(items)}
    </ul>
  </div>
</section>

<section class="b-section">
  <div class="b-wrap">
    <div class="b-about">
      <div class="b-card">
        <div class="b-person"><img src="../assets/photos/mohammad-siddique.webp" alt="Mohammad Siddique" width="96" height="96" loading="lazy"><div><strong>Mohammad Siddique</strong><span>CalDRE #01372236 &middot; FX Realty, Elk Grove</span></div></div>
        <p>Licensed since 2003, and an owner who has repaired and sold property for more than 35 years. Every guide lists its sources at the end. Tax and legal topics are general information; confirm with your CPA and attorney.</p>
        <a class="b-link" href="../about.html">More about Mohammad &rsaquo;</a>
      </div>
      <div class="b-card b-card-dark">
        <h2>Full service for 1%. <em>Keep the difference.</em></h2>
        <p>One fee, 1% of the sale price, paid at closing. On a $750,000 example sale, you keep $30,000 more than at a 5% commission. Free to join.</p>
        <a href="../index.html#join" class="btn btn-gold">Get your member rate in writing</a>
      </div>
    </div>
    <p class="b-fine">{DISCLOSE}</p>
  </div>
</section>

'''
    page += '<script src="../js/blog.js?v=' + VER + '" defer></script>\n'
    page += TAIL.format(footer=footer, ver=VER)
    open(f'blog/{cslug}.html', 'w').write(page)

# RSS feed
items = '\n'.join(f'''  <item><title>{e(p['title'])}</title><link>{p['url']}</link><guid>{p['url']}</guid><pubDate>{datetime.datetime.fromisoformat(p['date']).strftime('%a, %d %b %Y 08:00:00 -0800')}</pubDate><description>{e(p['description'])}</description></item>''' for p in posts)
feed = (f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
  <title>Mohammad Siddique, 1% Homes: the 1% Club blog</title>
  <link>{SITE}/blog/</link>
  <description>Plain answers about selling a home in the Sacramento area. Mohammad Siddique, CalDRE #01372236, FX Realty, CalDRE #02161418. Broker of Record: George Tung, CalDRE #01251439.</description>
  <copyright>Mohammad Siddique, CalDRE #01372236, FX Realty, CalDRE #02161418</copyright>
  <language>en-us</language>
{items}
</channel></rss>
''')
if posts:
    open('blog/feed.xml', 'w').write(feed)

# Sitemap: seller-facing pages and the blog
today = datetime.date.today().isoformat()
pages = ['', 'residential.html', 'about.html', 'contact.html', 'pricing.html', 'photos-marketing.html', 'listing-preparation.html',
         'showings.html', 'offers-negotiation.html', 'escrow-closing.html', 'business-leases.html', 'privacy.html']
def mod(f):
    import subprocess
    r = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', f or 'index.html'], capture_output=True, text=True).stdout.strip()
    return r or today
rows = [f'  <url><loc>{SITE}/{f}</loc><lastmod>{mod(f)}</lastmod></url>' for f in pages]
if posts:
    rows.append(f'  <url><loc>{SITE}/blog/</loc><lastmod>{posts[0]["updated"]}</lastmod></url>')
rows += [f'  <url><loc>{SITE}/blog/{c[1]}.html</loc><lastmod>{posts[0]["updated"]}</lastmod></url>' for c in CATS]
rows += [f'  <url><loc>{p["url"]}</loc><lastmod>{p["updated"]}</lastmod></url>' for p in posts]
open('sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join(rows) + '\n</urlset>\n')

# llms.txt post list
if os.path.exists('llms.txt') and posts:
    s = open('llms.txt').read()
    block = '## Blog posts\n\n' + '\n'.join(f'- [{p["title"]}]({p["url"]}): {p["description"]}' for p in posts) + '\n'
    s = re.sub(r'## Blog posts\n.*?(?=\n## |\Z)', block, s, flags=re.S) if '## Blog posts' in s else s.rstrip() + '\n\n' + block
    open('llms.txt', 'w').write(s)
for slug in scheduled:  # never leave a page for a post that is not out yet
    if os.path.exists(f'blog/{slug}.html'):
        os.remove(f'blog/{slug}.html')
print('built', len(posts), 'post(s); scheduled for later:', len(scheduled))
