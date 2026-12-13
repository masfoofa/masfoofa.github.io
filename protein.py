#!/usr/bin/env python3
"""Builds protein/index.html: an AlphaFold model viewer coloured by pLDDT."""
import os
from shell import page
from doodles import protein

DMOL = "https://cdn.jsdelivr.net/npm/3dmol@2.5.5/build/3Dmol-min.js"
EX = [("P69905","Haemoglobin α"),("P04637","p53"),("P13473","LAMP2"),("P00698","Lysozyme"),("P21912","SDHB")]
ex = "".join(f'<button class="chip" data-id="{u}">{n} <span>{u}</span></button>' for u, n in EX)

body = f'''<main><div class="pagehead"><div><p class="kicker">Protein viewer · عارض البروتين</p><h1>See any protein, and how sure we are.</h1>
<p class="sub">Type a UniProt ID to load its AlphaFold model, coloured by how confident the prediction is at each residue.</p>
<p class="sub" lang="ar" dir="rtl">اكتب رقم UniProt لتحميل نموذج AlphaFold للبروتين، ملوّناً حسب ثقة التنبؤ عند كل حمض أميني.</p></div>{protein()}</div>
<div class="wrap">
<form id="f" class="pform"><input id="uid" placeholder="UniProt ID, e.g. P04637" autocomplete="off" spellcheck="false" aria-label="UniProt ID"><button>Load</button></form>
<div class="chips" aria-label="Examples">{ex}</div>
<div class="viewer"><div id="v" aria-label="3D protein structure"></div><div class="msg" id="msg">Pick an example or type an ID. · اختر مثالاً أو اكتب رقماً.</div></div>
<div class="info" id="info" hidden><div><h2 id="name"></h2><p id="meta"></p></div><div class="bands" id="bands"></div></div>
<canvas id="strip" height="46" hidden aria-label="pLDDT along the sequence"></canvas>
<div class="legend"><span><i style="background:#0053D6"></i>Very high (&gt;90) · <span lang="ar" dir="rtl">عالية جداً</span></span><span><i style="background:#65CBF3"></i>Confident (70–90) · <span lang="ar" dir="rtl">واثقة</span></span><span><i style="background:#FFDB13"></i>Low (50–70) · <span lang="ar" dir="rtl">منخفضة</span></span><span><i style="background:#FF7D45"></i>Very low (&lt;50) · <span lang="ar" dir="rtl">منخفضة جداً</span></span></div>
<section class="explain"><div><h2>How to read the colours</h2>
<p><b>pLDDT</b> is AlphaFold's own score, from 0 to 100, for how sure it is about the position of each residue.</p>
<p><b>Blue</b> parts are usually trustworthy enough to reason about, such as where a mutation sits. <b>Yellow and orange</b> parts are often loops or regions with no fixed shape in the cell. Do not read meaning into their exact position.</p>
<p>Try p53: its core is blue, while its ends are orange because they really are floppy. That is biology, not a failed prediction.</p></div>
<div lang="ar" dir="rtl"><h2>كيف تقرأ الألوان</h2>
<p><b>pLDDT</b> هي درجة AlphaFold نفسه، من 0 إلى 100، لمدى ثقته بموقع كل حمض أميني.</p>
<p>الأجزاء <b>الزرقاء</b> موثوقة غالباً بما يكفي لنفكر فيها، مثل موقع طفرة ما. أما <b>الصفراء والبرتقالية</b> فهي غالباً حلقات أو مناطق بلا شكل ثابت في الخلية، فلا تبنِ استنتاجاً على موقعها الدقيق.</p>
<p>جرّب p53: قلبه أزرق، وطرفاه برتقاليان لأنهما فعلاً مرنان. هذه بيولوجيا، لا فشل في التنبؤ.</p></div></section>
<p class="credit">Structures from the <a href="https://alphafold.ebi.ac.uk">AlphaFold Protein Structure Database</a> (EMBL-EBI and Google DeepMind), CC BY 4.0. Drawn with <a href="https://3dmol.org">3Dmol.js</a>. Predictions are models, not measurements.</p>
</div></main>'''

JS = f'''<script src="{DMOL}"></script>
<script>(function(){{
var v=null,$=function(i){{return document.getElementById(i)}};
function col(b){{return b>90?"#0053D6":b>70?"#65CBF3":b>50?"#FFDB13":"#FF7D45"}}
function msg(t){{$("msg").textContent=t;$("msg").hidden=!t}}
async function load(id){{
 id=id.trim().toUpperCase();if(!/^[A-Z0-9]{{6,10}}$/.test(id)){{msg("That does not look like a UniProt ID (e.g. P04637). · هذا لا يبدو رقم UniProt.");return}}
 $("uid").value=id;msg("Loading "+id+"… · جارٍ التحميل");$("info").hidden=true;$("strip").hidden=true;
 try{{
  var r=await fetch("https://alphafold.ebi.ac.uk/api/prediction/"+id);if(!r.ok)throw new Error("nf");
  var e=(await r.json())[0];var pdb=await (await fetch(e.pdbUrl)).text();
  if(!v)v=$3Dmol.createViewer($("v"),{{backgroundColor:"#FBF6EF"}});
  v.clear();var m=v.addModel(pdb,"pdb");v.setStyle({{}},{{cartoon:{{colorfunc:function(a){{return col(a.b)}}}}}});v.zoomTo();v.render();v.zoom(1.1,600);
  var ca=m.selectedAtoms({{atom:"CA"}}),b=ca.map(function(a){{return a.b}}),n=b.length,k=[0,0,0,0];
  b.forEach(function(x){{k[x>90?0:x>70?1:x>50?2:3]++}});
  $("name").textContent=(e.uniprotDescription||id)+(e.gene?" ("+e.gene+")":"");
  $("meta").innerHTML=(e.organismScientificName||"")+" · "+n+" residues · mean pLDDT "+(b.reduce(function(s,x){{return s+x}},0)/n).toFixed(1)+' · <a href="https://alphafold.ebi.ac.uk/entry/'+id+'">AlphaFold DB entry</a>';
  $("bands").innerHTML=["#0053D6","#65CBF3","#FFDB13","#FF7D45"].map(function(c,i){{return '<span style="flex:'+k[i]+';background:'+c+'" title="'+Math.round(100*k[i]/n)+'%"></span>'}}).join("");
  var c=$("strip"),w=c.clientWidth||c.parentNode.clientWidth;c.hidden=false;c.width=w*2;c.height=92;var g=c.getContext("2d");g.clearRect(0,0,c.width,c.height);
  b.forEach(function(x,i){{g.fillStyle=col(x);g.fillRect(i*c.width/n,92-x*0.8,Math.max(1,c.width/n),x*0.8)}});
  $("info").hidden=false;msg("");history.replaceState(null,"","?id="+id);
 }}catch(err){{msg("No AlphaFold model found for "+id+", or the database could not be reached. · لم نجد نموذجاً لهذا الرقم.")}}
}}
$("f").onsubmit=function(ev){{ev.preventDefault();load($("uid").value)}};
document.querySelectorAll(".chip[data-id]").forEach(function(b){{b.onclick=function(){{load(b.dataset.id)}}}});
var q=new URLSearchParams(location.search).get("id");if(q)load(q);
}})()</script>'''

os.makedirs("protein", exist_ok=True)
open("protein/index.html","w").write(page("protein/","Protein viewer · Masfoofa","See any protein's AlphaFold model in 3D, coloured by prediction confidence, with an explanation in Arabic and English.",
 "Masfoofa protein viewer: type a UniProt ID or pick an example to load an AlphaFold structure in an interactive 3D viewer coloured by pLDDT confidence, with a confidence strip along the sequence and a bilingual guide to reading the colours.",
 body,"../","protein/",css=("glossary.css","protein.css"),scripts=JS))
print("built protein viewer")
