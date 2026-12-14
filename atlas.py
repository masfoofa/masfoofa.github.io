#!/usr/bin/env python3
"""Builds atlas/index.html: proteins behind genetic diseases common in Iraq and the region, explained in 3D."""
import os
from shell import page
from doodles import cell
def L(en, ar, tag="span"): return f'<{tag} class="t-en">{en}</{tag}><{tag} class="t-ar" dir="rtl">{ar}</{tag}>'
P = "../protein/"
def v(acc, mut, label=None): return f'<a class="vbtn" href="{P}?id={acc}&mut={mut}">{label or mut}</a>'
def src(items): return '<p class="srcs">' + " · ".join(f'<a href="{u}">{t}</a>' for t,u in items) + '</p>'

ENTRIES = [
 dict(id="hbb", gene="HBB", acc="P68871", en="Sickle cell disease", ar="فقر الدم المنجلي", prot_en="Haemoglobin β chain", prot_ar="سلسلة بيتا في الهيموغلوبين",
  why_en="A common inherited blood disorder in southern Iraq: about 6.5% of people in Basra carry the sickle gene.",
  why_ar="من أشيع أمراض الدم الوراثية في جنوب العراق: نحو 6.5% من سكان البصرة يحملون جين المنجلية.",
  vars=[v("P68871","E7V","Glu7Val (HbS)")],
  look_en="One change, glutamate to valine near the start of the chain, puts an oily patch on the protein's surface. On its own the protein still folds normally, so the model looks almost unchanged. The damage happens between molecules: when oxygen is low, the oily patches make haemoglobin stick together into long fibres that bend red cells into sickles. This is a lesson in what a single-chain structure cannot show.",
  look_ar="تغيير واحد، من غلوتامات إلى فالين قرب بداية السلسلة، يضع بقعة كارهة للماء على سطح البروتين. البروتين نفسه ما زال ينطوي طبيعياً، لذا يبدو النموذج شبه بلا تغيير. الضرر يحدث بين الجزيئات: عند نقص الأكسجين تلتصق البقع الكارهة للماء ببعضها فيتجمع الهيموغلوبين في ألياف طويلة تحني خلايا الدم الحمراء إلى شكل المنجل. درس في ما لا تستطيع بنية سلسلة واحدة إظهاره.",
  note_en="Numbering: HbS is often written β6 Glu→Val, counting without the first methionine. UniProt and the explainer count it, so it is position 7.",
  note_ar="الترقيم: يُكتب HbS غالباً β6 Glu→Val دون عدّ الميثيونين الأول. UniProt والمفسّر يعدّانه، لذا هو الموقع 7.",
  srcs=[("Basra carrier rate, Blood Research 2019","https://pmc.ncbi.nlm.nih.gov/articles/PMC6439302")]),
 dict(id="thal", gene="HBB", acc="P68871", en="β-thalassaemia", ar="الثلاسيميا بيتا", prot_en="Haemoglobin β chain", prot_ar="سلسلة بيتا في الهيموغلوبين",
  why_en="Haemoglobin disorders, thalassaemias included, are among the most common inherited diseases in Arab countries, which is why many run premarital carrier screening.",
  why_ar="اضطرابات الهيموغلوبين، ومنها الثلاسيميا، من أشيع الأمراض الوراثية في البلدان العربية، ولهذا يُجري كثير منها فحص الحاملين قبل الزواج.",
  vars=[f'<a class="vbtn" href="{P}?id=P68871">{L("Open β-globin","افتح بيتا غلوبين")}</a>'],
  look_en="Most β-thalassaemia variants do not change one amino acid. They break splicing, stop the chain early or lower how much is made. So the problem is how much protein there is, not its shape, and a 3D structure is the wrong tool. Knowing when structure cannot help is part of reading it well.",
  look_ar="معظم متغيرات الثلاسيميا بيتا لا تغيّر حمضاً أمينياً واحداً. إنها تُفسد التضفير، أو توقف السلسلة مبكراً، أو تقلل الكمية المصنوعة. فالمشكلة في كمية البروتين لا في شكله، والبنية ثلاثية الأبعاد ليست الأداة المناسبة. أن تعرف متى لا تفيد البنية جزء من قراءتها جيداً.",
  note_en="", note_ar="",
  srcs=[("Haemoglobinopathies in Arab countries, 2013","https://pmc.ncbi.nlm.nih.gov/articles/PMC3666833")]),
 dict(id="mefv", gene="MEFV", acc="O15553", en="Familial Mediterranean fever (FMF)", ar="حمى البحر الأبيض المتوسط العائلية", prot_en="Pyrin", prot_ar="البايرين",
  why_en="FMF is common among Arabs, Armenians, Jews and Turks. In a large Arab series, five variants explained most mutations, with M694V the most frequent.",
  why_ar="حمى البحر المتوسط شائعة بين العرب والأرمن واليهود والأتراك. في سلسلة عربية كبيرة فسّرت خمسة متغيرات معظم الطفرات، وكان M694V الأكثر تكراراً.",
  vars=[v("O15553","M694V"),v("O15553","M680I"),v("O15553","V726A"),v("O15553","E148Q")],
  look_en="Three of the classic variants (M694V, M680I, V726A) cluster in one small domain at the end of pyrin, the B30.2 (SPRY) domain. Load them one after another and watch them land near each other. E148Q sits far away, in a region with low model confidence, and is generally considered milder: a good case for asking how much a structure can say about each variant.",
  look_ar="ثلاثة من المتغيرات الكلاسيكية (M694V و M680I و V726A) تتجمع في نطاق صغير واحد في نهاية البايرين، هو نطاق B30.2 (SPRY). حمّلها واحداً بعد الآخر وراقبها تقع قرب بعضها. أما E148Q فيقع بعيداً في منطقة ثقة النموذج فيها منخفضة، ويُعد عموماً أخف: مثال جيد للسؤال عن مقدار ما تقوله البنية عن كل متغير.",
  note_en="", note_ar="",
  srcs=[("MEFV mutations in Arabs, Semin Arthritis Rheum 2005","https://pubmed.ncbi.nlm.nih.gov/15942916/"),("MEFV mutation review, 2021","https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8060170/")]),
 dict(id="g6pd", gene="G6PD", acc="P11413", en="G6PD deficiency (favism)", ar="نقص إنزيم G6PD (الفوال)", prot_en="Glucose-6-phosphate dehydrogenase", prot_ar="نازعة هيدروجين الغلوكوز-6-فوسفات",
  why_en="The most common inherited blood disorder among Iraqis. The Mediterranean variant explained about three quarters of deficient men in Baghdad and nearly 88% in a Kurdish cohort in Duhok.",
  why_ar="أشيع اضطراب دم وراثي بين العراقيين. فسّر المتغير المتوسطي نحو ثلاثة أرباع الرجال المصابين بالنقص في بغداد، ونحو 88% في مجموعة كردية في دهوك.",
  vars=[v("P11413","S188F","Ser188Phe (Mediterranean)")],
  look_en="A small serine is replaced by a large, oily phenylalanine. Load it and check what the explainer reports: is the spot buried or on the surface, and how close is it to the enzyme's functional sites? Then compare with how much enzyme activity carriers of this variant keep. Structure gives you hypotheses; enzyme measurements test them.",
  look_ar="يُستبدل السيرين الصغير بفينيل ألانين كبير كاره للماء. حمّله وانظر ما يقوله المفسّر: هل الموقع مدفون أم على السطح، وكم يبعد عن المواقع الوظيفية للإنزيم؟ ثم قارن ذلك بمقدار نشاط الإنزيم الذي يحتفظ به حاملو هذا المتغير. البنية تعطيك فرضيات، وقياسات الإنزيم تختبرها.",
  note_en="", note_ar="",
  srcs=[("G6PD variants in Baghdad, BMC Blood Disorders 2012","https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3323424/"),("G6PD in Iraqi Kurds, BMC Blood Disorders 2010","https://link.springer.com/doi/10.1186/1471-2326-10-6")]),
 dict(id="pah", gene="PAH", acc="P00439", en="Phenylketonuria (PKU)", ar="بيلة الفينيل كيتون", prot_en="Phenylalanine hydroxylase", prot_ar="هيدروكسيلاز الفينيل ألانين",
  why_en="PKU is most frequent in European and Middle Eastern countries. R261Q is one of the variants shared across Mediterranean and Middle Eastern populations.",
  why_ar="بيلة الفينيل كيتون أكثر تكراراً في البلدان الأوروبية والشرق أوسطية. و R261Q من المتغيرات المشتركة بين شعوب البحر المتوسط والشرق الأوسط.",
  vars=[v("P00439","R261Q")],
  look_en="Many PKU variants do not hit the active site at all; they make the enzyme fold less stably. Load R261Q and see where it sits relative to the active site and the core. This idea, a protein that is unstable rather than broken, is why some patients respond to a drug that helps the enzyme fold.",
  look_ar="كثير من متغيرات بيلة الفينيل كيتون لا تمس الموقع النشط إطلاقاً؛ إنها تجعل طيّ الإنزيم أقل استقراراً. حمّل R261Q وانظر أين يقع بالنسبة للموقع النشط واللب. هذه الفكرة، بروتين غير مستقر لا معطوب، هي سبب استجابة بعض المرضى لدواء يساعد الإنزيم على الطي.",
  note_en="", note_ar="",
  srcs=[("PKU review, Human Genomics 2022","https://link.springer.com/article/10.1186/s40246-022-00398-9"),("PAH mutations in Egyptian patients, 2008","https://link.springer.com/10.1007/BF03657009")]),
 dict(id="cftr", gene="CFTR", acc="P13569", en="Cystic fibrosis", ar="التليف الكيسي", prot_en="CFTR chloride channel", prot_ar="قناة الكلوريد CFTR",
  why_en="Less frequent in Arab populations than in Europe, and the variants differ: in a Bahraini cohort N1303K was among the most common alleles, while F508del, Europe's main variant, was less common.",
  why_ar="أقل تكراراً بين الشعوب العربية منه في أوروبا، والمتغيرات مختلفة: في مجموعة بحرينية كان N1303K من أشيع الأليلات، بينما كان F508del، المتغير الأوروبي الرئيسي، أقل شيوعاً.",
  vars=[v("P13569","N1303K"),f'<a class="vbtn" href="{P}?id=P13569&mut=508">{L("Position 508 (F508del)","الموقع 508 (F508del)")}</a>'],
  look_en="CFTR is a large membrane channel with two ATP-binding domains. N1303K lies in the second one. F508del is a deletion, not a substitution, so the explainer can show where position 508 is but not model the change. Variant type matters as much as variant position.",
  look_ar="CFTR قناة غشائية كبيرة فيها نطاقان لربط ATP، ويقع N1303K في الثاني منهما. أما F508del فهو حذف لا استبدال، لذا يستطيع المفسّر أن يريك أين يقع الموقع 508 لكنه لا ينمذج التغيير. نوع المتغير مهم بقدر موقعه.",
  note_en="", note_ar="",
  srcs=[("CFTR in Bahrain, Mol Genet Genomics 2024","https://pmc.ncbi.nlm.nih.gov/articles/PMC11093839"),("N1303K, 2015","https://pmc.ncbi.nlm.nih.gov/articles/PMC4449874")]),
]

cards = ""
for e in ENTRIES:
    cards += f'''<article class="acard" id="{e["id"]}"><div class="ahead"><div>{L("<h2>"+e["en"]+"</h2>","<h2>"+e["ar"]+"</h2>","div")}
<p class="gene"><b>{e["gene"]}</b> · {L(e["prot_en"],e["prot_ar"])} · <a href="{P}?id={e["acc"]}">{e["acc"]}</a></p></div></div>
<h4>{L("Why it matters here","لماذا يهمنا هنا")}</h4>{L("<p>"+e["why_en"]+"</p>","<p>"+e["why_ar"]+"</p>","div")}
<h4>{L("Open in 3D","افتح بالأبعاد الثلاثة")}</h4><div class="vrow">{"".join(e["vars"])}</div>
<h4>{L("What to look for","ما الذي تبحث عنه")}</h4>{L("<p>"+e["look_en"]+"</p>","<p>"+e["look_ar"]+"</p>","div")}
{L('<p class="anote">'+e["note_en"]+'</p>','<p class="anote">'+e["note_ar"]+'</p>',"div") if e["note_en"] else ""}
{src(e["srcs"])}</article>'''

body = f'''<main class="tool"><div class="pagehead"><div><p class="kicker">Atlas · أطلس</p>
{L("<h1>The proteins behind our region’s genetic diseases.</h1>","<h1>البروتينات وراء الأمراض الوراثية في منطقتنا.</h1>","div")}
{L('<p class="sub">Diseases that are common in Iraq and the Arab world, traced to the protein and the variant, and opened in 3D with an explanation in Arabic. For learning how structure helps, and where it does not.</p>','<p class="sub">أمراض شائعة في العراق والعالم العربي، نتتبعها إلى البروتين والمتغير، ونفتحها بالأبعاد الثلاثة مع شرح بالعربية. لتتعلم كيف تساعد البنية، وأين لا تساعد.</p>',"div")}
<div class="lsw" role="group" aria-label="Language"><button data-l="ar">العربية</button><button data-l="en">English</button></div></div>{cell(ink="#1E1A17")}</div>
<div class="wrap">
<div class="warnbox">{L("<b>For education, not diagnosis.</b> Nothing here says whether a person has or will develop a disease. Questions about your own or your family’s results belong with a doctor or genetic counsellor.","<b>للتعلم لا للتشخيص.</b> لا شيء هنا يقول إن كان شخص مصاباً بمرض أو سيصاب به. أسئلتك عن نتائجك أو نتائج عائلتك مكانها عند الطبيب أو المستشار الوراثي.","div")}</div>
<nav class="toc">{"".join(f'<a href="#{e["id"]}">{L(e["en"],e["ar"])}</a>' for e in ENTRIES)}</nav>
{cards}
<p class="credit">Structures from AlphaFold DB, annotations from UniProt, variant scores from AlphaMissense, all through the Masfoofa protein explainer. Population figures are from the studies linked under each entry. Variant positions use UniProt numbering. Suggest a disease to add by replying to any Masfoofa issue email.</p>
</div></main>'''

os.makedirs("atlas", exist_ok=True)
open("atlas/index.html","w").write(page("atlas/","Atlas: proteins behind our region’s genetic diseases · Masfoofa",
 "Sickle cell, thalassaemia, FMF, G6PD deficiency, PKU and cystic fibrosis: the proteins and variants common in Iraq and the Arab world, opened in 3D and explained in Arabic and English.",
 "Masfoofa atlas page: cards for genetic diseases common in Iraq and the Arab world (sickle cell, beta-thalassaemia, familial Mediterranean fever, G6PD deficiency, phenylketonuria, cystic fibrosis), each with why it matters regionally, buttons opening specific variants in the protein explainer, what to look for in the structure, and linked sources. Education, not diagnosis.",
 body,"../","atlas/",css=("bi.css","tools.css","atlas.css"),scripts='<script src="../assets/bi.js"></script>'))
print("built atlas")
