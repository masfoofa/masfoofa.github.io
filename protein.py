#!/usr/bin/env python3
"""Builds protein/index.html: an AlphaFold viewer that explains what you see."""
import os
from shell import page
from doodles import protein

DMOL = "https://cdn.jsdelivr.net/npm/3dmol@2.5.5/build/3Dmol-min.js"
def L(en, ar, tag="span"):
    return f'<{tag} class="t-en">{en}</{tag}><{tag} class="t-ar" dir="rtl">{ar}</{tag}>'

EX = [("P04637","R175H","p53","p53 · R175H"),("P69905","","Haemoglobin α","الهيموغلوبين ألفا"),("P13473","","LAMP2","LAMP2"),("P00698","","Lysozyme","الليزوزايم"),("P21912","","SDHB","SDHB")]
ex = "".join(f'<button class="chip" data-id="{u}" data-mut="{m}">{L(en,ar)}</button>' for u,m,en,ar in EX)
MODES = [("plddt","Confidence","الثقة"),("ss","Shape","الشكل"),("burial","Inside / outside","داخل / خارج"),("feat","Domains & sites","النطاقات والمواقع"),("am","AlphaMissense","AlphaMissense"),("spectrum","Start → end","البداية ← النهاية")]
modes = "".join(f'<button class="mode" data-mode="{k}"{" id=\"modeAm\" disabled" if k=="am" else ""} aria-pressed="false">{L(en,ar)}</button>' for k,en,ar in MODES)

body = f'''<main class="prot"><div class="pagehead"><div><p class="kicker">Protein explainer · مفسّر البروتين</p>
{L("<h1>See a protein, and understand it.</h1>","<h1>شاهد البروتين، وافهمه.</h1>","div")}
{L('<p class="sub">Search any gene or protein and we read it for you in plain words: what it does, which parts to trust, where it folds, and what a mutation would touch. In Arabic and English.</p>','<p class="sub">ابحث عن أي جين أو بروتين ونقرؤه لك بكلمات بسيطة: ماذا يفعل، وأي أجزائه نثق بها، وأين ينطوي، وماذا تلامس الطفرة. بالعربية والإنجليزية.</p>',"div")}
<div class="lsw" role="group" aria-label="Language"><button data-l="ar">العربية</button><button data-l="en">English</button></div></div>{protein()}</div>
<div class="wrap">
<form id="f" class="pform"><input id="uid" autocomplete="off" spellcheck="false" aria-label="Gene, protein name or UniProt ID" placeholder="TP53 · haemoglobin · P04637 · TP53 R175H"><button>{L("Search","ابحث")}</button></form>
<div class="results" id="results" hidden></div><button type="button" class="linkb" id="more" hidden>{L("Not this one? See other matches","ليس هذا؟ اعرض نتائج أخرى")}</button>
<div class="chips">{ex}</div>
<div class="stage">
 <div class="vcol">
  <div class="modes" role="group" aria-label="Colour by">{modes}</div>
  <div class="viewer"><div id="v" aria-label="3D protein structure"></div><div class="msg" id="msg"></div>
   <div class="vtools"><button id="png" class="ib" title="Save image">PNG</button><button id="share" class="ib" title="Copy link">{L("Share","شارك")}</button></div></div>
  <div class="legend" id="legend"></div>
  <canvas id="strip" aria-label="Confidence along the sequence. Click to inspect a position."></canvas>
  <p class="hint">{L("Confidence along the sequence. Tap the strip to inspect any position.","الثقة على طول التسلسل. انقر الشريط لفحص أي موقع.")}</p>
 </div>
 <div class="side" id="panels" hidden>
  <div class="card"><h2 id="name"></h2><p id="meta" class="meta"></p></div>
  <div class="card mutcard"><h3>{L("Put a mutation in context","ضع الطفرة في سياقها")}</h3>
   <form id="mf" class="mform"><input id="mut" autocomplete="off" spellcheck="false" placeholder="R175H · 175 · Arg175His" aria-label="Mutation or position"><button>{L("Explain","فسّر")}</button></form>
   <div id="mres" class="mres">{L('<p class="muted">Type a change like R175H, or a position like 175.</p>','<p class="muted">اكتب تغييراً مثل R175H، أو موقعاً مثل 175.</p>',"div")}</div></div>
 </div>
</div>
<section class="readit" aria-live="polite"><h2>{L("Read it for me","اقرأه لي")}</h2><div id="read" class="read"></div></section>
<section class="guide"><div class="ghead"><h2>{L("How to read a structure, in six steps","كيف تقرأ بنية بروتين، في ست خطوات")}</h2>
<button id="tstart">{L("Start the guided tour","ابدأ الجولة المرشدة")}</button></div>
<div id="tour" class="tour" hidden><div id="ttext"></div><div class="tnav"><button id="tprev" class="ghostb">{L("← Back","→ السابق")}</button><span id="tstep"></span><button id="tnext">{L("Next →","التالي ←")}</button></div></div>
<div class="cant"><h3>{L("What a structure cannot tell you","ما لا تخبرك به البنية")}</h3>
{L("<ul><li>How the protein moves. This is one still frame; real proteins flex. Molecular dynamics shows the motion.</li><li>What it binds in the cell, unless that partner was modelled too.</li><li>Whether a variant causes disease. Structure is one line of evidence; clinical classification needs much more.</li><li>That it is right. An AlphaFold model is a prediction, not a measurement. Where an experimental structure exists in the PDB, prefer it.</li></ul>",
   "<ul><li>كيف يتحرك البروتين. هذه لقطة ثابتة واحدة، والبروتينات الحقيقية تتحرك. الديناميكا الجزيئية تُظهر الحركة.</li><li>ما الذي يرتبط به في الخلية، إلا إذا نُمذج الشريك أيضاً.</li><li>هل يسبب المتغير مرضاً. البنية دليل واحد، والتصنيف السريري يحتاج أكثر بكثير.</li><li>أنها صحيحة. نموذج AlphaFold تنبؤ وليس قياساً. إذا وُجدت بنية تجريبية في PDB فهي الأولى.</li></ul>","div")}
</div></section>
<p class="credit">Structures: <a href="https://alphafold.ebi.ac.uk">AlphaFold Protein Structure Database</a> (EMBL-EBI and Google DeepMind), CC BY 4.0. Annotations: <a href="https://www.uniprot.org">UniProt</a>, CC BY 4.0. Variant effect predictions: AlphaMissense (Cheng et al., Science 2023), via AlphaFold DB. Drawn with <a href="https://3dmol.org">3Dmol.js</a>. For learning and research only; not for clinical decisions.</p>
</div></main>'''

open("protein/index.html","w").write(page("protein/","Protein explainer · Masfoofa",
 "Load any protein and read it in plain words, in Arabic and English: which parts to trust, where it folds, and what a mutation would touch.",
 "Masfoofa protein explainer: interactive AlphaFold 3D viewer with colour modes (confidence, secondary structure, burial, UniProt domains and sites, AlphaMissense, N-to-C), an automatic plain-language reading of the protein, a mutation-in-context explainer, a six-step guided tour on how to read a structure, and a list of what a structure cannot tell you. Arabic and English switch.",
 body,"../","protein/",css=("glossary.css","protein.css"),scripts=f'<script src="{DMOL}"></script><script src="../assets/protein.js"></script>'))
print("built protein explainer")
