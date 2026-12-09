"""Rebuild Nero's static wiki-style blog: python scripts/build.py."""
import html,json,re
from pathlib import Path
from urllib.parse import quote
ROOT=Path(__file__).resolve().parents[1]
POSTS=json.loads((ROOT/'content/posts.json').read_text(encoding='utf-8'))
from learning import load_lessons
lessons=load_lessons(ROOT)
lesson_urls={p['url'] for p in lessons}
POSTS=[p for p in POSTS if p['url'] not in lesson_urls]+lessons
POSTS.sort(key=lambda p:p['date'],reverse=True)
esc=html.escape
def page(title,body,path='/',description='Nero 的个人博客，记录编程、写作与思考。',active='文章'):
    nav=''.join(f'<a href="{url}"'+(' aria-current="page"' if label==active else '')+f'>{label}</a>' for label,url in [('文章','/'),('归档','/archives/'),('关于','/about/')])
    return f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="{esc(description,quote=True)}"><meta name="theme-color" content="#f9fafb"><title>{esc(title)} · Nero 的札记</title><link rel="canonical" href="https://n1ro02.github.io{quote(path,safe='/')}"><meta property="og:title" content="{esc(title)} · Nero 的札记"><meta property="og:description" content="{esc(description,quote=True)}"><meta property="og:type" content="{'article' if path.startswith(('/2025','/2026')) else 'website'}"><meta property="og:url" content="https://n1ro02.github.io{quote(path,safe='/')}"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="alternate" type="application/atom+xml" title="Nero 的札记" href="/feed.xml"><link rel="stylesheet" href="/assets/blog.css"><script defer src="/assets/blog.js"></script><script>window.MathJax={{tex:{{inlineMath:[[String.fromCharCode(92)+'(',String.fromCharCode(92)+')']],displayMath:[[String.fromCharCode(92)+'[',String.fromCharCode(92)+']'],['$$','$$']]}},options:{{skipHtmlTags:['script','noscript','style','textarea','pre','code']}}}};</script><script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script></head><body><a class="skip" href="#main">跳到主要内容</a><header class="topbar"><a class="brand" href="/" aria-label="Nero 的札记首页">Nero's wiki</a><span class="header-note">notes &amp; thoughts</span><nav class="nav" aria-label="主导航">{nav}<button class="theme" type="button" aria-label="切换深色模式">深色</button></nav></header><div class="shell"><div class="document"><main id="main">{body}</main><footer class="footer"><p>© Nero · <a href="/feed.xml">RSS 订阅</a> · <a href="https://github.com/n1ro02">GitHub</a></p><p class="theme-credit">主题参考 <a href="https://jyywiki.cn/GSE/2026/">Yanyan’s Wiki</a> 的简洁排版</p></footer></div></div></body></html>'''
def write(path,text):
    target=ROOT/path
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(text,encoding='utf-8')
categories=list(dict.fromkeys(p['category'] for p in POSTS))
filters=''.join(f'<button type="button" class="filter{" active" if c=="全部" else ""}" data-category="{esc(c,quote=True)}" aria-pressed="{str(c=="全部").lower()}">{esc(c)}</button>' for c in ['全部']+categories)
entries=''
for p in POSTS:
    entries+=f'''<li class="post-card" data-category="{esc(p['category'],quote=True)}" data-search="{esc(p['title']+' '+p['category']+' '+p['search'],quote=True)}"><a class="post-link" href="{esc(p['url'],quote=True)}">{esc(p['title'])}</a><span class="post-meta"><time datetime="{p['date']}">{p['date']}</time> · {esc(p['category'])}</span><p class="excerpt">{esc(p['excerpt'])}</p></li>'''
home=f'''<section class="introduction"><h1>Nero 的札记</h1><ul class="intro-list"><li>记录编程、写作，以及日常学习中的思考。</li><li>共 {len(POSTS)} 篇文章；<a href="/archives/">按时间翻阅</a>；<a href="/about/">关于我</a>。</li></ul></section><section class="post-index" aria-labelledby="latest"><div class="section-heading"><h2 id="latest">文章目录</h2><span id="result-count" role="status">{len(POSTS)} 篇文章</span></div><div class="search-tools"><label class="sr-only" for="search">搜索文章全文</label><input id="search" class="search" type="search" placeholder="搜索文章…" aria-label="搜索文章全文"><div class="filters" aria-label="文章分类">{filters}</div></div><ol id="posts" class="post-list">{entries}</ol><p id="empty" class="empty" hidden>没有找到相关文章，试试其他关键词。</p></section>'''
write('index.html',page('首页',home))
archive='<h1>文章归档</h1><p class="page-intro">按年份回看学习与思考的记录。</p>'
year=''
for p in POSTS:
    if p['date'][:4]!=year:
        if year:archive+='</ol>'
        year=p['date'][:4];archive+=f'<h2 class="archive-year">{year}</h2><ol class="archive-list">'
    archive+=f'<li><a href="{esc(p["url"],quote=True)}">{esc(p["title"])}</a><time datetime="{p["date"]}">{p["date"][5:]}</time></li>'
if year:archive+='</ol>'
write('archives/index.html',page('文章归档',archive,'/archives/',active='归档'))
about='''<h1>关于 Nero</h1><p class="page-intro">你好，欢迎来到我的札记。</p><h2>一个存放想法的地方</h2><p>这里是 Nero 的个人博客。我把学习时的笔记、写作时的方法，以及日常思考放在这里，方便回顾，也希望它们能带给你一点启发。</p><h2>你可以读到</h2><ul><li><a href="/?category=%E7%BC%96%E7%A8%8B%E7%AC%94%E8%AE%B0">编程笔记</a>：把零散的知识整理成可以回看的记录。</li><li><a href="/?category=%E5%86%99%E4%BD%9C%E6%96%B9%E6%B3%95">写作方法</a>：关于表达、论文与知识整理。</li><li><a href="/?category=%E9%9A%8F%E6%83%B3">随想</a>：留住那些值得认真想一想的问题。</li></ul><h2>保持联系</h2><ul><li><a href="https://github.com/n1ro02">GitHub @n1ro02</a></li><li><a href="/feed.xml">订阅 RSS</a></li></ul>'''
write('about/index.html',page('关于 Nero',about,'/about/',active='关于'))
for index,p in enumerate(POSTS):
    neighbours=[]
    if index>0:neighbours.append(f'<a href="{esc(POSTS[index-1]["url"],quote=True)}">较新：{esc(POSTS[index-1]["title"])}</a>')
    if index+1<len(POSTS):neighbours.append(f'<a href="{esc(POSTS[index+1]["url"],quote=True)}">较早：{esc(POSTS[index+1]["title"])}</a>')
    body=f'''<article class="article"><a class="back" href="/">返回文章目录</a><h1>{esc(p['title'])}</h1><p class="article-meta"><time datetime="{p['date']}">{p['date']}</time> · <a href="/?category={quote(p['category'])}">{esc(p['category'])}</a> · Nero</p><div class="article-body">{p['body']}</div><nav class="post-neighbours" aria-label="前后文章">{'<br>'.join(neighbours)}</nav></article>'''
    write(p['url'].strip('/')+'/index.html',page(p['title'],body,p['url'],p['excerpt']))
for old in (ROOT/'archives').rglob('index.html'):
    if old.parent!=ROOT/'archives':
        relative='/'+old.parent.relative_to(ROOT).as_posix()+'/'
        old.write_text(page('文章归档',archive,relative,active='归档'),encoding='utf-8')
write('404.html',page('页面未找到','<h1>404 · 页面未找到</h1><p>这篇札记可能换了位置。</p><ul><li><a href="/">返回文章目录</a></li><li><a href="/archives/">查看归档</a></li></ul>','/404.html'))
write('.nojekyll','')
write('assets/favicon.svg','<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="6" fill="#f7f7f7"/><text x="17" y="47" fill="#3730a3" font-size="48" font-style="italic" font-family="Georgia">n</text></svg>')
write('content/posts.json',json.dumps(POSTS,ensure_ascii=False,indent=2))
urls=['/','/about/','/archives/']+[p['url'] for p in POSTS]
write('sitemap.xml','<?xml version="1.0" encoding="utf-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>https://n1ro02.github.io'+quote(u,safe='/')+'</loc></url>' for u in urls)+'</urlset>')
write('robots.txt','User-agent: *\nAllow: /\nSitemap: https://n1ro02.github.io/sitemap.xml\n')
entries=''.join(f'<entry><title>{esc(p["title"])}</title><id>https://n1ro02.github.io{quote(p["url"],safe="/")}</id><link href="https://n1ro02.github.io{quote(p["url"],safe="/")}"/><updated>{p["date"]}T00:00:00+08:00</updated><summary>{esc(p["excerpt"])}</summary></entry>' for p in POSTS)
write('feed.xml',f'<?xml version="1.0" encoding="utf-8"?><feed xmlns="http://www.w3.org/2005/Atom"><title>Nero 的札记</title><id>https://n1ro02.github.io/</id><link href="https://n1ro02.github.io/feed.xml" rel="self"/><link href="https://n1ro02.github.io/"/><updated>{POSTS[0]["date"]}T00:00:00+08:00</updated><author><name>Nero</name></author>{entries}</feed>')
print(f'Built {len(POSTS)} posts, home, archives, about, RSS and sitemap.')

