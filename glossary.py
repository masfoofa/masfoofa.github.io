#!/usr/bin/env python3
"""Builds glossary/index.html. Add terms to TERMS; tag the issue that introduced them."""
import os, json
from shell import page
from doodles import matrix

# (english, arabic, topic, meaning_en, meaning_ar, issue)
TERMS = [
 ("matrix","مصفوفة","Computing","A table of numbers in rows and columns. A gene-expression table and a protein's coordinates are both matrices.","جدول من الأرقام في صفوف وأعمدة. جدول التعبير الجيني وإحداثيات البروتين كلاهما مصفوفة.",""),
 ("isoform","نسخة الجين","Omics","One of the forms a single gene can produce.","واحدة من الصيغ التي يمكن أن يصنعها الجين نفسه.","01"),
 ("alternative splicing","التضفير البديل","Omics","The cell's choice of which exons stay in the final RNA.","اختيار الخلية أي الإكسونات تبقى في الـ RNA النهائي.","01"),
 ("junction read","قراءة الوصلة","Omics","A sequencing read that jumps from one exon to another, revealing which splicing choice was made.","قراءة تسلسل تقفز من إكسون إلى آخر، فتكشف أي اختيار في التضفير حدث.","01"),
 ("paired design","تصميم الأزواج","Statistics","Comparing two samples from the same person, such as a tumour and its normal tissue.","مقارنة عينتين من الشخص نفسه، مثل الورم ونسيجه الطبيعي.","01"),
 ("long-read sequencing","القراءات الطويلة","Omics","Sequencing that reads a whole RNA or DNA molecule from start to end.","تسلسل يقرأ جزيء RNA أو DNA كاملاً من بدايته إلى نهايته.","01"),
 ("exon","إكسون","Omics","A stretch of a gene that is kept in the mature RNA.","جزء من الجين يبقى في الـ RNA الناضج.",""),
 ("intron","إنترون","Omics","A stretch of a gene that is cut out of the RNA before it is used.","جزء من الجين يُقصّ من الـ RNA قبل استخدامه.",""),
 ("transcript","نسخة RNA","Omics","An RNA molecule copied from a gene.","جزيء RNA منسوخ من جين.",""),
 ("read","قراءة","Omics","One short piece of sequence produced by a sequencing machine.","قطعة تسلسل قصيرة واحدة يُنتجها جهاز التسلسل.",""),
 ("RNA-seq","تسلسل الـ RNA","Omics","Sequencing all the RNA in a sample to measure which genes are active and how much.","تسلسل كل الـ RNA في العينة لقياس أي الجينات نشطة وبأي قدر.",""),
 ("FASTQ","FASTQ","Computing","A text file of reads, each with its sequence and a quality score for every base.","ملف نصي للقراءات، لكل قراءة تسلسلها ودرجة جودة لكل قاعدة.",""),
 ("FASTA","FASTA","Computing","A text file of sequences, each starting with a line that begins with >.","ملف نصي للتسلسلات، يبدأ كل تسلسل بسطر يبدأ بالعلامة >.",""),
 ("VCF","VCF","Computing","A table of genetic variants: position, reference base, new base and quality.","جدول للمتغيرات الجينية: الموقع والقاعدة المرجعية والقاعدة الجديدة والجودة.",""),
 ("alignment","المحاذاة","Omics","Placing each read at the spot in the genome it most likely came from.","وضع كل قراءة في المكان من الجينوم الذي جاءت منه على الأرجح.",""),
 ("variant","متغيّر","Omics","A position where a genome differs from the reference genome.","موقع يختلف فيه جينوم ما عن الجينوم المرجعي.",""),
 ("normalisation","التطبيع","Statistics","Adjusting counts so samples sequenced to different depths can be compared fairly.","تعديل الأعداد حتى نقارن بعدل بين عينات سُلسلت بأعماق مختلفة.",""),
 ("differential expression","التعبير التفاضلي","Statistics","Testing which genes change their expression between conditions.","اختبار أي الجينات يتغيّر تعبيرها بين حالتين.",""),
 ("p-value","القيمة الاحتمالية","Statistics","How surprising a result would be if nothing were really going on. Small means surprising.","مدى غرابة النتيجة لو لم يكن هناك أي أثر حقيقي. القيمة الصغيرة تعني نتيجة غريبة.",""),
 ("false discovery rate (FDR)","معدل الاكتشاف الخاطئ","Statistics","The share of your 'significant' results you expect to be false, when testing thousands of genes at once.","النسبة المتوقعة من نتائجك «الدالة» التي ستكون خاطئة، عندما تختبر آلاف الجينات معاً.",""),
 ("PCA","تحليل المكونات الرئيسية","Statistics","A way to squeeze thousands of measurements into a few axes, so similar samples sit together on a plot.","طريقة لضغط آلاف القياسات في محاور قليلة، فتتجاور العينات المتشابهة على الرسم.",""),
 ("heatmap","خريطة حرارية","Statistics","A matrix drawn as coloured squares, so patterns across genes and samples show at a glance.","مصفوفة مرسومة كمربعات ملوّنة، فتظهر الأنماط بين الجينات والعينات بنظرة واحدة.",""),
 ("pathway enrichment","إثراء المسارات","Omics","Asking whether your list of changed genes holds more genes from a known pathway than chance would give.","السؤال: هل تحوي قائمة جيناتك المتغيرة جينات من مسار معروف أكثر مما تعطيه الصدفة؟",""),
 ("protein structure","بنية البروتين","Structure","The 3D position of every atom in a protein.","موقع كل ذرة في البروتين في الأبعاد الثلاثة.",""),
 ("PDB","بنك بيانات البروتين","Structure","The public archive of experimentally solved structures of proteins and nucleic acids.","الأرشيف العام للبنى المحلولة تجريبياً للبروتينات والأحماض النووية.",""),
 ("AlphaFold","AlphaFold","Structure","An AI model that predicts a protein's 3D structure from its sequence.","نموذج ذكاء اصطناعي يتنبأ ببنية البروتين ثلاثية الأبعاد من تسلسله.",""),
 ("pLDDT","pLDDT","Structure","AlphaFold's confidence for each residue, from 0 to 100. Below 50 usually means disordered or unknown.","ثقة AlphaFold في كل حمض أميني، من 0 إلى 100. ما دون 50 يعني غالباً منطقة غير منتظمة أو غير معروفة.",""),
 ("docking","الالتحام الجزيئي","Structure","Predicting how and how strongly a small molecule fits into a protein pocket.","التنبؤ بكيف وبأي قوة يستقر جزيء صغير في جيب البروتين.",""),
 ("molecular dynamics (MD)","الديناميكا الجزيئية","Structure","Simulating how every atom of a molecule moves over time, step by tiny step.","محاكاة حركة كل ذرة في الجزيء عبر الزمن، خطوة صغيرة بعد خطوة.",""),
 ("force field","حقل القوة","Structure","The set of equations and numbers that say how atoms push and pull on each other in a simulation.","مجموعة المعادلات والأرقام التي تحدد كيف تتجاذب الذرات وتتنافر في المحاكاة.",""),
 ("RMSD","RMSD","Structure","The average distance between two versions of a structure. In MD, how far it drifts from the start.","متوسط المسافة بين نسختين من البنية. في المحاكاة، مقدار ابتعادها عن البداية.",""),
 ("RMSF","RMSF","Structure","How much each residue wobbles during a simulation.","مقدار اهتزاز كل حمض أميني خلال المحاكاة.",""),
 ("reproducible","قابل للتكرار","Computing","Anyone can rerun your analysis with your code and data and get the same numbers.","يستطيع أي شخص إعادة تحليلك بكودك وبياناتك والحصول على الأرقام نفسها.",""),
]
TERMS.sort(key=lambda t: t[0].lower())
TOPICS = [("All","الكل"),("Omics","الأوميكس"),("Structure","البنية"),("Statistics","الإحصاء"),("Computing","الحوسبة")]

chips = "".join(f'<button class="chip" data-t="{en}" aria-pressed="{str(en=="All").lower()}">{en} <span lang="ar">{ar}</span></button>' for en, ar in TOPICS)
rows = ""
for en, ar, top, men, mar, iss in TERMS:
    src = f'<a class="from" href="../issues/{iss}/">Issue {iss}</a>' if iss else ""
    rows += f'''<article class="term" data-t="{top}"><div class="names"><h2>{en}</h2><h3 lang="ar" dir="rtl">{ar}</h3><span class="topic">{top}</span>{src}</div>
<p>{men}</p><p lang="ar" dir="rtl">{mar}</p></article>'''

body = f'''<main><div class="pagehead"><div><p class="kicker">Glossary · المسرد</p><h1>Words of the field, in Arabic.</h1>
<p class="sub">Every term we use, with its Arabic name and a one-line meaning. It grows with every issue.</p>
<p class="sub" lang="ar" dir="rtl">كل مصطلح نستخدمه، باسمه العربي ومعناه في سطر واحد. يكبر مع كل عدد.</p></div>{matrix(ink="#1E1A17")}</div>
<div class="wrap"><div class="gtools"><input id="q" type="search" placeholder="Search in English or Arabic · ابحث بالعربية أو الإنجليزية" aria-label="Search the glossary">
<div class="chips" role="group" aria-label="Topic">{chips}</div><p class="count" id="count"></p></div>
<div class="terms" id="terms">{rows}</div><p class="empty" id="none" hidden>No term matches. Tell us which one to add: reply to any issue email.</p></div></main>'''

JS = r'''<script>(function(){var q=document.getElementById("q"),T=document.querySelectorAll(".term"),t="All";
function norm(s){return s.toLowerCase().replace(/[ً-ْـ]/g,"").replace(/[أإآ]/g,"ا").replace(/ة/g,"ه").replace(/ى/g,"ي")}
T.forEach(function(e){e.dataset.s=norm(e.textContent)});
function go(){var v=norm(q.value.trim()),n=0;T.forEach(function(e){var ok=(t==="All"||e.dataset.t===t)&&(!v||e.dataset.s.indexOf(v)>-1);e.hidden=!ok;if(ok)n++});
document.getElementById("count").textContent=n+" terms · عدد المصطلحات: "+n;document.getElementById("none").hidden=n>0}
q.addEventListener("input",go);document.querySelectorAll(".chip").forEach(function(b){b.onclick=function(){t=b.dataset.t;
document.querySelectorAll(".chip").forEach(function(x){x.setAttribute("aria-pressed",x===b)});go()}});go()})()</script>'''

os.makedirs("glossary", exist_ok=True)
open("glossary/index.html","w").write(page("glossary/","Glossary · Masfoofa","Bioinformatics, omics and structural biology terms with their Arabic names and one-line meanings.",
 "Masfoofa Arabic-English bioinformatics glossary: searchable cards of terms with Arabic names, topic filters (omics, structure, statistics, computing) and one-line meanings in both languages.",
 body,"../","glossary/",css=("glossary.css",),scripts=JS))
print("built glossary:", len(TERMS), "terms")
