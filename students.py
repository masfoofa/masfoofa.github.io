#!/usr/bin/env python3
"""Builds students/index.html. Add finished work to PROJECTS and people to STUDENTS."""
import os
from shell import page
from doodles import kidsun, laptop, dna, cell

# dict(title=, title_ar=, kind="Capstone"|"Cohort preprint", who=[...], summary=, links=[(label,url)])
PROJECTS = []
# dict(name=, name_ar=, role=, github=, photo=None)
STUDENTS = []

if PROJECTS:
    cards = "".join(f'''<article class="pcard"><span class="kind">{p["kind"]}</span><h2>{p["title"]}</h2><h3 lang="ar" dir="rtl">{p["title_ar"]}</h3>
<p>{p["summary"]}</p><p class="who">{" · ".join(p["who"])}</p><p class="links">{" ".join(f'<a href="{u}">{l}</a>' for l,u in p["links"])}</p></article>''' for p in PROJECTS)
else:
    cards = "".join(f'''<article class="pcard ghost">{d()}<span class="kind">{k}</span><h2>{t}</h2><p>{s}</p></article>''' for d,k,t,s in [
        (dna,"Cohort preprint","Spring 2027","Cohort 1's shared project on public data, posted on bioRxiv with every student as an author."),
        (laptop,"Capstones","One per student","Each student's own question, answered end to end on real public data, with code anyone can rerun."),
        (cell,"Your work here","Cohort 2","Join the next cohort, and your project is the next one on this page.")])

body = f'''<main><div class="pagehead"><div><p class="kicker">Students · الطلاب</p><h1>Built by Masfoofa students.</h1>
<p class="sub">Every project here was done by students in Iraq on real public data, with the code and data open for anyone to check.</p>
<p class="sub" lang="ar" dir="rtl">كل مشروع هنا أنجزه طلاب في العراق على بيانات عامة حقيقية، والكود والبيانات مفتوحة لمن يريد التحقق.</p></div>{kidsun()}</div>
<div class="wrap">
<p class="status">Cohort 1 starts in January 2027. Their work appears here as it is finished. · <span lang="ar" dir="rtl">الدفعة الأولى تبدأ في كانون الثاني 2027، وتظهر أعمالها هنا عند اكتمالها.</span></p>
<div class="pgrid">{cards}</div>
<section class="bar3"><div><h3>What every project has</h3><p>A clear question, public data only, code on GitHub that reruns with one command, and an honest section on what it cannot prove.</p></div>
<div lang="ar" dir="rtl"><h3>ما يجمع كل المشاريع</h3><p>سؤال واضح، وبيانات عامة فقط، وكود على GitHub يُعاد تشغيله بأمر واحد، وقسم صادق عمّا لا يستطيع المشروع إثباته.</p></div>
<div><h3>Want to be next?</h3><p>Start the <a href="../training/">training path</a>, and reply to any issue email to ask about the next cohort.</p></div></section>
</div></main>'''

os.makedirs("students", exist_ok=True)
open("students/index.html","w").write(page("students/","Students · Masfoofa","Projects built by Masfoofa students in Iraq on real public data, with open code.",
 "Masfoofa student showcase page: cards for cohort projects and capstones by students in Iraq, each with code and data links; currently shows upcoming Cohort 1 placeholders and how to join.",
 body,"../","students/",css=("students.css",)))
print("built students")
