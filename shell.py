"""Shared page shell for Masfoofa pages: head, header with nav, footer."""
from doodles import FILTERS

BASE = "https://masfoofa.github.io"
SUB = "https://masfoofa.substack.com"
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Geist+Mono&family=Noto+Kufi+Arabic:wght@500;600&family=Noto+Naskh+Arabic:wght@400;600&display=swap" rel="stylesheet">')
NAV = [("issues/", "Issues", "الأعداد"), ("training/", "Training", "التدريب"), ("tools/", "Tools", "الأدوات"), ("atlas/", "Atlas", "الأطلس"), ("glossary/", "Glossary", "المسرد"), ("students/", "Students", "الطلاب")]

def header(root, current=None, pill=None):
    links = "".join(f'<a href="{root}{h}"{" aria-current=\"page\"" if h == current else ""}>{en}</a>' for h, en, ar in NAV)
    pill = pill or (f"{SUB}/subscribe", "Subscribe")
    return (f'<header class="top" dir="ltr"><a class="brand" href="{root or "./"}" aria-label="Masfoofa home"><img src="{root}assets/wordmark.svg" alt="مصفوفة" width="150" height="40"><span class="latin">Masfoofa</span></a>'
            f'<nav class="nav" aria-label="Main">{links}</nav><a class="pill" href="{pill[0]}">{pill[1]}</a></header>')

def footer(extra="Code MIT · Content CC BY 4.0"):
    return (f'<footer class="foot" dir="ltr"><span lang="ar">مصفوفة</span> · Masfoofa<span class="sep"></span>For research and education only. Not medical advice.'
            f'<span class="sep"></span>{extra}<span class="sep"></span><a href="{BASE}/feed.xml">RSS</a></footer>')

DOODLE_JS = ('<script>(function(){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target)}})},{threshold:.3});'
             'document.querySelectorAll(".doodle").forEach(function(d){io.observe(d)})})()</script>')

def page(path, title, desc, search, body, root, current=None, css=(), lang="en", dir="ltr", og=None, scripts="", pill=None):
    links = "".join(f'<link rel="stylesheet" href="{root}assets/{c}">' for c in ("style.css", "pages.css") + tuple(css))
    og = og or f"{BASE}/assets/og.png"
    return f"""<!DOCTYPE html><html lang="{lang}" dir="{dir}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{og}"><meta property="og:type" content="website">
<meta name="theme-color" content="#F6EEE3"><link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
<link rel="alternate" type="application/rss+xml" title="Masfoofa" href="{BASE}/feed.xml">
<meta name="claude:search" content="{search}">
{FONTS}{links}<script>document.documentElement.classList.add("js")</script></head><body>
{FILTERS}
{header(root, current, pill)}
{body}
{footer()}
{DOODLE_JS}{scripts}
</body></html>"""

def retrofit(path, root, current=None, pill=None):
    """Give an older page the shared header nav, pages.css and the RSS link."""
    import re
    s = open(path).read()
    s = re.sub(r'<header class="top".*?</header>', lambda m: header(root, current, pill), s, count=1, flags=re.S)
    if "pages.css" not in s:
        s = s.replace(f'<link rel="stylesheet" href="{root}assets/style.css">', f'<link rel="stylesheet" href="{root}assets/style.css"><link rel="stylesheet" href="{root}assets/pages.css">', 1)
    if "application/rss+xml" not in s:
        s = s.replace("</head>", f'<link rel="alternate" type="application/rss+xml" title="Masfoofa" href="{BASE}/feed.xml"></head>', 1)
    open(path, "w").write(s)
