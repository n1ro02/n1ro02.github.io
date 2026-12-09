"""Render scheduled lessons from content/learning/*.json."""
import html, json, re
from pathlib import Path
import markdown

CATEGORIES = {'math': '数学一练习', 'motor': '电机控制', 'psychology': '每日心理学', 'reading': '周末精选阅读'}

def render(source):
    math = []
    def hold(m):
        math.append(m.group(0))
        return 'MATHPLACEHOLDER' + str(len(math)-1) + 'END'
    source = re.sub(r'\\\[.*?\\\]|\\\(.*?\\\)|\$\$.*?\$\$', hold, source, flags=re.S)
    body = markdown.markdown(source, extensions=['extra', 'sane_lists'])
    for n, value in enumerate(math):
        body = body.replace('MATHPLACEHOLDER'+str(n)+'END', html.escape(value))
    return body

def load_lessons(root):
    posts = []
    for path in sorted((root/'content/learning').glob('*.json')):
        lesson = json.loads(path.read_text(encoding='utf-8-sig'))
        category = CATEGORIES[lesson['series']]
        date = lesson['date']
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', date): raise ValueError(path)
        if not re.fullmatch(r'[a-z0-9-]+', lesson['slug']): raise ValueError(path)
        body = render(lesson['markdown'])
        search = re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', body))).strip()
        posts.append(dict(title=lesson['title'], date=date, category=category,
            url='/'+date.replace('-','/')+'/'+lesson['slug']+'/', body=body,
            excerpt=lesson.get('excerpt') or search[:150], search=search))
    return posts
