#!/usr/bin/env python3
"""Builds issues/index.html (archive) and feed.xml (RSS). Add each new issue to ISSUES."""
import os
from email.utils import format_datetime
from datetime import datetime, timezone, timedelta
from html import escape
from shell import page, BASE
from doodles import protein

ISSUES = [  # newest first
 dict(n="01", date="2026-12-13", url="issues/01/",
      en="Counting a gene can hide the story", ar="عدُّ الجين قد يُخفي القصة",
      sum_en="LAMP2 isoforms in colorectal cancer, a critical read of a long-read pan-cancer paper, the week's news, and gene versus isoform explained.",
      sum_ar="نسخ LAMP2 في سرطان القولون، وقراءة ناقدة لورقة بالقراءات الطويلة على عشرة أنواع من السرطان، وأخبار الأسبوع، والفرق بين الجين والنسخة."),
]

def nice(d):
    return datetime.strptime(d, "%Y-%m-%d").strftime("%-d %B %Y")

cards = "".join(f'''<li><a class="icard" href="../{i["url"].split("issues/")[1]}"><span class="num">{i["n"]}</span><div>
<span class="date">Issue {i["n"]} · {nice(i["date"])}</span><h2>{i["en"]}</h2><h3 lang="ar" dir="rtl">{i["ar"]}</h3>
<p>{i["sum_en"]}</p><p lang="ar" dir="rtl">{i["sum_ar"]}</p></div></a></li>''' for i in ISSUES)

body = f'''<main><div class="pagehead"><div><p class="kicker">Newsletter · النشرة</p><h1>Every issue.</h1>
<p class="sub">Weekly, in Arabic and English: what we built, a paper read critically, the field's news, and one idea explained properly.</p>
<p class="sub" lang="ar" dir="rtl">كل أسبوع بالعربية والإنجليزية: ما بنيناه، وورقة نقرؤها بعين ناقدة، وأخبار المجال، وفكرة واحدة مشروحة كما يجب.</p></div>{protein()}</div>
<div class="wrap"><ol class="issues">{cards}</ol></div></main>'''

os.makedirs("issues", exist_ok=True)
open("issues/index.html", "w").write(page("issues/", "Issues · Masfoofa", "Every Masfoofa issue: structural bioinformatics and omics, in Arabic and English.",
    "Masfoofa newsletter archive: a list of all weekly issues with their number, date, English and Arabic titles and summaries, newest first.", body, "../", "issues/"))

items = ""
for i in ISSUES:
    dt = datetime.strptime(i["date"], "%Y-%m-%d").replace(hour=9, tzinfo=timezone(timedelta(hours=3)))
    items += f"""<item><title>{escape(f'Issue {i["n"]}: {i["en"]} · {i["ar"]}')}</title><link>{BASE}/{i["url"]}</link><guid>{BASE}/{i["url"]}</guid>
<pubDate>{format_datetime(dt)}</pubDate><description>{escape(i["sum_en"] + " " + i["sum_ar"])}</description></item>"""
open("feed.xml", "w").write(f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>Masfoofa · مصفوفة</title><link>{BASE}/</link>
<atom:link href="{BASE}/feed.xml" rel="self" type="application/rss+xml"/>
<description>Structural bioinformatics and omics, explained clearly. Weekly, in Arabic and English.</description><language>ar</language>
{items}</channel></rss>
""")
print("built issues archive + feed")
