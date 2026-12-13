#!/usr/bin/env python3
"""Builds training/index.html. Run after build.py:  python3 training.py"""
import os
from doodles import FILTERS, dna, protein, matrix, laptop, cell, kidsun, arrow

BASE = "https://masfoofa.github.io"
SUB = "https://masfoofa.substack.com"
REPO = "https://github.com/masfoofa/training"
T = f"{REPO}/tree/main"
OUT = "training"

STAGES = [  # n, weeks, ar title, en title, ar can, en can, tools, lessons
 ("0","1","تجهيز حاسوبك","Set up your computer",
  "لينكس وبيئة برمجية نظيفة ومحرر كود ونسختك الخاصة من المستودع، على حاسوبك العادي.",
  "Linux, a clean coding environment, an editor and your own copy of the course, on an ordinary laptop.",
  "Ubuntu (WSL) · conda · VS Code · Git","0.1–0.4"),
 ("1","2–3","لينكس وسطر الأوامر","Linux and the command line",
  "تفحص ملفات بيانات حقيقية الحجم وتلخّصها من الطرفية فقط، وتكتب سكربتات تعمل على عشرات الملفات دفعة واحدة.",
  "Inspect and summarise real-sized data files from the terminal, and write scripts that run over dozens of files at once.",
  "grep · awk · pipes · bash · ssh · tmux","1.1–1.9 + project"),
 ("2","4–6","بايثون للمعلوماتية الحيوية","Python for bioinformatics",
  "تكتب أدوات تقرأ FASTA و FASTQ و VCF و GFF، وتحلل جداول كبيرة، وترسم نتائجك بوضوح.",
  "Write tools that read FASTA, FASTQ, VCF and GFF, analyse large tables, and plot results clearly.",
  "pandas · matplotlib · Biopython · Jupyter","2.1–2.7 + project"),
 ("3","7–9","لغة R","R for omics",
  "تنظّف جداول التعبير الجيني وتلخّصها وترسمها، وتكتب تقريراً كاملاً قابلاً للتكرار.",
  "Clean, summarise and plot gene-expression tables, and write a complete reproducible report.",
  "tidyverse · ggplot2 · Bioconductor · Quarto","3.1–3.6 + project"),
 ("4","10–13","الأوميكس","Omics",
  "تأخذ RNA-seq من القراءات الخام إلى الجينات المتغيرة والمسارات، وتستدعي المتغيرات من قراءات DNA، وتعرف أين تجد بيانات السرطان العامة.",
  "Take RNA-seq from raw reads to changed genes and pathways, call variants from DNA reads, and find large public cancer datasets.",
  "fastp · salmon · DESeq2 · bwa · bcftools · TCGA","4.1–4.7 + project"),
 ("5","14–17","المعلوماتية الحيوية البنيوية","Structural bioinformatics",
  "تختار بنية بروتين وتحكم على جودتها، وتضع طفرة في سياقها، وتُجري التحاماً جزيئياً، وتشغّل محاكاة ديناميكا جزيئية كاملة وتحللها.",
  "Choose and judge a protein structure, place a mutation in context, dock a ligand, and run and analyse a full molecular-dynamics simulation.",
  "PDB · AlphaFold · ChimeraX · Vina · GROMACS · MDAnalysis","5.1–5.8 + project"),
 ("6","18–20","المشروع الختامي","Capstone",
  "تختار سؤالك، وتجد بيانات عامة حقيقية، وتحللها من البداية إلى النهاية، وتكتب ما وجدت وما لا تستطيع إثباته. نراجعه معك.",
  "Pick your own question, find real public data, analyse it end to end, and write what you found and what you cannot prove. We review it with you.",
  "your question · real public data","project + review"),
]
DOOD = [laptop, matrix, dna, matrix, cell, protein, kidsun]

def path(lang):
    ar = lang == "ar"
    out = []
    for i,(n,w,ta,te,ca,ce,tools,les) in enumerate(STAGES):
        d = DOOD[i]() if DOOD[i] not in (matrix,) else matrix(ink="#1E1A17")
        wk = f'الأسبوع <bdi dir="ltr">{w}</bdi>' if ar and "–" not in w else (f'الأسابيع <bdi dir="ltr">{w}</bdi>' if ar else f"Week{'s' if '–' in w else ''} {w}")
        if ar:
            ls = "مشروع ومراجعة" if les.startswith("project") else f'الدروس <bdi dir="ltr">{les.split(" ")[0]}</bdi>' + (" ومشروع" if "project" in les else "")
        else:
            ls = les
        out.append(f'''<li class="stage"><span class="node">{n}</span><div class="card">
<div class="card-top"><span class="wk" dir="{'rtl' if ar else 'ltr'}">{wk}</span><span class="ls" dir="{'rtl' if ar else 'ltr'}">{ls}</span></div>
<h3>{ta if ar else te}</h3><p>{ca if ar else ce}</p><p class="tools" dir="ltr">{tools}</p>
<a href="{T}/stage{n}">{'افتح المرحلة' if ar else 'Open stage'} {n} {'←' if ar else '→'}</a></div></li>''')
    return '<ol class="path">' + "\n".join(out) + "</ol>"

CHECK = """<pre dir="ltr"><code>python3 check.py 1.5   # check lesson 1.5
python3 check.py 1     # check all of Stage 1

✅ 1.5a  correct
❌ 1.5b  not yet. Hint: sort before uniq -c
⏳ 1.6   not started</code></pre>"""

AR = f"""
<p class="lead">مسار مجاني ومكتوب لتعلّم المعلوماتية الحيوية بيديك، في عشرين أسبوعاً تقريباً: من حاسوب عادي إلى محاكاة ديناميكا جزيئية كاملة ومشروع على بيانات حقيقية.</p>
<p>نريد أن يستطيع كل طالب وباحث في العراق أن يعمل على بيانات حقيقية، ويفهم ما تقوله، وينشر منها. الدروس بالعربية، والأوامر والكود بالإنجليزية كما ستراها في العمل.</p>
<section><h2>كيف يعمل</h2>
<div class="steps"><div><span>1</span><h3>اقرأ واكتب بنفسك</h3><p>كل درس نص قصير وأوامر تكتبها في الطرفية بنفسك، لا تنسخها نسخاً أعمى.</p></div>
<div><span>2</span><h3>حلّ التمرين</h3><p>في نهاية كل درس تمرين، تضع إجابتك في مجلد <code>answers/</code>.</p></div>
<div><span>3</span><h3>افحص فوراً</h3><p>الفاحص يخبرك إن كانت إجابتك صحيحة، ويعطيك تلميحاً إن لم تكن، من دون أن يكشف الحل.</p></div></div>
{CHECK}
<p class="note">الفاحص يقارن ناتجك ببصمة مشفّرة للناتج الصحيح، وبعض التمارين تُفحص على ملفات تُصنع عشوائياً في كل مرة، فلا يكفي أن تحفظ رقماً.</p></section>
<section><h2>المسار</h2>{path("ar")}</section>
<section><h2>تحتاج إلى</h2><ul>
<li>حاسوب عادي، Windows أو Mac أو Linux. لا تحتاج إلى خادم ولا بطاقة رسومية.</li>
<li>اتصال بالإنترنت للتثبيت في المرحلة 0 فقط.</li>
<li>بضع ساعات في الأسبوع، والرغبة في أن تخطئ وتصحّح.</li></ul>
<p class="note">بيانات المراحل 1 إلى 4 تعليمية مصطنعة صُنعت لهذا المسار، وفي المرحلتين 5 و6 ننتقل إلى بنى وبيانات عامة حقيقية.</p></section>
"""
EN = f"""
<p class="lead">A free, written path for learning bioinformatics with your own hands, in about twenty weeks: from an ordinary laptop to a full molecular-dynamics simulation and a project on real data.</p>
<p>We want every student and researcher in Iraq to be able to work with real data, understand what it says, and publish from it. Lessons are written in Arabic; commands and code stay in English, as you will meet them at work.</p>
<section><h2>How it works</h2>
<div class="steps"><div><span>1</span><h3>Read and type it yourself</h3><p>Each lesson is short text plus commands you type in the terminal yourself, not copy blindly.</p></div>
<div><span>2</span><h3>Solve the exercise</h3><p>Every lesson ends with an exercise. Your answer goes in the <code>answers/</code> folder.</p></div>
<div><span>3</span><h3>Check it at once</h3><p>The checker tells you whether you got it right, and gives a hint if not, without revealing the answer.</p></div></div>
{CHECK}
<p class="note">The checker compares your output with a hashed fingerprint of the right one, and some exercises are checked on files generated fresh each time, so memorising a number is not enough.</p></section>
<section><h2>The path</h2>{path("en")}</section>
<section><h2>What you need</h2><ul>
<li>An ordinary computer, Windows, Mac or Linux. No server, no GPU.</li>
<li>An internet connection, only for installing in Stage 0.</li>
<li>A few hours a week, and willingness to get things wrong and fix them.</li></ul>
<p class="note">Stages 1–4 use synthetic teaching data made for this path. Stages 5 and 6 move to real public structures and data.</p></section>
"""

TITLE = "Training path · Masfoofa"
DESC = "A free, written path to learn bioinformatics with your own hands: Linux, Python, R, omics and structural bioinformatics, with automatic checking at every step. Lessons in Arabic."
PAGE = f"""<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}</title><meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}"><meta property="og:description" content="{DESC}"><meta property="og:image" content="{BASE}/assets/og.png"><meta property="og:type" content="website">
<meta name="theme-color" content="#F6EEE3"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
<meta name="claude:search" content="Masfoofa training path page, bilingual Arabic and English, warm cream design with hand-drawn animated doodles. Explains how the free bioinformatics course works with an automatic checker, then shows seven stages (0 to 6) as a vertical path from Linux to omics, structural bioinformatics and a capstone, linking to the GitHub repository.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Geist+Mono&family=Noto+Kufi+Arabic:wght@500;600&family=Noto+Naskh+Arabic:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/style.css"><link rel="stylesheet" href="../assets/issue.css"><link rel="stylesheet" href="../assets/training.css">
<script>document.documentElement.classList.add("js")</script></head><body>
{FILTERS}
<header class="top" dir="ltr"><a class="brand" href="../" aria-label="Masfoofa home"><img src="../assets/wordmark.svg" alt="مصفوفة" width="150" height="40"><span class="latin">Masfoofa</span></a>
<a class="pill" href="{REPO}">Start on GitHub</a></header>
<main class="issue training">
<div class="issue-hero">
  <div class="meta" dir="ltr"><span>Training path · مسار التدريب</span><span>Free · مجاني</span></div>
  <div class="hero-row">
    <div><h1 lang="ar" class="t-ar">تعلّم المعلوماتية الحيوية بيديك</h1><h1 lang="en" dir="ltr" class="t-en">Learn bioinformatics with your own hands.</h1>
    <p class="cta"><a class="btn" href="{T}/stage0/0.1-linux.md"><span class="t-ar">ابدأ من الدرس 0.1</span><span class="t-en">Start at lesson 0.1</span></a> <a class="btn ghost" href="try/"><span class="t-ar">جرّب الكود في المتصفح</span><span class="t-en">Try the code in your browser</span></a></p></div>
    {laptop()}
  </div>
  <div class="switch" role="tablist" aria-label="Language" dir="ltr">
    <button role="tab" data-lang="ar" aria-selected="true">العربية</button><button role="tab" data-lang="en" aria-selected="false">English</button>
  </div>
</div>
<article lang="ar" dir="rtl" class="body active" id="ar">{AR}</article>
<article lang="en" dir="ltr" class="body" id="en">{EN}</article>
<section class="signup" id="subscribe" dir="ltr"><div>{arrow()}<h2>Follow the path as it opens.</h2><p>We are testing with a small pilot group first. Subscribe for new stages, and reply to any issue email if you want to join the pilot.</p></div>
<div class="embed"><iframe src="{SUB}/embed" title="Subscribe to Masfoofa" loading="lazy" frameborder="0" scrolling="no"></iframe>
<p class="alt">Trouble with the box? Subscribe on <a href="{SUB}/subscribe" target="_blank" rel="noopener">Substack</a>.</p></div></section>
</main>
<footer class="foot" dir="ltr"><span lang="ar">مصفوفة</span> · Masfoofa<span class="sep"></span>Lessons and data CC BY 4.0 · Code MIT<span class="sep"></span><a href="{REPO}">github.com/masfoofa/training</a></footer>
<script>(function(){{
var html=document.documentElement,btns=document.querySelectorAll('.switch button');
function set(l){{document.querySelectorAll('article.body').forEach(function(a){{a.classList.toggle('active',a.id===l)}});
btns.forEach(function(b){{b.setAttribute('aria-selected',b.dataset.lang===l)}});html.lang=l;html.dir=l==='ar'?'rtl':'ltr';
document.querySelectorAll('.t-ar').forEach(function(e){{e.hidden=l!=='ar'}});document.querySelectorAll('.t-en').forEach(function(e){{e.hidden=l!=='en'}});try{{localStorage.setItem('mf-lang',l)}}catch(e){{}}}}
btns.forEach(function(b){{b.addEventListener('click',function(){{set(b.dataset.lang)}})}});
var q=new URLSearchParams(location.search).get('lang'),s=null;try{{s=localStorage.getItem('mf-lang')}}catch(e){{}}
set(q==='en'||q==='ar'?q:(s||'ar'));
var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target)}}}})}},{{threshold:.3}});
document.querySelectorAll('.doodle').forEach(function(d){{io.observe(d)}});}})()</script>
</body></html>"""

os.makedirs(OUT, exist_ok=True)
open(f"{OUT}/index.html","w").write(PAGE)
print("built training")

from shell import retrofit
retrofit("training/index.html", "../", "training/", ("https://github.com/masfoofa/training", "Start on GitHub"))
