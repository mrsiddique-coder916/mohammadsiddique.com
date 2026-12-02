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
SITE = 'https://mohammadsiddique.com'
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
<meta property="og:site_name" content="Mohammad Siddique">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{image}">
<meta name="twitter:card" content="summary_large_image">
{ld}
<link rel="alternate" type="application/rss+xml" title="Mohammad Siddique: the 1% Club blog" href="{site}/blog/feed.xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:ital,opsz,wght@0,14..32,200..600;1,14..32,200..400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../css/club.css?v={ver}">
</head>
<body class="benefit-page">
<a class="skip" href="#main">Skip to content</a>

<header class="top is-solid" id="top">
  <a href="../index.html" class="brand" aria-label="Mohammad Siddique, home">
    <svg viewBox="0 0 26 30" fill="none" stroke="#c8a45c" stroke-width="1.4" aria-hidden="true"><path d="M2 29V14l11-9 11 9v15"/><path d="M9 29V18h8v11"/><path d="M13 5V1"/></svg>
    <span>Mohammad Siddique<i>.</i></span>
  </a>
  <button class="menu-btn" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
  <nav class="nav" id="nav" aria-label="Main">
    <a href="../index.html#savings">Savings</a>
    <a href="../index.html#included">Member benefits</a>
    <a href="index.html" class="nav-opt">Blog</a>
    <a href="../index.html#about" class="nav-opt">About</a>
    <a href="https://joystapp.com/client/login">Client sign-in</a>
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
def nice(d): return datetime.date.fromisoformat(d).strftime('%B %-d, %Y')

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
    posts.append(meta)
posts.sort(key=lambda p: p['date'], reverse=True)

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
    out = HEAD.format(title=e(p['title'] + ' | Mohammad Siddique'), desc=e(p['description']), url=p['url'], ogtype='article',
                      image=image, ld='<script type="application/ld+json">' + json.dumps(ld) + '</script>', site=SITE, ver=VER)
    out += f'''
<article class="post">
  <header class="post-head">
    <div class="wrap post-wrap">
      <p class="crumb"><a href="../index.html">The 1% Club</a> / <a href="index.html">Blog</a></p>
      <div class="kicker"><b>{e(p['kicker'])}</b><i></i><span class="label">{e(p['read'])}</span></div>
      <h1>{e(p['title'])}</h1>
      <p class="post-by">By <a href="../about.html">Mohammad Siddique</a>, CalDRE #01372236 &middot; <time datetime="{p['date']}">{nice(p['date'])}</time></p>
    </div>
  </header>
  <div class="wrap post-wrap">
    <figure class="post-photo"><img src="../assets/photos/{p['photo']}" alt="{e(p['photo_alt'])}" width="1400" height="788"></figure>
    <div class="post-body">
{p['body']}
    </div>
    <aside class="post-author">
      <img src="../assets/photos/mohammad-siddique.webp" alt="Mohammad Siddique" width="96" height="96" loading="lazy">
      <div>
        <span class="label">About the author</span>
        <p><strong>Mohammad Siddique</strong> is a California real estate agent, CalDRE #01372236, licensed since 2003 and held under FX Realty in Elk Grove. He has owned and remodeled property for more than 35 years and is the founder of the 1% Club. <a class="text-link" href="../about.html">More about Mohammad</a></p>
      </div>
    </aside>
  </div>
</article>
{faq}
<section class="section">
  <div class="wrap post-wrap">
    {more}
    <div class="benefit-cta">
      <h2>Join the 1% Club. <em>Keep the rest.</em></h2>
      <p>Full service for one fee, 1% of the sale price, paid at closing. Free to join.</p>
      <a href="../index.html#join" class="btn btn-gold">Get your member rate in writing</a>
    </div>
    <p class="fineprint">{DISCLOSE}</p>
  </div>
</section>
'''
    out += TAIL.format(footer=footer, ver=VER)
    open(f"blog/{p['slug']}.html", 'w').write(out)

# Blog index
if posts:
  os.makedirs('blog', exist_ok=True)
cards = '\n'.join(f'''      <li><a href="{p['slug']}.html">
        <img src="../assets/photos/{p['photo']}" alt="{e(p['photo_alt'])}" width="700" height="394" loading="lazy">
        <span class="label">{e(p['kicker'])} &middot; {nice(p['date'])} &middot; {e(p['read'])}</span>
        <h2>{e(p['title'])}</h2>
        <p>{e(p['summary'])}</p>
        <span class="more">Read the post <span aria-hidden="true">&rarr;</span></span>
      </a></li>''' for p in posts)
ld = {"@context": "https://schema.org", "@type": "Blog", "name": "The 1% Club blog", "url": SITE + "/blog/", "author": AUTHOR,
      "blogPost": [{"@type": "BlogPosting", "headline": p['title'], "url": p['url'], "datePublished": p['date']} for p in posts]}
out = HEAD.format(title='Blog | Selling a Home in Sacramento | Mohammad Siddique',
                  desc='Plain answers about selling a home in the Sacramento area from Mohammad Siddique, founder of the 1% Club: pricing, repairs, commissions, offers and escrow.',
                  url=SITE + '/blog/', ogtype='website', image=SITE + '/assets/photos/home-with-porch.webp',
                  ld='<script type="application/ld+json">' + json.dumps(ld) + '</script>', site=SITE, ver=VER)
out += f'''
<section class="benefit-hero">
  <div class="wrap">
    <p class="crumb"><a href="../index.html">The 1% Club</a> / Blog</p>
    <div class="kicker"><b>Blog</b><i></i><span class="label">From an owner who became an agent</span></div>
    <h1>Selling a home, <em>explained plainly.</em></h1>
    <p class="lede">What I have learned from more than 35 years of owning property and more than 20 as a licensed agent, written for owners deciding when and how to sell.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <ul class="post-cards">
{cards}
    </ul>
    <div class="benefit-cta">
      <h2>Join the 1% Club. <em>Keep the rest.</em></h2>
      <p>Full service for one fee, 1% of the sale price, paid at closing. Free to join.</p>
      <a href="../index.html#join" class="btn btn-gold">Get your member rate in writing</a>
    </div>
    <p class="fineprint">{DISCLOSE}</p>
  </div>
</section>
'''
out += TAIL.format(footer=footer, ver=VER)
if posts:
    open('blog/index.html', 'w').write(out)

# RSS feed
items = '\n'.join(f'''  <item><title>{e(p['title'])}</title><link>{p['url']}</link><guid>{p['url']}</guid><pubDate>{datetime.datetime.fromisoformat(p['date']).strftime('%a, %d %b %Y 08:00:00 -0800')}</pubDate><description>{e(p['description'])}</description></item>''' for p in posts)
feed = (f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
  <title>Mohammad Siddique: the 1% Club blog</title>
  <link>{SITE}/blog/</link>
  <description>Plain answers about selling a home in the Sacramento area.</description>
  <language>en-us</language>
{items}
</channel></rss>
''')
if posts:
    open('blog/feed.xml', 'w').write(feed)

# Sitemap: seller-facing pages and the blog
today = datetime.date.today().isoformat()
pages = ['', 'residential.html', 'about.html', 'contact.html', 'pricing.html', 'photos-marketing.html', 'listing-preparation.html',
         'showings.html', 'offers-negotiation.html', 'escrow-closing.html', 'commercial.html', 'business-leases.html',
         'commercial-construction.html', 'platform.html', 'join.html', 'privacy.html']
def mod(f):
    import subprocess
    r = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', f or 'index.html'], capture_output=True, text=True).stdout.strip()
    return r or today
rows = [f'  <url><loc>{SITE}/{f}</loc><lastmod>{mod(f)}</lastmod></url>' for f in pages]
if posts:
    rows.append(f'  <url><loc>{SITE}/blog/</loc><lastmod>{posts[0]["updated"]}</lastmod></url>')
rows += [f'  <url><loc>{p["url"]}</loc><lastmod>{p["updated"]}</lastmod></url>' for p in posts]
open('sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join(rows) + '\n</urlset>\n')

# llms.txt post list
if os.path.exists('llms.txt') and posts:
    s = open('llms.txt').read()
    block = '## Blog posts\n\n' + '\n'.join(f'- [{p["title"]}]({p["url"]}): {p["description"]}' for p in posts) + '\n'
    s = re.sub(r'## Blog posts\n.*?(?=\n## |\Z)', block, s, flags=re.S) if '## Blog posts' in s else s.rstrip() + '\n\n' + block
    open('llms.txt', 'w').write(s)
print('built', len(posts), 'post(s)')
