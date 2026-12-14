/* Masfoofa protein explainer. Data: AlphaFold DB, UniProt, AlphaMissense. */
(function(){
"use strict";
var $=function(i){return document.getElementById(i)};
var AA={A:["Ala","alanine","ألانين"],R:["Arg","arginine","أرجينين"],N:["Asn","asparagine","أسباراجين"],D:["Asp","aspartate","أسبارتات"],C:["Cys","cysteine","سيستئين"],Q:["Gln","glutamine","غلوتامين"],E:["Glu","glutamate","غلوتامات"],G:["Gly","glycine","غلايسين"],H:["His","histidine","هستيدين"],I:["Ile","isoleucine","آيزوليوسين"],L:["Leu","leucine","ليوسين"],K:["Lys","lysine","لايسين"],M:["Met","methionine","ميثيونين"],F:["Phe","phenylalanine","فينيل ألانين"],P:["Pro","proline","برولين"],S:["Ser","serine","سيرين"],T:["Thr","threonine","ثريونين"],W:["Trp","tryptophan","تربتوفان"],Y:["Tyr","tyrosine","تايروسين"],V:["Val","valine","فالين"]};
var THREE={};Object.keys(AA).forEach(function(k){THREE[AA[k][0].toUpperCase()]=k});
var HYD="AVILMFWC",POS="KR",NEG="DE";
var VOL={G:60,A:89,S:89,C:109,D:111,P:113,N:114,T:116,E:138,V:140,Q:144,H:153,M:163,I:167,L:167,K:169,R:174,F:190,Y:194,W:228};
var S={id:null,v:null,m:null,res:[],up:null,am:null,amPos:null,mode:"plddt",mut:null};
var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})};
function L(en,ar){return '<span class="t-en">'+en+'</span><span class="t-ar" dir="rtl">'+ar+'</span>'}
function pct(a,n){return Math.round(100*a/Math.max(n,1))}
function band(b){return b>90?0:b>70?1:b>50?2:3}
var BAND=[["very high","عالية جداً"],["confident","واثقة"],["low","منخفضة"],["very low","منخفضة جداً"]];
var PC=["#0053D6","#65CBF3","#FFDB13","#FF7D45"];
function amCol(x){if(x==null)return"#D9D2C7";var t=Math.max(0,Math.min(1,x));
 var a=[47,109,181],m=[236,229,218],b=[192,57,43],f=t<.5?t/.5:(t-.5)/.5,p=t<.5?a:m,q=t<.5?m:b;
 return"rgb("+p.map(function(v,i){return Math.round(v+(q[i]-v)*f)}).join(",")+")"}
var FEATC=["#E2603B","#F2A93B","#7A9E7E","#9E3B2C","#5B8DB8","#B58DB6"];

function msg(en,ar){$("msg").innerHTML=en?L(en,ar):"";$("msg").hidden=!en}

async function load(id,mut){
 id=(id||"").trim().toUpperCase();
 if(!/^[A-Z0-9]{6,10}$/.test(id)){msg("That does not look like a UniProt ID (for example P04637).","هذا لا يبدو رقم UniProt (مثال: P04637).");return}
 if(ACC.test(($("uid").value||"").trim().toUpperCase()))$("uid").value=id;msg("Loading "+id+"…","جارٍ تحميل "+id+"…");$("panels").hidden=true;
 try{
  var r=await fetch("https://alphafold.ebi.ac.uk/api/prediction/"+id);if(!r.ok)throw 0;
  var e=(await r.json())[0];var pdb=await(await fetch(e.pdbUrl)).text();
  S.id=id;S.e=e;S.up=null;S.am=null;S.amPos=null;S.mut=null;
  if(!S.v)S.v=$3Dmol.createViewer($("v"),{backgroundColor:"#FBF6EF",antialias:true});
  S.v.clear();S.m=S.v.addModel(pdb,"pdb");
  var ca=S.m.selectedAtoms({atom:"CA"});
  S.res=ca.map(function(a){return{i:a.resi,aa:THREE[a.resn]||"X",b:a.b,ss:a.ss||"c",x:a.x,y:a.y,z:a.z,nb:0}});
  for(var i=0;i<S.res.length;i++)for(var j=i+1;j<S.res.length;j++){var p=S.res[i],q=S.res[j],dx=p.x-q.x,dy=p.y-q.y,dz=p.z-q.z;if(dx*dx+dy*dy+dz*dz<100){p.nb++;q.nb++}}
  S.byI={};S.res.forEach(function(r){S.byI[r.i]=r});
  setMode("plddt");S.v.zoomTo();S.v.render();
  msg("");$("panels").hidden=false;$("mut").value=mut||"";
  summary();strip();
  history.replaceState(null,"","?id="+id+(mut?"&mut="+encodeURIComponent(mut):""));
  // extras, each optional
  Promise.allSettled([loadUniprot(id),loadAM(e)]).then(function(){summary();features();if(mut)mutate(mut)});
 }catch(err){msg("No AlphaFold model found for "+id+", or the database could not be reached.","لم نجد نموذجاً لـ "+id+"، أو تعذّر الوصول إلى قاعدة البيانات.")}
}
async function loadUniprot(id){
 var f="protein_name,gene_names,organism_name,cc_function,ft_domain,ft_region,ft_act_site,ft_binding,ft_site,ft_motif,ft_mod_res,ft_variant,ft_disulfid,ft_signal,ft_transmem,ft_zn_fing,ft_dna_bind";
 var r=await fetch("https://rest.uniprot.org/uniprotkb/"+id+".json?fields="+f);if(!r.ok)return;S.up=await r.json();
}
async function loadAM(e){
 var u=e.amAnnotationsUrl;if(!u)return;var r=await fetch(u);if(!r.ok)return;var t=await r.text();
 var am={},pos={};t.split(/\r?\n/).slice(1).forEach(function(l){var c=l.split(",");if(c.length<2)return;var s=+c[1];am[c[0]]=[s,c[2]];
  var k=+c[0].slice(1,-1);(pos[k]=pos[k]||[]).push(s)});
 Object.keys(pos).forEach(function(k){var a=pos[k];pos[k]=a.reduce(function(x,y){return x+y},0)/a.length});
 S.am=am;S.amPos=pos;$("modeAm").disabled=false;
}
function feats(types){if(!S.up||!S.up.features)return[];return S.up.features.filter(function(f){return types.indexOf(f.type)>-1&&f.location&&f.location.start&&f.location.start.value})
 .map(function(f){return{type:f.type,s:f.location.start.value,e:(f.location.end&&f.location.end.value)||f.location.start.value,d:f.description||({Signal:"Signal peptide",Transmembrane:"Membrane-crossing segment"}[f.type])||"",f:f}})}
var DOM=["Domain","Zinc finger","DNA binding","Transmembrane","Signal"],SITE=["Active site","Binding site","Site"],REG=["Region","Motif"];

/* ---------- colour modes ---------- */
function setMode(m){
 S.mode=m;document.querySelectorAll("[data-mode]").forEach(function(b){b.setAttribute("aria-pressed",b.dataset.mode===m)});
 var v=S.v;if(!v)return;v.removeAllShapes();v.setStyle({},{});
 var col;
 if(m==="plddt")col=function(a){return PC[band(a.b)]};
 else if(m==="ss")col=function(a){var r=S.byI[a.resi];return!r?"#ccc":r.ss==="h"?"#E2603B":r.ss==="s"?"#F2A93B":"#C9BFB3"};
 else if(m==="am")col=function(a){return amCol(S.amPos?S.amPos[a.resi]:null)};
 else if(m==="burial")col=function(a){var r=S.byI[a.resi];return!r?"#ccc":r.nb>=24?"#9E3B2C":r.nb>=15?"#F2A93B":"#7FB3D5"};
 else if(m==="spectrum"){var n=S.res.length;col=function(a){var t=(a.resi-S.res[0].i)/Math.max(n-1,1);return"hsl("+Math.round(240-240*t)+",70%,52%)"}}
 else if(m==="feat"){var d=feats(DOM);col=function(a){for(var k=0;k<d.length;k++)if(a.resi>=d[k].s&&a.resi<=d[k].e)return FEATC[k%FEATC.length];return"#D9D2C7"}}
 v.setStyle({},{cartoon:{colorfunc:col}});
 if(m==="feat"){feats(SITE).forEach(function(f){v.addStyle({resi:f.s+"-"+f.e},{stick:{colorscheme:"grayCarbon",radius:.22}})})}
 if(m==="burial"||m==="am"){}
 if(S.mut&&S.byI[S.mut.pos])markMut(S.mut.pos,false);
 v.render();legend();
}
function legend(){
 var m=S.mode,h="";
 var item=function(c,en,ar){return'<span><i style="background:'+c+'"></i>'+L(en,ar)+'</span>'};
 if(m==="plddt")h=item(PC[0],"Very high (>90)","عالية جداً (أكثر من 90)")+item(PC[1],"Confident (70–90)","واثقة (70 إلى 90)")+item(PC[2],"Low (50–70)","منخفضة (50 إلى 70)")+item(PC[3],"Very low (<50)","منخفضة جداً (أقل من 50)");
 else if(m==="ss")h=item("#E2603B","Helix","لولب (حلزون)")+item("#F2A93B","Strand (sheet)","شريط (صفيحة)")+item("#C9BFB3","Loop","حلقة");
 else if(m==="am")h=item(amCol(0),"Likely tolerated","يُحتمل أن يُحتمل")+item(amCol(.5),"Uncertain","غير محسوم")+item(amCol(1),"Likely damaging","يُحتمل أن يضر")+'<span class="note">'+L("Average AlphaMissense score of all 19 possible changes at each position","متوسط درجة AlphaMissense لكل التغييرات الـ 19 الممكنة عند كل موقع")+'</span>';
 else if(m==="burial")h=item("#9E3B2C","Buried core","لبّ مدفون")+item("#F2A93B","In between","بين بين")+item("#7FB3D5","Surface","سطح");
 else if(m==="spectrum")h=item("hsl(240,70%,52%)","Start (N-terminus)","البداية (الطرف N)")+item("hsl(0,70%,52%)","End (C-terminus)","النهاية (الطرف C)");
 else if(m==="feat"){var d=feats(DOM);h=d.length?d.map(function(f,k){return item(FEATC[k%FEATC.length],esc(f.d||f.type)+" "+f.s+"–"+f.e,esc(f.d||f.type)+" <bdi dir=\"ltr\">"+f.s+"–"+f.e+"</bdi>")}).join(""):'<span class="note">'+L("UniProt lists no domains for this protein.","لا يذكر UniProt نطاقات لهذا البروتين.")+'</span>';
  h+='<span class="note">'+L("Sticks: functional sites","العصيّ: مواقع وظيفية")+'</span>'}
 $("legend").innerHTML=h;
}
function strip(){
 var c=$("strip"),w=c.parentNode.clientWidth,n=S.res.length;c.width=w*2;c.height=92;c.style.height="46px";var g=c.getContext("2d");g.clearRect(0,0,c.width,c.height);
 S.res.forEach(function(r,i){g.fillStyle=PC[band(r.b)];g.fillRect(i*c.width/n,92-r.b*.8,Math.max(1.2,c.width/n),r.b*.8)});
 c.onclick=function(ev){var rect=c.getBoundingClientRect(),i=Math.floor((ev.clientX-rect.left)/rect.width*n);var r=S.res[Math.max(0,Math.min(n-1,i))];$("mut").value=String(r.i);mutate(String(r.i))};
}

/* ---------- segments ---------- */
function segments(test,minLen,gap){var out=[],s=null,miss=0;
 S.res.forEach(function(r,k){if(test(r)){if(s===null)s=k;miss=0}else if(s!==null){miss++;if(miss>gap){var e=k-miss;if(e-s+1>=minLen)out.push([S.res[s].i,S.res[e].i]);s=null;miss=0}}});
 if(s!==null){var e=S.res.length-1-miss;if(e-s+1>=minLen)out.push([S.res[s].i,S.res[e].i])}return out}
var rng=function(a){return a.map(function(x){return x[0]+"–"+x[1]}).join(", ")};
var rngA=function(a){return a.map(function(x){return"<bdi dir=\"ltr\">"+x[0]+"–"+x[1]+"</bdi>"}).join("، ")};

/* ---------- read it for me ---------- */
function summary(){
 var e=S.e,n=S.res.length,k=[0,0,0,0];S.res.forEach(function(r){k[band(r.b)]++});
 var mean=S.res.reduce(function(s,r){return s+r.b},0)/n;
 var h=S.res.filter(function(r){return r.ss==="h"}).length,st=S.res.filter(function(r){return r.ss==="s"}).length;
 var fold=segments(function(r){return r.b>70},25,3),flop=segments(function(r){return r.b<50},15,2);
 var name=(e.uniprotDescription||S.id)+(e.gene?" ("+e.gene+")":"");
 $("name").textContent=name;
 $("meta").innerHTML=esc(e.organismScientificName||"")+" · "+L(n+" residues","<bdi dir=\"ltr\">"+n+"</bdi> حمضاً أمينياً")+' · <a href="https://alphafold.ebi.ac.uk/entry/'+S.id+'">AlphaFold DB</a> · <a href="https://www.uniprot.org/uniprotkb/'+S.id+'">UniProt</a>';
 var out=[];
 var fn=S.up&&S.up.comments&&S.up.comments.filter(function(c){return c.commentType==="FUNCTION"})[0];
 if(fn&&fn.texts&&fn.texts[0]){var t=fn.texts[0].value.replace(/\s*\(PubMed:[^)]*\)/g,"").replace(/\{[^}]*\}/g,"");var first=t.split(/(?<=\.)\s/).slice(0,2).join(" ");
  out.push(["What it does","ماذا يفعل",esc(first),'<span class="ltrblock">'+esc(first)+'</span><span class="small">(الوصف من UniProt بالإنجليزية)</span>'])}
 var ov=pct(k[0]+k[1],n);
 out.push(["How much to trust the model","إلى أي حد نثق بالنموذج",
  ov+"% of residues are modelled with confidence (pLDDT above 70); mean pLDDT is "+mean.toFixed(0)+". "+(ov>=80?"Most of this structure is reliable enough to reason about.":ov>=50?"Trust the folded parts below; treat the rest as uncertain.":"Much of this protein has no confident shape. Read only the folded parts below."),
  "<bdi dir=\"ltr\">"+ov+"%</bdi> من الأحماض الأمينية منمذجة بثقة (pLDDT أعلى من 70)، ومتوسط الثقة <bdi dir=\"ltr\">"+mean.toFixed(0)+"</bdi>. "+(ov>=80?"معظم هذه البنية موثوق بما يكفي لنبني عليه.":ov>=50?"ثق بالأجزاء المطوية أدناه، وتعامل مع الباقي بحذر.":"جزء كبير من هذا البروتين بلا شكل واثق. اقرأ الأجزاء المطوية فقط.")]);
 out.push(["Its folded parts","أجزاؤه المطوية",
  fold.length?(fold.length===1?"One folded part: residues "+rng(fold)+".":fold.length+" folded parts: residues "+rng(fold)+". Each may be a separate domain; how they sit relative to each other is less certain than their insides."):"No long confidently folded stretch.",
  fold.length?(fold.length===1?"جزء مطوي واحد: الأحماض "+rngA(fold)+".":"<bdi dir=\"ltr\">"+fold.length+"</bdi> أجزاء مطوية: الأحماض "+rngA(fold)+". قد يكون كل منها نطاقاً مستقلاً، وموقعها بعضها من بعض أقل يقيناً من شكلها الداخلي."):"لا يوجد امتداد طويل مطوي بثقة."]);
 if(flop.length)out.push(["Its floppy parts","أجزاؤه المرنة",
  "Residues "+rng(flop)+" have very low confidence. These are often truly disordered in the cell, not mistakes. Don't read meaning into their exact position.",
  "الأحماض "+rngA(flop)+" ثقتها منخفضة جداً. هذه غالباً مناطق غير منتظمة فعلاً في الخلية، لا أخطاء. لا تستنتج شيئاً من موقعها الدقيق."]);
 out.push(["Its shape","شكله",
  pct(h,n)+"% helix, "+pct(st,n)+"% strand, "+(100-pct(h,n)-pct(st,n))+"% loops. "+(h>2*st?"Mostly helical.":st>h?"Rich in β-strands, which pair into sheets.":"A mix of helices and sheets."),
  "<bdi dir=\"ltr\">"+pct(h,n)+"%</bdi> لوالب، و<bdi dir=\"ltr\">"+pct(st,n)+"%</bdi> أشرطة، و<bdi dir=\"ltr\">"+(100-pct(h,n)-pct(st,n))+"%</bdi> حلقات. "+(h>2*st?"غالبيته لوالب.":st>h?"غني بالأشرطة التي تتجاور لتكوّن صفائح.":"مزيج من اللوالب والصفائح.")]);
 if(S.up){var d=feats(DOM),si=feats(SITE),va=feats(["Natural variant"]),dv=va.filter(function(f){return/\bin [A-Z0-9]{2,}/.test(f.d)});
  var dl=d.slice(0,5).map(function(f){return esc(f.d||f.type)+" ("+f.s+"–"+f.e+")"}).join("; "),dla=d.slice(0,5).map(function(f){return esc(f.d||f.type)+" (<bdi dir=\"ltr\">"+f.s+"–"+f.e+"</bdi>)"}).join("؛ ");
  out.push(["What is known about it","ما المعروف عنه",
   (d.length?"Domains and regions: "+dl+". ":"")+si.length+(si.length===1?" functional site is":" functional sites are")+" annotated. UniProt lists "+va.length+(va.length===1?" natural variant":" natural variants")+(dv.length?", "+dv.length+" of them reported in a disease.":"."),
   (d.length?"النطاقات: "+dla+". ":"")+"عليه <bdi dir=\"ltr\">"+si.length+"</bdi> موقعاً وظيفياً موثّقاً. ويذكر UniProt <bdi dir=\"ltr\">"+va.length+"</bdi> متغيراً طبيعياً"+(dv.length?"، منها <bdi dir=\"ltr\">"+dv.length+"</bdi> مرتبطة بمرض.":".")])}
 if(S.amPos){var ps=Object.keys(S.amPos),hi=ps.filter(function(p){return S.amPos[p]>.564}).length;
  out.push(["Where changes would hurt","أين يضر التغيير",
   pct(hi,ps.length)+"% of positions are predicted sensitive on average by AlphaMissense. Switch to the AlphaMissense colours to see where they cluster; sensitive positions usually sit in the folded core and at functional sites.",
   "<bdi dir=\"ltr\">"+pct(hi,ps.length)+"%</bdi> من المواقع متوقع أنها حساسة للتغيير في المتوسط حسب AlphaMissense. اختر ألوان AlphaMissense لترى أين تتجمع؛ المواقع الحساسة تقع عادة في اللب المطوي وعند المواقع الوظيفية."])}
 $("read").innerHTML=out.map(function(o){return'<div class="ri"><h4>'+L(o[0],o[1])+'</h4><p>'+L(o[2],o[3])+'</p></div>'}).join("");
}
function features(){legend();if(S.mode==="feat")setMode("feat")}

/* ---------- mutation in context ---------- */
function parseMut(s){s=s.trim().replace(/^p\./i,"");
 var m3=s.match(/^([A-Za-z]{3})(\d+)([A-Za-z]{3})?$/);if(m3)return{from:THREE[m3[1].toUpperCase()],pos:+m3[2],to:m3[3]?THREE[m3[3].toUpperCase()]:null};
 var m=s.toUpperCase().match(/^([A-Z])?(\d+)([A-Z])?$/);if(!m)return null;return{from:m[1]||null,pos:+m[2],to:m[3]||null}}
function markMut(pos,zoom){var v=S.v;v.removeAllShapes();var r=S.byI[pos];
 v.addStyle({resi:pos},{stick:{color:"#1E1A17",radius:.3}});v.addSphere({center:{x:r.x,y:r.y,z:r.z},radius:2.2,color:"#1E1A17",opacity:.35});
 v.addSphere({center:{x:r.x,y:r.y,z:r.z},radius:10,color:"#E2603B",opacity:.06,wireframe:false});
 if(zoom){v.zoomTo();v.center({resi:pos},500)}v.render()}
function mutate(txt){
 if(!S.res.length)return;var p=parseMut(txt||"");
 if(!p){$("mres").innerHTML='<p class="warn">'+L("Write a position like 175, or a change like R175H.","اكتب موقعاً مثل 175، أو تغييراً مثل R175H.")+'</p>';return}
 var r=S.byI[p.pos];
 if(!r){$("mres").innerHTML='<p class="warn">'+L("Position "+p.pos+" is outside this model ("+S.res[0].i+"–"+S.res[S.res.length-1].i+").","الموقع <bdi dir=\"ltr\">"+p.pos+"</bdi> خارج هذا النموذج (<bdi dir=\"ltr\">"+S.res[0].i+"–"+S.res[S.res.length-1].i+"</bdi>).")+'</p>';return}
 S.mut=p;setMode(S.mode);markMut(p.pos,true);
 history.replaceState(null,"","?id="+S.id+"&mut="+encodeURIComponent(txt.trim()));
 var aa=AA[r.aa]||["?","unknown","غير معروف"],out=[];
 if(p.from&&p.from!==r.aa)out.push(["warn","Numbering check: position "+p.pos+" is "+aa[0]+" ("+r.aa+") in this model, not "+p.from+". Your variant may use another transcript's numbering.","تحقق من الترقيم: الموقع <bdi dir=\"ltr\">"+p.pos+"</bdi> في هذا النموذج هو "+aa[2]+" (<bdi dir=\"ltr\">"+r.aa+"</bdi>) وليس <bdi dir=\"ltr\">"+p.from+"</bdi>. ربما يستخدم متغيّرك ترقيم نسخة أخرى."]);
 var head=aa[0]+p.pos+(p.to?" → "+(AA[p.to]?AA[p.to][0]:p.to):"");
 var bi=band(r.b);
 out.push(["conf","<b>Model confidence here:</b> pLDDT "+r.b.toFixed(0)+" ("+BAND[bi][0]+"). "+(bi<2?"The local structure is reliable enough to reason about.":"The structure around this residue is uncertain; the points below are weak evidence."),
  "<b>ثقة النموذج هنا:</b> pLDDT <bdi dir=\"ltr\">"+r.b.toFixed(0)+"</bdi> ("+BAND[bi][1]+"). "+(bi<2?"البنية حول هذا الموقع موثوقة بما يكفي للتفكير فيها.":"البنية حول هذا الموقع غير مؤكدة، فما يلي دليل ضعيف.")]);
 var bur=r.nb>=24?0:r.nb>=15?1:2;
 out.push(["loc","<b>Where it sits:</b> "+["buried in the core","partly buried","on the surface"][bur]+" ("+r.nb+" residues within 10 Å). "+["Changes in the core often destabilise the fold, especially if the size or charge changes.","Changes here can matter, depending on what they touch.","Surface changes are often tolerated, unless the spot binds a partner, DNA or a drug."][bur],
  "<b>أين يقع:</b> "+["مدفون في اللب","مدفون جزئياً","على السطح"][bur]+" (<bdi dir=\"ltr\">"+r.nb+"</bdi> حمضاً أمينياً ضمن 10 أنغستروم). "+["التغيير في اللب كثيراً ما يزعزع الطيّ، خاصة إذا تغيّر الحجم أو الشحنة.","التغيير هنا قد يهم، حسب ما يلامسه.","تغييرات السطح تُحتمل غالباً، إلا إذا كان الموقع يرتبط بشريك أو بالـ DNA أو بدواء."][bur]]);
 out.push(["ss","<b>Local shape:</b> "+{h:"inside a helix",s:"inside a β-strand",c:"in a loop"}[r.ss]+"."+(p.to==="P"&&r.ss!=="c"?" Proline breaks helices and strands, so this change is likely disruptive.":"")+(r.aa==="G"&&p.to?" Glycine is often there for flexibility; replacing it can strain the backbone.":""),
  "<b>الشكل المحلي:</b> "+{h:"داخل لولب",s:"داخل شريط",c:"في حلقة"}[r.ss]+"."+(p.to==="P"&&r.ss!=="c"?" البرولين يكسر اللوالب والأشرطة، فهذا التغيير غالباً مخرّب.":"")+(r.aa==="G"&&p.to?" الغلايسين يوجد غالباً لأجل المرونة، واستبداله قد يجهد الهيكل.":"")]);
 if(p.to&&AA[p.to]){var a=r.aa,b=p.to,ch=[],cha=[];var q=function(x){return POS.indexOf(x)>-1?1:NEG.indexOf(x)>-1?-1:0};
  if(q(a)!==q(b)){ch.push("charge changes from "+["negative","neutral","positive"][q(a)+1]+" to "+["negative","neutral","positive"][q(b)+1]);cha.push("الشحنة تتغير من "+["سالبة","متعادلة","موجبة"][q(a)+1]+" إلى "+["سالبة","متعادلة","موجبة"][q(b)+1])}
  if((HYD.indexOf(a)>-1)!==(HYD.indexOf(b)>-1)){ch.push(HYD.indexOf(a)>-1?"oily (hydrophobic) to water-loving":"water-loving to oily (hydrophobic)");cha.push(HYD.indexOf(a)>-1?"من كاره للماء إلى محب للماء":"من محب للماء إلى كاره للماء")}
  var dv=(VOL[b]||0)-(VOL[a]||0);if(Math.abs(dv)>40){ch.push(dv>0?"much larger side chain":"much smaller side chain");cha.push(dv>0?"سلسلة جانبية أكبر بكثير":"سلسلة جانبية أصغر بكثير")}
  if(b==="C"||a==="C"){ch.push("involves a cysteine, which can form or break disulfide bonds");cha.push("يتضمن سيستئين، وقد يكوّن أو يكسر روابط ثنائية الكبريت")}
  out.push(["chem","<b>The change itself:</b> "+aa[1]+" → "+AA[b][1]+". "+(ch.length?ch.join("; ").replace(/^./,function(c){return c.toUpperCase()})+".":"A similar amino acid; a mild change by chemistry alone."),
   "<b>التغيير نفسه:</b> "+aa[2]+" ← "+AA[b][2]+". "+(cha.length?cha.join("؛ ")+".":"حمض أميني مشابه؛ تغيير خفيف من الناحية الكيميائية.")])}
 if(S.up){var inD=feats(DOM.concat(REG)).filter(function(f){return p.pos>=f.s&&p.pos<=f.e});
  var near=feats(SITE).map(function(f){var t=S.byI[f.s];if(!t)return null;var d=Math.hypot(t.x-r.x,t.y-r.y,t.z-r.z);return{f:f,d:d}}).filter(function(x){return x&&x.d<12}).sort(function(x,y){return x.d-y.d});
  if(inD.length||near.length)out.push(["func","<b>Near what matters:</b> "+(inD.length?"inside "+inD.slice(0,3).map(function(f){return esc(f.d||f.type)}).join(", ")+". ":"")+(near.length?(near[0].d<.5?"This residue is itself a functional site: "+esc(near[0].f.d||near[0].f.type)+".":"Closest functional site: "+esc(near[0].f.d||near[0].f.type)+" at residue "+near[0].f.s+", "+near[0].d.toFixed(0)+" Å away."):"No annotated functional site within 12 Å."),
   "<b>قرب ما يهم:</b> "+(inD.length?"داخل "+inD.slice(0,3).map(function(f){return esc(f.d||f.type)}).join("، ")+". ":"")+(near.length?(near[0].d<.5?"هذا الحمض الأميني نفسه موقع وظيفي: "+esc(near[0].f.d||near[0].f.type)+".":"أقرب موقع وظيفي: "+esc(near[0].f.d||near[0].f.type)+" عند الحمض <bdi dir=\"ltr\">"+near[0].f.s+"</bdi>، على بعد <bdi dir=\"ltr\">"+near[0].d.toFixed(0)+"</bdi> أنغستروم."):"لا يوجد موقع وظيفي موثّق ضمن 12 أنغستروم.")]);
  var kv=feats(["Natural variant"]).filter(function(f){return f.s===p.pos});
  if(kv.length)out.push(["known","<b>Already reported here:</b> "+kv.slice(0,4).map(function(f){var a=f.f.alternativeSequence||{};return(a.originalSequence||"")+p.pos+((a.alternativeSequences||[])[0]||"")+(f.d?" ("+esc(f.d.slice(0,90))+")":"")}).join("; ")+".",
   "<b>متغيرات موثقة عند هذا الموقع:</b> "+kv.slice(0,4).map(function(f){var a=f.f.alternativeSequence||{};return"<bdi dir=\"ltr\">"+(a.originalSequence||"")+p.pos+((a.alternativeSequences||[])[0]||"")+"</bdi>"+(f.d?" ("+esc(f.d.slice(0,90))+")":"")}).join("؛ ")+"."])}
 if(S.am){var key=r.aa+p.pos+(p.to||"");var s=p.to?S.am[key]:null,mp=S.amPos[p.pos];
  if(s)out.push(["am","<b>AlphaMissense:</b> "+s[0].toFixed(2)+" ("+s[1].replace("_"," ").replace("ambiguous","uncertain")+"). It is a prediction from sequence and structure patterns, one piece of evidence among several.",
   "<b>AlphaMissense:</b> <bdi dir=\"ltr\">"+s[0].toFixed(2)+"</bdi> ("+({likely_pathogenic:"يُحتمل أن يضر",likely_benign:"يُحتمل أن يُحتمل",ambiguous:"غير محسوم"}[s[1]]||s[1])+"). إنه تنبؤ من أنماط التسلسل والبنية، دليل واحد بين عدة أدلة."]);
  else if(mp!=null)out.push(["am","<b>AlphaMissense at this position:</b> the average of all 19 possible changes is "+mp.toFixed(2)+(mp>.564?", so this position is predicted sensitive.":mp<.34?", so most changes here are predicted tolerated.":", in the uncertain range."),
   "<b>AlphaMissense عند هذا الموقع:</b> متوسط التغييرات الـ 19 الممكنة <bdi dir=\"ltr\">"+mp.toFixed(2)+"</bdi>"+(mp>.564?"، فهذا الموقع متوقع أنه حساس.":mp<.34?"، فمعظم التغييرات هنا متوقع أن تُحتمل.":"، في النطاق غير المحسوم.")])}
 $("mres").innerHTML='<h4 class="mh">'+esc(head)+'</h4>'+out.map(function(o){return'<p class="'+(o[0]==="warn"?"warn":"")+'">'+L(o[1],o[2])+'</p>'}).join("")+
  '<p class="caveat">'+L("A structural reading for learning and research. It is not a clinical classification of the variant.","قراءة بنيوية للتعلم والبحث، وليست تصنيفاً سريرياً للمتغير.")+'</p>';
}

/* ---------- guided tour ---------- */
var TOUR=[
 ["spectrum","The ribbon is the chain","الشريط هو السلسلة","The ribbon traces the protein's backbone from its first amino acid (blue) to its last (red). Follow the colours and you follow the chain as it folds back on itself.","يتتبع الشريط هيكل البروتين من أول حمض أميني (أزرق) إلى آخره (أحمر). اتبع الألوان وستتبع السلسلة وهي تنطوي على نفسها."],
 ["ss","Helices and strands","اللوالب والأشرطة","Coils are α-helices; flat arrows are β-strands, which line up side by side into sheets. Loops join them. Most proteins are built from these few pieces.","اللفائف لوالب ألفا، والأسهم المسطحة أشرطة بيتا تصطف جنباً إلى جنب لتكوّن صفائح. والحلقات تصل بينها. معظم البروتينات مبنية من هذه القطع القليلة."],
 ["plddt","How sure is the model?","ما مدى ثقة النموذج؟","Blue parts are predicted confidently. Yellow and orange parts are uncertain, often because they really have no fixed shape. Only reason about the blue.","الأجزاء الزرقاء متوقعة بثقة، والصفراء والبرتقالية غير مؤكدة، غالباً لأنها فعلاً بلا شكل ثابت. ابنِ استنتاجاتك على الأزرق فقط."],
 ["burial","Inside and outside","الداخل والخارج","Red residues are buried in the core, away from water; blue ones face the outside. The core holds the fold together, so changes there tend to hurt more.","الأحماض الحمراء مدفونة في اللب بعيداً عن الماء، والزرقاء تواجه الخارج. اللب يمسك الطيّ معاً، لذلك تضر التغييرات فيه أكثر عادة."],
 ["feat","Where the work happens","أين يحدث العمل","Coloured stretches are known domains; sticks mark functional sites such as where a substrate or metal binds. These come from UniProt, from experiments.","الامتدادات الملونة نطاقات معروفة، والعصيّ تحدد مواقع وظيفية مثل مكان ارتباط مادة أو معدن. هذه من UniProt، أي من تجارب."],
 ["am","Where changes would hurt","أين يضر التغيير","AlphaMissense predicts, for every position, how damaging a change would be. Red patches usually sit in the core or at functional sites. Now type a position in the mutation box.","يتنبأ AlphaMissense لكل موقع بمدى ضرر تغييره. البقع الحمراء تقع عادة في اللب أو عند المواقع الوظيفية. الآن اكتب موقعاً في مربع الطفرة."]];
var step=0;
function tour(i){step=Math.max(0,Math.min(TOUR.length-1,i));var t=TOUR[step];
 if(t[0]==="am"&&!S.amPos)setMode("burial");else setMode(t[0]);
 $("tstep").textContent=(step+1)+" / "+TOUR.length;$("ttext").innerHTML='<h4>'+L(t[1],t[2])+'</h4><p>'+L(t[3],t[4])+'</p>';
 $("tprev").disabled=step===0;$("tnext").disabled=step===TOUR.length-1;}

/* ---------- wiring ---------- */
/* ---------- search by gene, protein name or ID ---------- */
var ACC=/^([OPQ][0-9][A-Z0-9]{3}[0-9]|[A-NR-Z][0-9]([A-Z][A-Z0-9]{2}[0-9]){1,2})$/;
var TAXA={9606:["Human","الإنسان"],10090:["Mouse","الفأر"],10116:["Rat","الجرذ"],7955:["Zebrafish","سمك الزرد"],9031:["Chicken","الدجاج"]};
var stimer=null,tok=0;
function splitQ(t){var p=t.trim().split(/\s+/);var mut=p.length>1&&/^(p\.)?[A-Za-z]{0,3}\d+[A-Za-z]{0,3}$/.test(p[p.length-1])?p.pop():"";return{q:p.join(" "),mut:mut}}
async function search(q){
 var e=encodeURIComponent(q.replace(/"/g,""));
 var url="https://rest.uniprot.org/uniprotkb/search?format=json&size=12&fields=accession,gene_primary,protein_name,organism_name,organism_id,length&query="+
  encodeURIComponent('(gene_exact:"'+q+'" OR gene:"'+q+'" OR protein_name:"'+q+'") AND reviewed:true');
 var r=await fetch(url);if(!r.ok)throw 0;var j=await r.json();
 var up=q.toUpperCase();
 return(j.results||[]).map(function(x){var g=x.genes&&x.genes[0]&&x.genes[0].geneName?x.genes[0].geneName.value:"";
  var pd=x.proteinDescription||{},n=(pd.recommendedName&&pd.recommendedName.fullName.value)||(pd.submissionNames&&pd.submissionNames[0].fullName.value)||"";
  var tx=x.organism?x.organism.taxonId:0;
  return{acc:x.primaryAccession,gene:g,name:n,org:x.organism?x.organism.scientificName:"",tx:tx,len:x.sequence?x.sequence.length:"",
   rank:(g.toUpperCase()===up?0:10)+(tx===9606?0:TAXA[tx]?3:6)}}).sort(function(a,b){return a.rank-b.rank})}
function showResults(list,q,mut){
 var box=$("results");
 if(!list.length){box.innerHTML='<p class="muted">'+L("No reviewed protein found for “"+esc(q)+"”. Try the official gene symbol (e.g. TP53) or a UniProt ID.","لم نجد بروتيناً موثقاً لـ «"+esc(q)+"». جرّب رمز الجين الرسمي (مثل TP53) أو رقم UniProt.")+'</p>';box.hidden=false;return}
 box.innerHTML='<p class="rhead">'+L("Matches from UniProt (reviewed). Human first.","نتائج من UniProt (الموثقة). الإنسان أولاً.")+'</p>'+list.map(function(x){var t=TAXA[x.tx];
  return'<button type="button" class="res" data-acc="'+x.acc+'" data-mut="'+esc(mut)+'"><b>'+esc(x.gene||x.acc)+'</b><span class="rn">'+esc(x.name)+'</span><span class="ro">'+(t?L(t[0],t[1]):'<i>'+esc(x.org)+'</i>')+' · '+x.acc+' · '+x.len+' aa</span></button>'}).join("");
 box.hidden=false;
 box.querySelectorAll(".res").forEach(function(b){b.onclick=function(){box.hidden=true;load(b.dataset.acc,b.dataset.mut)}});
}
async function go(text,auto){
 var t=splitQ(text||"");if(!t.q)return;
 if(ACC.test(t.q.toUpperCase())){tok++;$("results").hidden=true;return load(t.q,t.mut)}
 var my=++tok;$("results").hidden=false;$("results").innerHTML='<p class="muted">'+L("Searching…","جارٍ البحث…")+'</p>';
 try{var list=await search(t.q);if(my!==tok)return;
  var exact=list.filter(function(x){return x.rank===0});
  if(auto&&exact.length===1){showResults(list,t.q,t.mut);$("results").hidden=true;$("more").hidden=false;return load(exact[0].acc,t.mut)}
  if(auto&&exact.length&&exact[0].tx===9606&&(exact.length<2||exact[1].tx!==9606)){showResults(list,t.q,t.mut);$("results").hidden=true;$("more").hidden=list.length<2;return load(exact[0].acc,t.mut)}
  showResults(list,t.q,t.mut)}
 catch(e){$("results").innerHTML='<p class="muted">'+L("Search is unavailable right now. You can still type a UniProt ID.","البحث غير متاح الآن. يمكنك كتابة رقم UniProt.")+'</p>'}
}
$("f").onsubmit=function(ev){ev.preventDefault();clearTimeout(stimer);$("more").hidden=true;go($("uid").value,true)};
$("uid").addEventListener("input",function(){clearTimeout(stimer);var v=$("uid").value;$("more").hidden=true;
 if(splitQ(v).q.length<2||ACC.test(splitQ(v).q.toUpperCase())){tok++;$("results").hidden=true;return}stimer=setTimeout(function(){go(v,false)},400)});
$("more").onclick=function(){$("results").hidden=!$("results").hidden};
document.querySelectorAll("[data-id]").forEach(function(b){b.onclick=function(){load(b.dataset.id,b.dataset.mut||"")}});
document.querySelectorAll("[data-mode]").forEach(function(b){b.onclick=function(){setMode(b.dataset.mode)}});
$("mf").onsubmit=function(ev){ev.preventDefault();mutate($("mut").value)};
$("tstart").onclick=function(){$("tour").hidden=false;$("tstart").hidden=true;tour(0)};
$("tprev").onclick=function(){tour(step-1)};$("tnext").onclick=function(){tour(step+1)};
$("png").onclick=function(){if(!S.v)return;var a=document.createElement("a");a.href=S.v.pngURI();a.download=(S.id||"protein")+".png";a.click()};
$("share").onclick=function(){var u=location.href;(navigator.share?navigator.share({url:u,title:document.title}):navigator.clipboard.writeText(u)).catch(function(){});$("share").classList.add("done");setTimeout(function(){$("share").classList.remove("done")},1500)};
function setLang(l){document.documentElement.dataset.l=l;document.querySelectorAll(".lsw button").forEach(function(b){b.setAttribute("aria-pressed",b.dataset.l===l)});try{localStorage.setItem("mf-lang",l)}catch(e){}}
document.querySelectorAll(".lsw button").forEach(function(b){b.onclick=function(){setLang(b.dataset.l)}});
var qs=new URLSearchParams(location.search),sl=null;try{sl=localStorage.getItem("mf-lang")}catch(e){}
setLang(qs.get("lang")||sl||"ar");
if(qs.get("id"))load(qs.get("id"),qs.get("mut")||"");else load("P04637","R175H");
})();
