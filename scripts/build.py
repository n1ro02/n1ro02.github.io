"""Rebuild the static blog: python scripts/build.py (Python standard library only)."""
import html,json,re
from pathlib import Path
from urllib.parse import quote
ROOT=Path(__file__).resolve().parents[1]
POSTS=json.loads((ROOT/'content/posts.json').read_text(encoding='utf-8'))
POSTS.sort(key=lambda p:p['date'],reverse=True)
esc=html.escape
def page(title,body,path='/',description='Nero 的个人博客，记录编程、写作与思考。',active='文章'):
    nav=''.join(f'<a href="{url}"'+(' aria-current="page"' if label==active else '')+f'>{label}</a>' for label,url in [('文章','/'),('归档','/archives/'),('关于','/about/')])
    return f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="{esc(description,quote=True)}"><meta name="theme-color" content="#e7ecde"><title>{esc(title)} · Nero 的札记</title><link rel="canonical" href="https://n1ro02.github.io{quote(path,safe='/')}"><meta property="og:title" content="{esc(title)} · Nero 的札记"><meta property="og:description" content="{esc(description,quote=True)}"><meta property="og:type" content="{'article' if path.startswith(('/2025','/2026')) else 'website'}"><meta property="og:url" content="https://n1ro02.github.io{quote(path,safe='/')}"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="alternate" type="application/atom+xml" title="Nero 的札记" href="/feed.xml"><link rel="stylesheet" href="/assets/blog.css"><script defer src="/assets/blog.js"></script></head><body><a class="skip" href="#main">跳到主要内容</a><div class="shell"><header class="topbar"><a class="brand" href="/" aria-label="Nero 的札记首页"><span class="brandmark">n</span>Nero 的札记<small>NOTES & THOUGHTS</small></a><nav class="nav" aria-label="主导航">{nav}<button class="theme" type="button" aria-label="切换深色模式">◐</button></nav></header><main id="main">{body}</main><footer class="footer"><span>© Nero · 把思考写下来，让成长有迹可循。</span><span><a href="/feed.xml">RSS 订阅</a> &nbsp;·&nbsp; <a href="https://github.com/n1ro02">GitHub</a></span></footer></div></body></html>'''
def write(path,text):
    target=ROOT/path
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(text,encoding='utf-8')
def cards():
    result=''
    for p in POSTS:
        tile,icon={'编程笔记':('code','{ }'),'写作方法':('write','Aa'),'随想':('thought','“ ”')}.get(p['category'],('thought','N'))
        result+=f'''<article class="post-card" data-category="{esc(p['category'])}" data-search="{esc(p['title']+' '+p['category']+' '+p['search'],quote=True)}"><div><div class="meta"><time datetime="{p['date']}">{p['date'].replace('-','.')} </time><span class="tag">{esc(p['category'])}</span></div><h3><a href="{esc(p['url'])}">{esc(p['title'])}</a></h3><p>{esc(p['excerpt'])}</p><a class="read" href="{esc(p['url'])}">阅读全文 ↗</a></div><a href="{esc(p['url'])}" class="tile {tile}" aria-label="阅读：{esc(p['title'])}">{icon}</a></article>'''
    return result
categories=list(dict.fromkeys(p['category'] for p in POSTS))
filters=''.join(f'<button type="button" class="filter{" active" if c=="全部" else ""}" data-category="{c}" aria-pressed="{str(c=="全部").lower()}">{c}</button>' for c in ['全部']+categories)
topics=''.join(f'<a href="/?category={quote(c)}">{c}</a>' for c in categories)
home=f'''<section class="hero" aria-labelledby="welcome"><div><span class="pill">NERO’S DIGITAL GARDEN</span><h1 id="welcome">记录所学，<br>也收藏<em>每一次思考。</em></h1><p>关于代码、文字，以及那些值得记下的瞬间。<br>慢慢探索，认真记录。</p></div><div class="still-life" aria-hidden="true"><div class="orb"></div><div class="dot"></div><div class="leaf"></div><div class="leaf second"></div><div class="vase"></div><div class="book second"><span class="book-label">THOUGHTS</span></div><div class="book"></div></div></section><div class="layout"><section aria-labelledby="latest"><div class="section-head"><h2 id="latest">最近的记录</h2><span id="result-count" role="status">{len(POSTS)} 篇文章</span></div><input class="search" id="search" type="search" placeholder="搜索文章、关键词…" aria-label="搜索文章全文"><div class="filters" aria-label="文章分类">{filters}</div><div id="posts">{cards()}</div><p id="empty" class="empty" hidden>暂时没有找到相关文章，试试其他关键词吧。</p></section><aside class="sidebar"><section class="profile"><img class="avatar" src="/assets/avatar.png" width="64" height="64" alt="Nero 的 GitHub 头像"><h2>Nero</h2><p>在学习中探索，在记录中沉淀。</p><div class="profile-stats"><div><b>{len(POSTS)}</b><span>篇记录</span></div><div><b>{len(categories)}</b><span>个分类</span></div></div><a class="github" href="https://github.com/n1ro02">在 GitHub 上找到我 ↗</a></section><div><section class="aside-note"><h3>这里在聊什么</h3><div class="topic-list">{topics}</div></section><section class="aside-note"><span class="eyebrow">A SMALL REMINDER</span><p style="margin-top:10px">不急着抵达。<br>每一份记录，都是向前的一小步。</p></section></div></aside></div>'''
write('index.html',page('首页',home))
archive='<p class="eyebrow">THE ARCHIVE</p><h1 class="page-title">所有记录，都在这里。</h1><p class="page-intro">按时间翻阅，一点一滴的积累。</p>'
year=''
for p in POSTS:
    if p['date'][:4]!=year:
        year=p['date'][:4];archive+=f'<h2 class="archive-year">{year}</h2>'
    archive+=f'<a class="archive-item" href="{esc(p["url"])}"><time datetime="{p["date"]}">{p["date"][5:]}</time><span>{esc(p["title"])}</span></a>'
write('archives/index.html',page('文章归档',archive,'/archives/',active='归档'))
about='''<p class="eyebrow">HELLO, I’M NERO</p><h1 class="page-title">你好，欢迎来到我的札记。</h1><div class="about"><h2>一个存放想法的地方</h2><p>这里是 Nero 的个人博客。我把学习时的笔记、写作时的方法，以及日常思考放在这里，方便回顾，也希望它们能带给你一点启发。</p><h2>你可以读到</h2><p>编程笔记：把零散的知识整理成可以回看的记录。<br>写作方法：关于表达、论文与知识整理。<br>随想：留住那些值得认真想一想的问题。</p><h2>保持联系</h2><p>你可以通过 <a class="back" href="https://github.com/n1ro02">GitHub @n1ro02 ↗</a> 找到我，也可以 <a class="back" href="/feed.xml">订阅 RSS</a>，跟随之后的更新。</p></div>'''
write('about/index.html',page('关于 Nero',about,'/about/',active='关于'))
for p in POSTS:
    body=f'<article class="article"><a class="back" href="/">← 返回所有文章</a><h1>{esc(p["title"])}</h1><div class="meta"><time datetime="{p["date"]}">{p["date"]}</time><span class="tag">{esc(p["category"])}</span><span>Nero</span></div><div class="article-body">{p["body"]}</div><p><a class="back" href="/archives/">继续翻阅归档 ↗</a></p></article>'
    write(p['url'].strip('/')+'/index.html',page(p['title'],body,p['url'],p['excerpt']))
# Keep existing year/month archive URLs useful.
for old in (ROOT/'archives').rglob('index.html'):
    if old.parent!=ROOT/'archives':
        relative='/'+str(old.parent.relative_to(ROOT)).replace('\\','/')+'/'
        old.write_text(page('文章归档',archive,relative,active='归档'),encoding='utf-8')
write('404.html',page('页面未找到','<div class="about"><p class="eyebrow">404</p><h1>这页札记还没有写下。</h1><p>可以回到首页，找一篇文章慢慢读。</p><a class="back" href="/">返回首页 ↗</a></div>','/404.html'))
write('.nojekyll','')
write('assets/favicon.svg','<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="18" fill="#263e35"/><text x="19" y="46" fill="#f7f7f2" font-size="48" font-style="italic" font-family="Georgia">n</text></svg>')
urls=['/','/about/','/archives/']+[p['url'] for p in POSTS]
write('sitemap.xml','<?xml version="1.0" encoding="utf-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>https://n1ro02.github.io'+quote(u,safe='/')+'</loc></url>' for u in urls)+'</urlset>')
write('robots.txt','User-agent: *\nAllow: /\nSitemap: https://n1ro02.github.io/sitemap.xml\n')
entries=''.join(f'<entry><title>{esc(p["title"])}</title><id>https://n1ro02.github.io{quote(p["url"],safe="/")}</id><link href="https://n1ro02.github.io{quote(p["url"],safe="/")}"/><updated>{p["date"]}T00:00:00+08:00</updated><summary>{esc(p["excerpt"])}</summary></entry>' for p in POSTS)
write('feed.xml',f'<?xml version="1.0" encoding="utf-8"?><feed xmlns="http://www.w3.org/2005/Atom"><title>Nero 的札记</title><id>https://n1ro02.github.io/</id><link href="https://n1ro02.github.io/feed.xml" rel="self"/><link href="https://n1ro02.github.io/"/><updated>{POSTS[0]["date"]}T00:00:00+08:00</updated><author><name>Nero</name></author>{entries}</feed>')
print(f'Built {len(POSTS)} posts, home, archives, about, RSS and sitemap.')
