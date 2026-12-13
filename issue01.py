#!/usr/bin/env python3
"""Builds issues/01/index.html. Run after build.py:  python3 issue01.py"""
import os, shutil, re
from doodles import FILTERS, dna, protein, matrix, laptop, cell, kidsun, arrow

BASE = "https://masfoofa.github.io"
SUB = "https://masfoofa.substack.com"
REPO = "https://github.com/abdullahayder29/lamp2-crc-isoform-switch"
DOI = "https://doi.org/10.5281/zenodo.24846457"
OUT = "issues/01"

AR = f"""
<p class="lead">كل بنية بروتين مصفوفة، وكل جدول تعبير جيني مصفوفة. هنا نقرأ هذه المصفوفات معاً، كل أسبوع.</p>
<p>في هذا العدد الأول نبدأ بسؤال يبدو بسيطاً: هل يكفي أن نعدّ جيناً لنفهم ما يحدث له؟ جوابنا، من دراسة عملنا عليها ومن ورقة حديثة على عشرة أنواع من السرطان: ليس دائماً. أحياناً يبقى الرقم ثابتاً بينما تتغير القصة تحته.</p>
<p>في كل عدد ستجد ما عملنا عليه، وورقة نقرؤها بعين ناقدة، وأخبار الأسبوع، وفكرة واحدة مشروحة كما يجب، وكوداً يمكنك تشغيله بنفسك.</p>

<section id="ar-bench"><div class="sec-head">{protein()}<div><span class="sec-kicker">من طاولتنا</span><h2>عدُّ الجين قد يُخفي القصة</h2></div></div>
<p>الجين LAMP2 يُنتج ثلاث نسخ (isoforms) تختلف في آخر جزء منها فقط: LAMP2A وLAMP2B وLAMP2C. النسخة A هي المستقبِل الذي تعتمد عليه الخلية في نوع من الالتهام الذاتي اسمه الالتهام الذاتي بوساطة المرافقات (CMA). أما B فلها أدوار أخرى.</p>
<p>سألنا سؤالاً بسيطاً: في سرطان القولون والمستقيم، هل يتغير توازن هذه النسخ؟</p>
<p><b>ماذا فعلنا:</b> استخدمنا بيانات عامة فقط (TCGA وGTEx وGEO). الجزء الأخير من كل نسخة يأتي من إكسون مختلف، لذلك عددنا في كل عينة القراءات التي تقفز من الإكسون 8 إلى الإكسون الأخير الخاص بالنسخة A، ثم الخاص بالنسخة B، وحسبنا حصة B من مجموعهما.</p>
<p><b>لماذا الأزواج؟</b> قارنّا ورم كل مريض بنسيجه الطبيعي المجاور. هكذا يُقارَن كل شخص بنفسه، فتختفي الفروق بين الناس في العمر والجنس والخلفية الجينية، ويبقى الفرق الذي يصنعه الورم.</p>
<p><b>ماذا وجدنا:</b></p>
<ul>
<li>في 49 زوجاً من الورم والنسيج الطبيعي من المريض نفسه، ارتفعت حصة LAMP2B في 42 زوجاً (86%؛ و41 إذا استبعدنا عينات البارافين المؤرشفة FFPE).</li>
<li>وسيط حصة B كان 0.28 في الأورام مقابل 0.17 في النسيج الطبيعي.</li>
<li>في عضيات القولون (organoids)، رفع تنشيط مسار WNT أو طفرة APC حصة B. وفي الفئران، ظهر الاتجاه نفسه في 7 من 11 مقارنة، ولم تنعكس أي مقارنة.</li>
</ul>
<p class="stat"><b>الإحصاء:</b> وسيط التغير داخل كل زوج كان <span dir="ltr">+1.04</span> على مقياس log2 لنسبة B إلى A، أي أن النسبة تضاعفت تقريباً (فاصل ثقة 95% بطريقة bootstrap: من 0.59 إلى 1.25). اختبار ويلكوكسون للأزواج: <span dir="ltr">p ≈ 6 × 10⁻¹⁰</span>.</p>
<figure><img src="lamp2-paired-shift.png" alt="حصة LAMP2B في 49 زوجاً من الورم والنسيج الطبيعي" width="1120" height="1040" loading="lazy"><figcaption>كل خط مريض واحد، من نسيجه الطبيعي إلى ورمه. الخطوط البرتقالية ارتفعت فيها حصة LAMP2B، والخط الأسود يصل بين الوسيطين.</figcaption></figure>
<p><b>لماذا نثق بهذا الاتجاه:</b> أعدنا الحساب بكود مستقل كُتب من الصفر، فحصلنا على الأعداد نفسها لكل عينة (719 من 719). وبقي الاتجاه ثابتاً مهما غيّرنا الحد الأدنى لعدد القراءات، من 5 إلى 40.</p>
<p><b>الكود والبيانات:</b> كل السكربتات والجداول متاحة للجميع على <a href="{REPO}">GitHub</a>، ومؤرشفة على Zenodo برقم <a href="{DOI}" dir="ltr">10.5281/zenodo.24846457</a>. يمكنك إعادة كل رقم في هذا القسم بنفسك.</p>
<p><b>ما لا تستطيع هذه النتيجة إثباته:</b> لم نقِس البروتين، ولم نقِس نشاط الالتهام الذاتي نفسه. ما رأيناه تغيّر في الـ RNA، وهو ارتباط لا يثبت سبباً. والأنسجة خليط من خلايا مختلفة، فقد يأتي جزء من الفرق من اختلاف تركيبها. خطوتنا التالية لا تكون بالبيانات العامة وحدها، بل بتجربة في المختبر.</p>
<aside class="expert"><span class="tag">للمختصين</span><h3>ماذا يقول العمل السابق؟</h3>
<p>أغلب الدراسات السابقة تصف LAMP2A بأنه <em>مرتفع</em> في سرطان القولون: في أنسجة الأورام (<a href="https://pesquisa.bvsalud.org/nicaragua/resource/es/mdl-38108078">PMID 38108078</a>)، وفي خطوط خلايا مقاومة لـ 5-FU (<a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC7974415">Xuan et al. 2021</a>)، ومرتبطاً بسوء الإنذار ومقاومة السيسبلاتين (<a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC11078844">Shi et al. 2024</a>).</p>
<p>قد يبدو هذا معاكساً لنتيجتنا، لكن المقياسين مختلفان: نحن نقيس <em>حصة</em> B من النسختين على مستوى الـ RNA، وهم قاسوا غالباً <em>كمية</em> LAMP2A بالبروتين أو qPCR، وكثير منها في خطوط خلايا. يمكن أن ترتفع الكمية الكلية بينما تميل الحصة نحو B. حل هذا التناقض يحتاج قياس البروتينين معاً في الأنسجة نفسها، وهذا سؤال مفتوح نتمنى أن يختبره أحد.</p></aside>
</section>

<section id="ar-paper"><div class="sec-head">{dna()}<div><span class="sec-kicker">نادي المجلة</span><h2>ورقة قرأناها هذا الأسبوع</h2></div></div>
<p class="ref"><a href="https://doi.org/10.1002/imm3.70061" dir="ltr">Long-Read Pan-Cancer Transcriptomics Unravel Distinct Alteration Trends Between Gene and Isoform Expression in Tumorigenesis</a> <span>(iMetaMed، 2026، وصول مفتوح)</span></p>
<p>قرأ الباحثون (Ding وزملاؤه، من مستشفى فوشان الشعبي الأول في الصين) نصوصاً كاملة الطول بتقنية Nanopore من 144 زوجاً من الورم والنسيج الطبيعي في عشرة أعضاء، بين 8 و20 زوجاً لكل عضو. رصدوا 296,465 نسخة، 77% منها معروفة سابقاً.</p>
<p>النتيجة الأهم: على مستوى الجين، تشابهت الأورام فيما بينها أكثر من الأنسجة الطبيعية، واتجهت نحو حالة شبيهة بالخلايا الجذعية (1,227 جيناً «متقارباً» مقابل 681 «متباعداً»). أما على مستوى النسخ فلم يظهر هذا التقارب: 85% من النسخ الخاصة بالأورام كانت خاصة بعضو واحد، ولم تظهر أي نسخة ورمية في الأعضاء العشرة كلها. ووجدوا جينات تتغير نسخها دون أن يتغير مستواها الكلي، مثل DUT في أورام الكبد، وIBSP وFANCL.</p>
<p><b>لماذا تهمّنا:</b> هي القصة نفسها التي رأيناها في LAMP2، لكن على عشرة أنواع من السرطان. وهي تذكّرنا بحدود طريقتنا: نحن رأينا اختياراً واحداً في التضفير عبر قراءات قصيرة، بينما القراءات الطويلة ترى النص كاملاً.</p>
<p><b>حدودها كما يذكرها المؤلفون:</b> العينات أنسجة كاملة، فلا يمكن نسب كل تغيّر إلى الخلايا السرطانية وحدها. ويحتاج الأمر إلى قراءات طويلة على مستوى الخلية الواحدة. وليس لديهم متابعة سريرية كاملة.</p>
<div class="verdict"><div class="yes"><h3>ما أقنعنا</h3><p>المقارنة بالأزواج من المريض نفسه؛ وأكثر من 80% من وصلات التضفير دعمتها قراءات قصيرة مستقلة؛ وتأكيد 9 من 12 اندماجاً جينياً بتجارب PCR وتسلسل Sanger؛ ونشر الكود كاملاً على GitHub.</p></div>
<div class="no"><h3>ما لم يقنعنا بعد</h3><ul>
<li><b>تعريف «النسخة الخاصة بالورم» متساهل.</b> يكفي أن تظهر النسخة في ورم واحد بمستوى 1 CPM، أي حوالي 6 قراءات بعمق 5.8 مليون قراءة للعينة، وأن تغيب عن الأنسجة الطبيعية. بهذا العمق، قد يكون الغياب مجرد صدفة في العدّ.</li>
<li><b>العينات قليلة لكل عضو.</b> لم يجدوا أي تغيّر في نسب النسخ في سرطانات عنق الرحم وبطانة الرحم والمستقيم والمعدة، ويعترفون بأن ضعف القوة الإحصائية سبب محتمل. ومن هذه الأعضاء حُذف أكبر عدد من العينات (10 من عنق الرحم و8 من المعدة).</li>
<li><b>نظام النقاط يعيد ما نعرفه.</b> يحصل الجين على الدرجة الكاملة إذا كان جيناً سرطانياً معروفاً في CGC أو متغيراً في TCGA، فليس غريباً أن تتصدّر TP53 وRB1.</li>
<li><b>التوافق بين المنصتين متوسط.</b> الارتباط بين القراءات الطويلة والقصيرة يتراوح بين 0.66 و0.74 تقريباً.</li></ul></div></div>
<p><b>ما سنتحقق منه لو كانت البيانات بين أيدينا:</b> هل تتكرر أهم النسخ «الخاصة بالأورام» في بيانات قصيرة مستقلة مثل TCGA؟ وكم منها يبقى إذا طلبنا أن تظهر في ورمين على الأقل؟ هذا اختبار رخيص ومتاح للجميع، وهو ما فعلناه مع LAMP2.</p>
</section>

<section id="ar-news"><div class="sec-head">{matrix(ink="#1E1A17")}<div><span class="sec-kicker">الأخبار</span><h2>هذا الأسبوع في المجال</h2></div></div>
<div class="news"><span class="n">01</span><div><h3>وكيل ذكاء اصطناعي يعالج بيانات cryo-EM <small>10 ديسمبر</small></h3>
<p>أعلنت OpenAI مع Ligo Biosciences اختباراً من 100 مهمة اسمه CryoAnalysisBench. في ثلاث عينات قياسية، وصل نموذجها GPT-6.2 Astra إلى دقة خرائط ضمن 0.1 Å من القيم المنشورة. <b>لماذا يهم:</b> معالجة بيانات cryo-EM تأخذ أسابيع من عمل الخبراء. <b>لكن:</b> الأداء بمستوى الخبراء كان أساساً على المعقدات الأسهل، وأحياناً أفسد قرار خاطئ مبكر بقية التحليل.</p>
<p class="take"><b>رأينا:</b> الرقم المهم ليس السرعة، بل هل يكتشف الوكيل أخطاءه بنفسه. نراه مساعداً يسرّع عمل الخبير، لا بديلاً عنه. <a href="https://openai.com/index/reconstructing-molecular-structures-with-ai/">المصدر</a></p></div></div>
<div class="news"><span class="n">02</span><div><h3>تصميم تسلسلات RNA وDNA من الشكل <small>7 ديسمبر</small></h3>
<p>نشر مختبر David Baker أداتين في Nature Methods: RFDpoly تولّد أشكالاً ثلاثية الأبعاد جديدة للـ RNA والـ DNA ومعقداتها مع البروتين، وNA-MPNN تقترح التسلسل الذي سيطوى إلى ذلك الشكل، وتتنبأ بأي تسلسل DNA يفضّل بروتين معيّن أن يرتبط به. <b>لماذا يهم:</b> ما فعلته أدوات مثل ProteinMPNN للبروتينات يمتد الآن إلى الأحماض النووية.</p>
<p class="take"><b>رأينا:</b> أدوات التصميم تساوي قيمة التجارب التي تختبرها. الجزء الذي نقرؤه أولاً هو اختبار تصاميم الـ RNA في مختبر Rhiju Das في Stanford، المنشور في ورقة منفصلة في Science. <a href="https://www.geekwire.com/2026/from-proteins-to-rna-nobel-laureate-david-bakers-uw-institute-expands-its-ai-design-toolkit/">المصدر</a></p></div></div>
<div class="news"><span class="n">03</span><div><h3>منهجية العام 2026 <small>4 ديسمبر</small></h3>
<p>اختارت Nature Methods «التشويش الخلوي على مستوى الجينوم»: إيقاف آلاف الجينات بتقنية CRISPR في تجربة واحدة، ثم قراءة أثر كل منها بتسلسل الخلية الواحدة. <b>لماذا يهم:</b> ننتقل من وصف ما نراه في الخلايا إلى اختبار ما الذي يسببه.</p>
<p class="take"><b>رأينا:</b> لمن يعمل بالبيانات العامة مثلنا، هذه التجارب أقرب شيء إلى تجربة سببية يمكن تنزيلها. <a href="https://www.nature.com/articles/s41592-026-03414-1">المصدر</a></p></div></div>
</section>

<section id="ar-idea"><div class="sec-head">{cell(ink="#1E1A17")}<div><span class="sec-kicker">فكرة واحدة</span><h2>الجين مقابل النسخة</h2></div></div>
<p>الجين الواحد قد يُنتج أكثر من نسخة. عند التضفير البديل، تختار الخلية أي الإكسونات تحتفظ بها. في LAMP2، كل النسخ تشترك في البداية نفسها، وتختلف فقط في الإكسون الأخير، فتنتهي بذيل مختلف.</p>
<p>عندما نقيس «تعبير الجين»، نجمع كل هذه النسخ في رقم واحد. لو ارتفعت نسخة وانخفضت أخرى بالقدر نفسه، يبقى الرقم ثابتاً، وتضيع القصة.</p>
<p>الحل: قراءات الوصلات (junction reads). هي القراءات التي تقفز من إكسون إلى آخر، فتخبرنا مباشرة أي اختيار حدث.</p>
<figure class="wide"><img src="lamp2-isoforms-diagram.png" alt="إكسونات LAMP2 ونهاياتها الثلاث" width="1800" height="760" loading="lazy"><figcaption>كل النسخ تبدأ بالإكسونات نفسها، ثم تقفز من الإكسون 8 إلى واحد من ثلاثة إكسونات أخيرة. القراءة التي تعبر هذه القفزة تخبرنا أي نسخة صُنعت.</figcaption></figure>
</section>

<section id="ar-try"><div class="sec-head">{laptop()}<div><span class="sec-kicker">جرّب بنفسك</span><h2>احسب حصة B</h2></div></div>
<p>لديك عدد القراءات التي تقفز إلى الإكسون الخاص بكل نسخة. احسب حصة B بهذه الأسطر:</p>
<pre dir="ltr"><code>import math

a, b = 120, 45          # reads for isoform A and B
share_b = b / (a + b)    # B's share
ratio = math.log2((b + 0.5) / (a + 0.5))
print(f"B share = {{share_b:.2f}}, log2 ratio = {{ratio:.2f}}")</code></pre>
<p>نضيف 0.5 حتى لا نقسم على صفر عندما تكون إحدى القيم صفراً.</p>
</section>

<section id="ar-gloss"><h2 class="plain">مسرد هذا العدد</h2>
<table><thead><tr><th>بالعربية</th><th>English</th><th>المعنى</th></tr></thead><tbody>
<tr><td>نسخة الجين</td><td dir="ltr">isoform</td><td>واحدة من الصيغ التي يمكن أن يصنعها الجين نفسه</td></tr>
<tr><td>التضفير البديل</td><td dir="ltr">alternative splicing</td><td>اختيار الخلية أي الإكسونات تبقى في الـ RNA النهائي</td></tr>
<tr><td>قراءة الوصلة</td><td dir="ltr">junction read</td><td>قراءة تسلسل تقفز من إكسون إلى آخر، فتكشف أي اختيار حدث</td></tr>
<tr><td>تصميم الأزواج</td><td dir="ltr">paired design</td><td>مقارنة عينتين من الشخص نفسه، مثل الورم ونسيجه الطبيعي</td></tr>
<tr><td>القراءات الطويلة</td><td dir="ltr">long-read sequencing</td><td>تسلسل يقرأ جزيء RNA كاملاً من بدايته إلى نهايته</td></tr>
</tbody></table></section>

<section class="closing"><h2 class="plain">دورك</h2>
<p>هل تعرف جيناً تتغير نسخه دون أن يتغير مستواه الكلي؟ أخبرنا به في <a href="{SUB}">تعليقات النشرة</a>، وقد نكتب عنه في عدد قادم.</p>
<p>إن وجدت في هذا العدد فائدة، أرسله لزميل واحد. ومسار التدريب المجاني، من Linux إلى المحاكاة البنيوية، يفتح قريباً.</p></section>
"""

EN = f"""
<p class="lead">Every protein structure is a matrix. So is every gene-expression table. Each week we read them together.</p>
<p>This first issue starts with a question that sounds simple: is counting a gene enough to know what is happening to it? Our answer, from a study we worked on and from a recent paper across ten cancer types: not always. Sometimes the number stays flat while the story underneath it changes.</p>
<p>In every issue you will find what we worked on, a paper we read critically, the week's news, one idea explained properly, and code you can run yourself.</p>

<section id="en-bench"><div class="sec-head">{protein()}<div><span class="sec-kicker">From our bench</span><h2>Counting a gene can hide the story</h2></div></div>
<p>The LAMP2 gene makes three isoforms that differ only at their very end: LAMP2A, LAMP2B and LAMP2C. LAMP2A is the receptor a cell needs for chaperone-mediated autophagy (CMA), one way of recycling its own proteins. LAMP2B does other jobs.</p>
<p>Our question was simple: in colorectal cancer, does the balance between these isoforms change?</p>
<p><b>What we did:</b> we used public data only (TCGA, GTEx, GEO). Each isoform's tail comes from a different last exon, so in every sample we counted the reads that jump from exon 8 into A's last exon and into B's, then took B's share of the two.</p>
<p><b>Why pairs?</b> We compared each patient's tumour with their own nearby normal tissue. Each person is compared with themselves, so differences in age, sex and genetic background drop out, and what remains is the difference the tumour makes.</p>
<p><b>What we found:</b></p>
<ul>
<li>In 49 tumour–normal pairs from the same patients, the LAMP2B share rose in 42 (86%; 41 if archival FFPE samples are left out).</li>
<li>The median LAMP2B share was 0.28 in tumours against 0.17 in normal tissue.</li>
<li>In colon organoids, switching on WNT signalling or mutating APC raised the LAMP2B share. In mice, 7 of 11 comparisons pointed the same way, and none reversed.</li>
</ul>
<p class="stat"><b>The statistics:</b> the median within-pair change was +1.04 on the log2 scale of the B-to-A ratio, so the ratio roughly doubled (bootstrap 95% CI 0.59 to 1.25). Wilcoxon signed-rank test: p ≈ 6 × 10⁻¹⁰.</p>
<figure><img src="lamp2-paired-shift.png" alt="LAMP2B share in 49 tumour and normal pairs" width="1120" height="1040" loading="lazy"><figcaption>Each line is one patient, from their normal tissue to their tumour. Orange lines are the ones where the LAMP2B share rose; the black line joins the two medians.</figcaption></figure>
<p><b>Why we trust the direction:</b> we recomputed everything with independent code written from scratch and got identical counts for every sample (719 of 719). The direction held whatever minimum read count we used, from 5 to 40.</p>
<p><b>Code and data:</b> every script and table is public on <a href="{REPO}">GitHub</a> and archived on Zenodo as <a href="{DOI}">10.5281/zenodo.24846457</a>. You can rerun every number in this section yourself.</p>
<p><b>What this cannot prove:</b> we measured no protein and no autophagy activity. What we saw is a change in RNA, an association rather than a cause. Tissue is a mix of cell types, so part of the difference may come from composition. The next step needs an experiment at the bench, not more public data.</p>
<aside class="expert"><span class="tag">For the specialists</span><h3>What does earlier work say?</h3>
<p>Most earlier studies describe LAMP2A as <em>raised</em> in colorectal cancer: in tumour tissue (<a href="https://pesquisa.bvsalud.org/nicaragua/resource/es/mdl-38108078">PMID 38108078</a>), in 5-FU-resistant cell lines (<a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC7974415">Xuan et al. 2021</a>), and linked to poor prognosis and cisplatin resistance (<a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC11078844">Shi et al. 2024</a>).</p>
<p>That can look like the opposite of our result, but the measures differ. We measure B's <em>share</em> of the two isoforms at the RNA level; they mostly measured the <em>amount</em> of LAMP2A by protein or qPCR, often in cell lines. Total LAMP2A can rise while the share tilts towards B. Settling it needs both proteins measured in the same tissues, an open question we hope someone tests.</p></aside>
</section>

<section id="en-paper"><div class="sec-head">{dna()}<div><span class="sec-kicker">Journal club</span><h2>A paper we read this week</h2></div></div>
<p class="ref"><a href="https://doi.org/10.1002/imm3.70061">Long-Read Pan-Cancer Transcriptomics Unravel Distinct Alteration Trends Between Gene and Isoform Expression in Tumorigenesis</a> <span>(iMetaMed, 2026, open access)</span></p>
<p>The authors (Ding and colleagues, at the First People's Hospital of Foshan, China) read full-length transcripts with Nanopore sequencing from 144 tumour–normal pairs across ten organs, 8 to 20 pairs per organ. They found 296,465 isoforms, 77% of them already known.</p>
<p>The headline: at the gene level, tumours looked more alike than normal tissues did, shifting towards a stem-like state (1,227 "convergent" genes against 681 "divergent" ones). At the isoform level there was no such convergence: 85% of tumour-specific isoforms belonged to a single organ, and no tumour isoform appeared in all ten. Some genes changed their isoforms with almost no change in total level, such as DUT in liver tumours, and IBSP and FANCL.</p>
<p><b>Why it matters to us:</b> it is the LAMP2 story across ten cancer types. It also shows the limit of our own approach: we saw one splicing choice through short reads, while long reads see the whole transcript.</p>
<p><b>Limits the authors state:</b> the samples are bulk tissue, so not every change can be pinned on cancer cells; single-cell long reads are needed for that; and the cohort lacks full clinical follow-up.</p>
<div class="verdict"><div class="yes"><h3>What convinced us</h3><p>Paired samples from the same patient; over 80% of splice junctions backed by independent short reads; 9 of 12 fusions confirmed by PCR and Sanger sequencing; and all the code published on GitHub.</p></div>
<div class="no"><h3>What has not convinced us yet</h3><ul>
<li><b>"Tumour-specific" is defined loosely.</b> An isoform qualifies if it reaches 1 CPM in a single tumour, about 6 reads at 5.8 million reads per sample, and is absent from the normal tissues. At that depth, absence can be chance alone.</li>
<li><b>Few samples per organ.</b> They found no isoform-ratio changes at all in cervical, endometrial, rectal or stomach cancer, and name limited power as one reason. These are also organs that lost the most samples to filtering (10 cervical, 8 stomach).</li>
<li><b>The score partly re-finds what we know.</b> A gene gets the full organ score if it is a known cancer gene in CGC or changes in TCGA, so it is no surprise that TP53 and RB1 top the list.</li>
<li><b>The two platforms agree only moderately.</b> Long- and short-read gene expression correlate at about 0.66 to 0.74.</li></ul></div></div>
<p><b>What we would check if we had the data:</b> do the top "tumour-specific" isoforms reappear in independent short-read data such as TCGA? And how many survive if we require them in at least two tumours? It is a cheap test anyone can run, and it is what we did with LAMP2.</p>
</section>

<section id="en-news"><div class="sec-head">{matrix(ink="#1E1A17")}<div><span class="sec-kicker">News</span><h2>This week in the field</h2></div></div>
<div class="news"><span class="n">01</span><div><h3>An AI agent that processes cryo-EM data <small>10 December</small></h3>
<p>OpenAI and Ligo Biosciences released CryoAnalysisBench, a set of 100 cryo-EM tasks. On three standard specimens, GPT-6.2 Astra reached map resolutions within 0.1 Å of the deposited values. <b>Why it matters:</b> turning cryo-EM data into a structure takes experts weeks. <b>But:</b> expert-level results came mainly on easier complexes, and an early wrong decision sometimes spoiled the rest of a run.</p>
<p class="take"><b>Our take:</b> the number that matters is not speed but whether the agent notices its own mistakes. We see it as an assistant that speeds up an expert, not a replacement. <a href="https://openai.com/index/reconstructing-molecular-structures-with-ai/">Source</a></p></div></div>
<div class="news"><span class="n">02</span><div><h3>Designing RNA and DNA sequences from a shape <small>7 December</small></h3>
<p>David Baker's lab published two tools in Nature Methods. RFDpoly generates new 3D shapes for RNA, DNA and their complexes with proteins; NA-MPNN proposes the sequence that will fold into that shape, and predicts which DNA sequence a given protein prefers to bind. <b>Why it matters:</b> what tools like ProteinMPNN did for proteins now reaches nucleic acids.</p>
<p class="take"><b>Our take:</b> design tools are worth what the experiments testing them show. Read first the test of the RNA designs by Rhiju Das's lab at Stanford, published separately in Science. <a href="https://www.geekwire.com/2026/from-proteins-to-rna-nobel-laureate-david-bakers-uw-institute-expands-its-ai-design-toolkit/">Source</a></p></div></div>
<div class="news"><span class="n">03</span><div><h3>Method of the Year 2026 <small>4 December</small></h3>
<p>Nature Methods chose genome-scale cell perturbation: switching off thousands of genes with CRISPR in one experiment, then reading each effect with single-cell sequencing. <b>Why it matters:</b> it moves us from describing what we see in cells to testing what causes it.</p>
<p class="take"><b>Our take:</b> for people who work with public data, as we do, these screens are the closest thing to a causal experiment you can download. <a href="https://www.nature.com/articles/s41592-026-03414-1">Source</a></p></div></div>
</section>

<section id="en-idea"><div class="sec-head">{cell(ink="#1E1A17")}<div><span class="sec-kicker">One idea</span><h2>Gene versus isoform</h2></div></div>
<p>One gene can make more than one isoform. Through alternative splicing, a cell chooses which exons to keep. In LAMP2, all isoforms share the same beginning and differ only in the last exon, so each ends with a different tail.</p>
<p>When we measure "gene expression", we add all these isoforms into one number. If one isoform rises while another falls by the same amount, the number stays flat and the story disappears.</p>
<p>The fix: junction reads. These are reads that jump from one exon to the next, so they tell us directly which choice was made.</p>
<figure class="wide"><img src="lamp2-isoforms-diagram.png" alt="LAMP2 exons and its three isoform endings" width="1800" height="760" loading="lazy"><figcaption>All LAMP2 isoforms share the same opening exons, then jump from exon 8 to one of three last exons. A read that spans that jump tells us which isoform was made.</figcaption></figure>
</section>

<section id="en-try"><div class="sec-head">{laptop()}<div><span class="sec-kicker">Try this</span><h2>Compute B's share</h2></div></div>
<p>You have the number of reads that jump into each isoform's own exon. Compute B's share with these lines:</p>
<pre><code>import math

a, b = 120, 45          # reads for isoform A and B
share_b = b / (a + b)    # B's share
ratio = math.log2((b + 0.5) / (a + 0.5))
print(f"B share = {{share_b:.2f}}, log2 ratio = {{ratio:.2f}}")</code></pre>
<p>We add 0.5 so we never divide by zero when one count is zero.</p>
</section>

<section id="en-gloss"><h2 class="plain">This issue's glossary</h2>
<table><thead><tr><th>English</th><th>بالعربية</th><th>Meaning</th></tr></thead><tbody>
<tr><td>isoform</td><td lang="ar">نسخة الجين</td><td>one of the forms a single gene can produce</td></tr>
<tr><td>alternative splicing</td><td lang="ar">التضفير البديل</td><td>the cell's choice of which exons stay in the final RNA</td></tr>
<tr><td>junction read</td><td lang="ar">قراءة الوصلة</td><td>a read that jumps from one exon to another, revealing which choice was made</td></tr>
<tr><td>paired design</td><td lang="ar">تصميم الأزواج</td><td>comparing two samples from the same person, such as a tumour and its normal tissue</td></tr>
<tr><td>long-read sequencing</td><td lang="ar">القراءات الطويلة</td><td>sequencing that reads a whole RNA molecule from start to end</td></tr>
</tbody></table></section>

<section class="closing"><h2 class="plain">Your turn</h2>
<p>Do you know a gene whose isoforms change while its total level stays the same? Tell us in the <a href="{SUB}">newsletter comments</a>, and we may write about it in a future issue.</p>
<p>If this issue was useful, forward it to one colleague. Our free training path, from Linux to structural simulation, opens soon.</p></section>
"""

TITLE = "Issue 01: Counting a gene can hide the story · Masfoofa"
DESC = "LAMP2 isoforms in colorectal cancer, a critical read of a long-read pan-cancer paper, the week's news, and gene versus isoform explained. In Arabic and English."

PAGE = f"""<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}</title><meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}"><meta property="og:description" content="{DESC}"><meta property="og:image" content="{BASE}/issues/01/lamp2-paired-shift.png"><meta property="og:type" content="article">
<meta name="theme-color" content="#F6EEE3"><link rel="icon" href="../../assets/favicon.svg" type="image/svg+xml">
<meta name="claude:search" content="Masfoofa newsletter Issue 01, a bilingual Arabic and English article page in a warm cream design with hand-drawn animated doodles. Covers LAMP2 isoform switching in colorectal cancer with a paired figure, a journal club on a long-read pan-cancer paper, three news items, an explainer diagram, code and a glossary.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Geist+Mono&family=Noto+Kufi+Arabic:wght@500;600&family=Noto+Naskh+Arabic:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../assets/style.css"><link rel="stylesheet" href="../../assets/issue.css">
<script>document.documentElement.classList.add("js")</script></head><body>
{FILTERS}
<header class="top" dir="ltr"><a class="brand" href="../../" aria-label="Masfoofa home"><img src="../../assets/wordmark.svg" alt="مصفوفة" width="150" height="40"><span class="latin">Masfoofa</span></a>
<a class="pill" href="{SUB}/subscribe">Subscribe · اشترك</a></header>
<main class="issue">
<div class="issue-hero">
  <div class="meta" dir="ltr"><span>Issue 01 · العدد 01</span><span>13 December 2026</span></div>
  <div class="hero-row">
    <div><h1 lang="ar" class="t-ar">عدُّ الجين قد يُخفي القصة</h1><h1 lang="en" dir="ltr" class="t-en">Counting a gene can hide the story</h1></div>
    {kidsun()}
  </div>
  <div class="switch" role="tablist" aria-label="Language" dir="ltr">
    <button role="tab" data-lang="ar" aria-selected="true">العربية</button><button role="tab" data-lang="en" aria-selected="false">English</button>
  </div>
</div>
<article lang="ar" dir="rtl" class="body active" id="ar">{AR}</article>
<article lang="en" dir="ltr" class="body" id="en">{EN}</article>
<section class="sources" dir="ltr"><h2 class="plain">Sources · المصادر</h2><ul>
<li>Our LAMP2 study: <a href="{REPO}">code and tables on GitHub</a>, <a href="{DOI}">Zenodo 10.5281/zenodo.24846457</a></li>
<li>Ding et al., iMetaMed 2026, e70061: <a href="https://doi.org/10.1002/imm3.70061">doi:10.1002/imm3.70061</a> (open access, CC BY)</li>
<li><a href="https://openai.com/index/reconstructing-molecular-structures-with-ai/">OpenAI, CryoAnalysisBench, 10 Dec 2026</a></li>
<li><a href="https://www.geekwire.com/2026/from-proteins-to-rna-nobel-laureate-david-bakers-uw-institute-expands-its-ai-design-toolkit/">GeekWire on RFDpoly and NA-MPNN, 7 Dec 2026</a></li>
<li><a href="https://www.nature.com/articles/s41592-026-03414-1">Nature Methods, Method of the Year 2026, 4 Dec 2026</a></li>
<li>Earlier LAMP2A work: <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC7974415">Xuan et al. 2021</a>, <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC11078844">Shi et al. 2024</a>, <a href="https://pesquisa.bvsalud.org/nicaragua/resource/es/mdl-38108078">PMID 38108078</a></li>
</ul></section>
<section class="signup" id="subscribe" dir="ltr"><div>{arrow()}<h2>Get Issue 02 in your inbox.</h2><p>Free. Every week. Unsubscribe any time.</p></div>
<form action="{SUB}/api/v1/free?nojs=true" method="post" target="_blank"><label for="email">Email</label>
<div class="row"><input id="email" type="email" name="email" placeholder="you@example.com" required autocomplete="email"><button type="submit">Subscribe</button></div>
<p class="alt">Or subscribe directly on <a href="{SUB}/subscribe" target="_blank" rel="noopener">Substack</a>.</p></form></section>
</main>
<footer class="foot" dir="ltr"><span lang="ar">مصفوفة</span> · Masfoofa<span class="sep"></span>For research and education only. Not medical advice.<span class="sep"></span>Code MIT · Content CC BY 4.0</footer>
<script>(function(){{
var html=document.documentElement,btns=document.querySelectorAll('.switch button');
function set(l){{document.querySelectorAll('article.body').forEach(function(a){{a.classList.toggle('active',a.id===l)}});
btns.forEach(function(b){{b.setAttribute('aria-selected',b.dataset.lang===l)}});html.lang=l;html.dir=l==='ar'?'rtl':'ltr';
document.querySelector('.t-ar').hidden=l!=='ar';document.querySelector('.t-en').hidden=l!=='en';try{{localStorage.setItem('mf-lang',l)}}catch(e){{}}}}
btns.forEach(function(b){{b.addEventListener('click',function(){{set(b.dataset.lang)}})}});
var q=new URLSearchParams(location.search).get('lang'),s=null;try{{s=localStorage.getItem('mf-lang')}}catch(e){{}}
set(q==='en'||q==='ar'?q:(s||'ar'));
var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target)}}}})}},{{threshold:.3}});
document.querySelectorAll('.doodle').forEach(function(d){{io.observe(d)}});}})()</script>
</body></html>"""

os.makedirs(OUT, exist_ok=True)
open(f"{OUT}/index.html", "w").write(PAGE)
for f in ["lamp2-paired-shift.png", "lamp2-isoforms-diagram.png"]:
    shutil.copy(f"/home/claude/out/{f}", f"{OUT}/{f}")
print("built issue 01")
