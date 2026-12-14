#!/usr/bin/env python3
"""Builds tools/report-card/index.html"""
import os
from shell import page
from doodles import laptop
def L(en, ar, tag="span"): return f'<{tag} class="t-en">{en}</{tag}><{tag} class="t-ar" dir="rtl">{ar}</{tag}>'

body = f'''<main class="tool"><div class="pagehead"><div><p class="kicker">Tools · Simulation report card · بطاقة تقييم المحاكاة</p>
{L("<h1>Is your simulation ready to publish?</h1>","<h1>هل محاكاتك جاهزة للنشر؟</h1>","div")}
{L('<p class="sub">Drop your GROMACS .xvg files. We find where the system settled, check for drift, compare repeat runs, explain every curve in plain words, and check you against a published journal checklist.</p>','<p class="sub">أسقط ملفات .xvg من GROMACS. نحدد أين استقر النظام، ونفحص الانجراف، ونقارن المحاكيات المكررة، ونشرح كل منحنى بكلمات بسيطة، ونقيسك على قائمة تحقق منشورة في مجلة علمية.</p>',"div")}
<div class="lsw" role="group" aria-label="Language"><button data-l="ar">العربية</button><button data-l="en">English</button></div></div>{laptop()}</div>
<div class="wrap">
<label id="drop" class="drop"><input id="file" type="file" accept=".xvg,.txt,.dat" multiple hidden>
 <b>{L("Drop .xvg files here, or tap to choose","أسقط ملفات .xvg هنا، أو انقر للاختيار")}</b>
 <span class="muted">{L("RMSD, RMSF, radius of gyration, temperature, pressure, density, energy, H-bonds, SASA. Several runs of the same quantity are compared.","RMSD و RMSF ونصف قطر الدوران والحرارة والضغط والكثافة والطاقة والروابط الهيدروجينية و SASA. المحاكيات المتعددة للكمية نفسها تُقارن.")}</span>
 <span class="muted small">{L("Your files stay on your device. Nothing is uploaded.","ملفاتك تبقى على جهازك. لا يُرفع شيء.")}</span></label>
<div class="btnrow"><button id="example" class="ghostb">{L("Try with example files","جرّب بملفات مثال")}</button><button id="clear" class="ghostb">{L("Clear","امسح")}</button></div>
<div id="flist" class="flist"></div>
<div id="out" hidden>
 <div id="verdict" class="verdict"></div>
 <h2>{L("Each quantity, explained","كل كمية، مشروحة")}</h2><div id="series" class="series"></div>
 <h2>{L("Repeat runs","المحاكيات المكررة")}</h2><div id="reps" class="card"></div>
 <h2>{L("Journal checklist","قائمة تحقق المجلة")}</h2>
 <p class="muted">{L("Items adapted from the reliability and reproducibility checklist that Communications Biology asks simulation papers to fill in. We pre-fill what your files can show; you answer the rest.","البنود مقتبسة من قائمة الموثوقية وقابلية التكرار التي تطلبها مجلة Communications Biology من أوراق المحاكاة. نملأ مسبقاً ما تُظهره ملفاتك، وتجيب أنت عن الباقي.")}</p>
 <div class="card"><p id="ckscore" class="ckscore"></p><div id="ck" class="ck"></div></div>
 <div class="btnrow"><button id="md">{L("Download report (Markdown)","نزّل التقرير (Markdown)")}</button><button id="print" class="ghostb">{L("Print or save as PDF","اطبع أو احفظ PDF")}</button></div>
</div>
<section class="how card"><h3>{L("How it decides","كيف يحكم")}</h3>
{L("<p><b>Settling period:</b> we choose the start point that leaves the most statistically independent data after it (the automated equilibration method of Chodera, 2016). <b>Drift:</b> after settling, a straight-line trend larger than the normal noise means the quantity is still changing. <b>Uncertainty:</b> we correct the error bars for correlation between frames. These are aids to judgement, not proof of convergence.</p>",
   "<p><b>فترة الاستقرار:</b> نختار نقطة البداية التي تترك بعدها أكبر قدر من البيانات المستقلة إحصائياً (طريقة الكشف التلقائي عن الاستقرار لـ Chodera، 2016). <b>الانجراف:</b> بعد الاستقرار، أي اتجاه خطي أكبر من التذبذب الطبيعي يعني أن الكمية ما زالت تتغير. <b>عدم اليقين:</b> نصحح أشرطة الخطأ لترابط الإطارات المتتالية. هذه أدوات تساعد الحكم، وليست دليلاً على التقارب.</p>","div")}
</section>
<p class="credit">Checklist adapted from “Reliability and reproducibility checklist for molecular dynamics simulations”, <i>Communications Biology</i> 6, 268 (2023), CC BY 4.0. Equilibration detection after J. D. Chodera, <i>J. Chem. Theory Comput.</i> 12, 1799 (2016). For research and education.</p>
</div></main>'''

os.makedirs("tools/report-card", exist_ok=True)
open("tools/report-card/index.html","w").write(page("tools/report-card/","Simulation report card · Masfoofa",
 "Drop GROMACS .xvg files and get a plain-language reading of your simulation, an equilibration and drift check, repeat-run comparison and a journal checklist. Runs in your browser.",
 "Masfoofa simulation report card: drag-and-drop GROMACS xvg files, automatic equilibration detection, drift and uncertainty checks, plots with the settling period shaded, plain-language notes in Arabic and English, comparison of repeat runs, and a pre-filled reliability checklist from Communications Biology with export to Markdown.",
 body,"../../","tools/",css=("bi.css","tools.css"),scripts='<script src="../../assets/bi.js"></script><script src="../../assets/reportcard.js"></script>'))
print("built report card")
