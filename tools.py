#!/usr/bin/env python3
"""Builds tools/index.html: the tools hub."""
import os
from shell import page
from doodles import laptop
def L(en, ar, tag="span"): return f'<{tag} class="t-en">{en}</{tag}><{tag} class="t-ar" dir="rtl">{ar}</{tag}>'
TOOLS=[("../protein/","Protein explainer","مفسّر البروتين","Search any gene or protein, see it in 3D, and get a plain reading of it and of any mutation.","ابحث عن أي جين أو بروتين، وشاهده بالأبعاد الثلاثة، واقرأ شرحاً بسيطاً له ولأي طفرة.","TP53 R175H"),
 ("report-card/","Simulation report card","بطاقة تقييم المحاكاة","Drop your GROMACS .xvg files: settling, drift, repeat runs and a journal checklist, explained.","أسقط ملفات .xvg من GROMACS: الاستقرار والانجراف والمحاكيات المكررة وقائمة تحقق المجلة، مشروحة.","rmsd.xvg"),
 ("gromacs-errors/","GROMACS error explainer","مفسّر أخطاء GROMACS","Paste an error and get what it means and how to fix it, from a hand-checked library.","الصق الخطأ وخذ معناه وطريقة إصلاحه، من مكتبة مُراجعة يدوياً.","Fatal error:"),
 ("../training/try/","Code playground","ملعب الكود","Run Python and R from the training path in your browser, with the course data loaded.","شغّل بايثون وR من مسار التدريب في متصفحك، مع بيانات المسار جاهزة.","import pandas")]
cards="".join(f'<a class="tcard" href="{h}"><code class="ltr">{c}</code>{L("<h2>"+en+"</h2>","<h2>"+ar+"</h2>","div")}{L("<p>"+de+"</p>","<p>"+da+"</p>","div")}<span class="go">{L("Open →","افتح ←")}</span></a>' for h,en,ar,de,da,c in TOOLS)
body=f'''<main class="tool"><div class="pagehead"><div><p class="kicker">Tools · الأدوات</p>
{L("<h1>Tools that explain, not just compute.</h1>","<h1>أدوات تشرح، لا تحسب فقط.</h1>","div")}
{L('<p class="sub">Free, in your browser, in Arabic and English. Each one tells you what the result means and what it cannot tell you.</p>','<p class="sub">مجانية، في متصفحك، بالعربية والإنجليزية. كل أداة تخبرك ماذا تعني النتيجة وما لا تستطيع قوله.</p>',"div")}
<div class="lsw" role="group" aria-label="Language"><button data-l="ar">العربية</button><button data-l="en">English</button></div></div>{laptop()}</div>
<div class="wrap"><div class="tgrid">{cards}</div>
<p class="muted" style="margin-top:22px">{L('Also see the <a href="../atlas/">atlas of proteins behind our region’s genetic diseases</a>.','وانظر أيضاً <a href="../atlas/">أطلس البروتينات وراء الأمراض الوراثية في منطقتنا</a>.')}</p></div></main>'''
os.makedirs("tools",exist_ok=True)
open("tools/index.html","w").write(page("tools/","Tools · Masfoofa","Free browser tools for structural bioinformatics, in Arabic and English: protein explainer, simulation report card, GROMACS error explainer and a code playground.",
 "Masfoofa tools hub: four cards linking to the protein explainer, simulation report card, GROMACS error explainer and the Python/R code playground, bilingual Arabic and English.",
 body,"../","tools/",css=("bi.css","tools.css"),scripts='<script src="../assets/bi.js"></script>'))
print("built tools hub")
