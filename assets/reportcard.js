/* Masfoofa simulation report card. Everything runs in the browser; files never leave the device. */
(function(){
"use strict";
var $=function(i){return document.getElementById(i)},L=window.MF_L;
var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})};
var B=function(x){return'<bdi dir="ltr">'+x+'</bdi>'};
var FILES=[];

/* ---------- parse .xvg ---------- */
function parse(name,text){
 var meta={title:"",x:"",y:"",legends:[]},rows=[];
 text.split(/\r?\n/).forEach(function(l){
  if(!l||l[0]==="#")return;
  if(l[0]==="@"){var m;
   if((m=l.match(/^@\s+title\s+"(.*)"/)))meta.title=m[1];
   else if((m=l.match(/^@\s+xaxis\s+label\s+"(.*)"/)))meta.x=m[1];
   else if((m=l.match(/^@\s+yaxis\s+label\s+"(.*)"/)))meta.y=m[1];
   else if((m=l.match(/^@\s+s(\d+)\s+legend\s+"(.*)"/)))meta.legends[+m[1]]=m[2];
   return}
  var v=l.trim().split(/\s+/).map(Number);if(v.length>1&&v.every(isFinite))rows.push(v)});
 if(rows.length<5)return null;
 var nc=rows[0].length,x=rows.map(function(r){return r[0]}),out=[];
 for(var c=1;c<nc;c++){var y=rows.map(function(r){return r[c]});
  var leg=meta.legends[c-1]||"";out.push({file:name,meta:meta,legend:leg,x:x,y:y,kind:kind(name,meta,leg)})}
 return out}
function kind(name,m,leg){var s=(name+" "+m.title+" "+m.y+" "+leg).toLowerCase(),xl=m.x.toLowerCase();
 if(/fluct|rmsf/.test(s)||(/residue|atom/.test(xl)&&/nm/.test(m.y)))return"rmsf";
 if(/rmsd/.test(s))return"rmsd";
 if(/gyrat|rg\b/.test(s))return"rg";
 if(/temperature/.test(s))return"temp";
 if(/pressure/.test(s))return"pres";
 if(/density/.test(s))return"dens";
 if(/potential/.test(s))return"epot";
 if(/total energy|kinetic/.test(s))return"etot";
 if(/hydrogen|hbond|hbnum/.test(s))return"hb";
 if(/sasa|surface/.test(s))return"sasa";
 return"other"}
var KN={rmsd:["RMSD","RMSD"],rmsf:["RMSF (flexibility per residue)","RMSF (مرونة كل حمض أميني)"],rg:["Radius of gyration","نصف قطر الدوران"],temp:["Temperature","درجة الحرارة"],pres:["Pressure","الضغط"],dens:["Density","الكثافة"],epot:["Potential energy","الطاقة الكامنة"],etot:["Energy","الطاقة"],hb:["Hydrogen bonds","الروابط الهيدروجينية"],sasa:["Solvent-accessible surface","السطح المعرّض للمذيب"],other:["Other series","سلسلة أخرى"]};

/* ---------- statistics ---------- */
function mean(a){var s=0;for(var i=0;i<a.length;i++)s+=a[i];return s/a.length}
function sd(a){var m=mean(a),s=0;for(var i=0;i<a.length;i++)s+=(a[i]-m)*(a[i]-m);return Math.sqrt(s/Math.max(a.length-1,1))}
function down(x,y,n){if(y.length<=n)return[x,y];var k=y.length/n,X=[],Y=[];for(var i=0;i<n;i++){var a=Math.floor(i*k),b=Math.floor((i+1)*k),s=0;for(var j=a;j<b;j++)s+=y[j];X.push(x[Math.floor((a+b)/2)]);Y.push(s/(b-a))}return[X,Y]}
function ineff(a){var n=a.length;if(n<4)return 1;var m=mean(a),v=0;for(var i=0;i<n;i++)v+=(a[i]-m)*(a[i]-m);v/=n;if(v===0)return 1;var g=1;
 for(var t=1;t<n-1;t++){var c=0;for(var i=0;i<n-t;i++)c+=(a[i]-m)*(a[i+t]-m);c/=(n-t)*v;if(c<=0)break;g+=2*c*(1-t/n)}return Math.max(1,g)}
function equil(y){var n=y.length,best={t0:0,neff:0,g:1},step=Math.max(1,Math.floor(n/60));
 for(var t0=0;t0<n*0.75;t0+=step){var p=y.slice(t0),g=ineff(p),ne=p.length/g;if(ne>best.neff)best={t0:t0,neff:ne,g:g}}return best}
function slope(x,y){var mx=mean(x),my=mean(y),a=0,b=0;for(var i=0;i<x.length;i++){a+=(x[i]-mx)*(y[i]-my);b+=(x[i]-mx)*(x[i]-mx)}return b?a/b:0}
function toNs(s){var xl=(s.meta.x||"").toLowerCase();if(/\bns\b|\(ns\)/.test(xl))return 1;if(/ps/.test(xl)||!xl)return 1e-3;return 1e-3}

/* ---------- analysis ---------- */
function analyse(s){
 if(s.kind==="rmsf")return rmsf(s);
 var f=toNs(s),d=down(s.x,s.y,1500),x=d[0].map(function(v){return v*f}),y=d[1];
 var e=equil(y),px=x.slice(e.t0),py=y.slice(e.t0),m=mean(py),dev=sd(py),sem=dev*Math.sqrt(e.g/py.length);
 var dur=x[x.length-1]-x[0],tEq=x[e.t0]-x[0],sl=slope(px,py),chg=sl*(px[px.length-1]-px[0]);
 var nb=5,bm=[];for(var b=0;b<nb;b++){var a=Math.floor(b*py.length/nb),c=Math.floor((b+1)*py.length/nb);bm.push(mean(py.slice(a,c)))}
 var drift=Math.abs(chg)>Math.max(dev,3*sem)*1.0;
 var r={s:s,x:x,y:y,t0:e.t0,tEq:tEq,dur:dur,mean:m,sd:dev,sem:sem,drift:drift,chg:chg,blocks:bm,neff:e.neff,eqFrac:tEq/Math.max(dur,1e-9),notes:[]};
 note(r);return r}
function rmsf(s){var x=s.x,y=s.y.map(function(v){return v*10}),m=mean(y),srt=y.slice().sort(function(a,b){return a-b}),med=srt[Math.floor(srt.length/2)];
 var idx=y.map(function(v,i){return i}).sort(function(a,b){return y[b]-y[a]}).slice(0,5);
 var regions=[],inR=false,st=0;for(var i=0;i<y.length;i++){var hi=y[i]>2*med;if(hi&&!inR){inR=true;st=i}if((!hi||i===y.length-1)&&inR){inR=false;var en=hi?i:i-1;if(en-st>=2)regions.push([x[st],x[en]])}}
 var r={s:s,x:x,y:y,rmsf:true,mean:m,med:med,peaks:idx.map(function(i){return[x[i],y[i]]}),regions:regions,notes:[]};
 var tail=y.length>10&&(Math.max.apply(null,y.slice(0,3))>2*med||Math.max.apply(null,y.slice(-3))>2*med);
 r.notes.push(["ok","Typical flexibility (median) is "+med.toFixed(1)+" Å per residue. The most mobile residues are "+r.peaks.map(function(p){return p[0]}).join(", ")+".",
  "المرونة النموذجية (الوسيط) "+B(med.toFixed(1))+" أنغستروم لكل حمض أميني. أكثر الأحماض حركة: "+B(r.peaks.map(function(p){return p[0]}).join(", "))+"."]);
 if(regions.length)r.notes.push(["info","Flexible stretches (more than twice the median): "+regions.map(function(g){return g[0]+"–"+g[1]}).join(", ")+". These are usually loops or termini; check whether they match low-confidence or loop regions of your structure.",
  "امتدادات مرنة (أكثر من ضعف الوسيط): "+B(regions.map(function(g){return g[0]+"–"+g[1]}).join(", "))+". هذه غالباً حلقات أو أطراف؛ تحقق هل تطابق مناطق الحلقات أو المناطق ضعيفة الثقة في بنيتك."]);
 if(tail)r.notes.push(["info","The chain ends move the most. That is normal for free termini and is not a sign of instability.","أطراف السلسلة هي الأكثر حركة. هذا طبيعي للأطراف الحرة وليس علامة على عدم الاستقرار."]);
 return r}
function note(r){var k=r.s.kind,n=r.notes,m=r.mean,f=function(v,d){return v.toFixed(d==null?2:d)};
 var eqT=f(r.tEq,1),du=f(r.dur,1);
 n.push([r.eqFrac>0.5?"warn":"ok","Settling period: the first "+eqT+" ns of "+du+" ns. Analyse only what comes after it ("+f(r.dur-r.tEq,1)+" ns, about "+Math.round(r.neff)+" independent samples)."+(r.eqFrac>0.5?" More than half the run was spent settling; run longer before drawing conclusions.":""),
  "فترة الاستقرار: أول "+B(eqT)+" نانوثانية من "+B(du)+". حلّل ما بعدها فقط ("+B(f(r.dur-r.tEq,1))+" نانوثانية، نحو "+B(Math.round(r.neff))+" عينة مستقلة)."+(r.eqFrac>0.5?" أكثر من نصف المحاكاة ذهب في الاستقرار؛ أطل المحاكاة قبل أن تستنتج شيئاً.":"")]);
 if(r.drift)n.push(["warn","Still drifting after settling: it changes by "+f(Math.abs(r.chg),3)+" over the production part, more than its normal noise. The simulation has probably not converged for this quantity.",
  "ما زالت تنجرف بعد الاستقرار: تتغير بمقدار "+B(f(Math.abs(r.chg),3))+" خلال جزء الإنتاج، أكثر من تذبذبها الطبيعي. على الأرجح لم تتقارب المحاكاة لهذه الكمية."]);
 else n.push(["ok","After settling it fluctuates around a stable value with no clear drift.","بعد الاستقرار تتذبذب حول قيمة ثابتة دون انجراف واضح."]);
 if(k==="rmsd"){var A=m*10;n.push([A>4?"warn":"ok","Plateau RMSD is "+A.toFixed(1)+" ± "+(r.sem*10<0.01?"<0.01":(r.sem*10).toFixed(2))+" Å. "+(A<=2?"Very close to the starting structure.":A<=4?"Typical for a stable protein.":"Large: check whether flexible termini or a moving domain are driving it (look at RMSF), or whether the fold is changing."),
  "قيمة RMSD المستقرة "+B(A.toFixed(1)+" ± "+(r.sem*10<0.01?"<0.01":(r.sem*10).toFixed(2)))+" أنغستروم. "+(A<=2?"قريبة جداً من البنية الأولية.":A<=4?"معتادة لبروتين مستقر.":"كبيرة: تحقق هل تسببها أطراف مرنة أو نطاق متحرك (انظر RMSF)، أم أن الطي نفسه يتغير.")]);
  n.push(["info","RMSD alone cannot prove a simulation has converged; it only shows distance from the start. Use it with other quantities and with repeat runs.","RMSD وحده لا يثبت أن المحاكاة تقاربت؛ إنه يقيس البعد عن البداية فقط. استخدمه مع كميات أخرى ومع تكرار المحاكاة."])}
 if(k==="rg"){var c=(r.y[r.y.length-1]-r.y[0])/r.y[0]*100;n.push([Math.abs(c)>5?"warn":"ok","Radius of gyration "+f(m)+" nm; it changed "+c.toFixed(1)+"% from start to end. "+(Math.abs(c)>5?"The protein is expanding or compacting noticeably.":"The overall size stays stable."),
  "نصف قطر الدوران "+B(f(m))+" نانومتر؛ تغيّر "+B(c.toFixed(1)+"%")+" من البداية إلى النهاية. "+(Math.abs(c)>5?"البروتين يتمدد أو ينضغط بشكل ملحوظ.":"الحجم العام ثابت.")])}
 if(k==="temp"){var T=[298,300,303,310,323].reduce(function(a,b){return Math.abs(b-m)<Math.abs(a-m)?b:a});var off=Math.abs(m-T);
  n.push([off>3?"warn":"ok","Average "+f(m,1)+" K (likely target "+T+" K), fluctuating ± "+f(r.sd,1)+" K. "+(off>3?"The thermostat is not holding the target well; check tau_t and ref_t.":"The thermostat is doing its job."),
  "المتوسط "+B(f(m,1))+" كلفن (الهدف على الأرجح "+B(T)+")، بتذبذب ± "+B(f(r.sd,1))+". "+(off>3?"منظم الحرارة لا يثبّت الهدف جيداً؛ راجع tau_t و ref_t.":"منظم الحرارة يؤدي عمله.")])}
 if(k==="pres"){n.push([Math.abs(m-1)>Math.max(3*r.sem,30)?"warn":"ok","Average "+f(m,1)+" bar, fluctuating ± "+f(r.sd,0)+" bar. Swings of hundreds of bar are normal in small systems; what matters is that the average is near the target (usually 1 bar).",
  "المتوسط "+B(f(m,1))+" بار، بتذبذب ± "+B(f(r.sd,0))+". تذبذب بمئات البارات طبيعي في الأنظمة الصغيرة؛ المهم أن يكون المتوسط قريباً من الهدف (عادة 1 بار)."])}
 if(k==="dens"){n.push([(m<950||m>1100)?"warn":"ok","Average density "+f(m,1)+" kg/m³. "+(m<950||m>1100?"Unusual for a protein in water (expected about 1000–1030); check the box and pressure coupling.":"As expected for a protein in water."),
  "متوسط الكثافة "+B(f(m,1))+" كغ/م³. "+(m<950||m>1100?"غير معتاد لبروتين في الماء (المتوقع نحو 1000–1030)؛ راجع الصندوق وضبط الضغط.":"كما هو متوقع لبروتين في الماء.")])}
 if(k==="epot"){n.push([m>0?"warn":"ok","Average potential energy "+m.toExponential(3)+" kJ/mol. "+(m>0?"A positive potential energy usually means something is wrong with the system.":"Negative and stable, as expected."),
  "متوسط الطاقة الكامنة "+B(m.toExponential(3))+" كيلوجول/مول. "+(m>0?"الطاقة الكامنة الموجبة تعني غالباً خللاً في النظام.":"سالبة ومستقرة، كما هو متوقع.")])}
}

/* ---------- drawing ---------- */
function plot(r){
 var W=640,H=230,pl=52,pr=12,pt=12,pb=34,x=r.x,y=r.y,xmin=x[0],xmax=x[x.length-1];
 var ymin=Math.min.apply(null,y),ymax=Math.max.apply(null,y);if(ymax===ymin){ymax+=1;ymin-=1}var pad=(ymax-ymin)*.08;ymin-=pad;ymax+=pad;
 var X=function(v){return pl+(v-xmin)/(xmax-xmin||1)*(W-pl-pr)},Y=function(v){return pt+(1-(v-ymin)/(ymax-ymin))*(H-pt-pb)};
 var p="";for(var i=0;i<x.length;i++)p+=(i?"L":"M")+X(x[i]).toFixed(1)+" "+Y(y[i]).toFixed(1);
 var g='<svg viewBox="0 0 '+W+' '+H+'" class="plot" role="img">';
 if(!r.rmsf&&r.t0>0)g+='<rect x="'+pl+'" y="'+pt+'" width="'+(X(x[r.t0])-pl)+'" height="'+(H-pt-pb)+'" fill="#F2A93B" opacity=".16"/><text x="'+(pl+6)+'" y="'+(pt+14)+'" class="lab">settling · استقرار</text>';
 if(r.rmsf&&r.regions)r.regions.forEach(function(g2){g+='<rect x="'+X(g2[0])+'" y="'+pt+'" width="'+Math.max(2,X(g2[1])-X(g2[0]))+'" height="'+(H-pt-pb)+'" fill="#E2603B" opacity=".12"/>'});
 for(var k=0;k<=4;k++){var v=ymin+(ymax-ymin)*k/4,yy=Y(v);g+='<line x1="'+pl+'" x2="'+(W-pr)+'" y1="'+yy+'" y2="'+yy+'" stroke="#E5DACB" stroke-width="1"/><text x="'+(pl-6)+'" y="'+(yy+4)+'" class="ax" text-anchor="end">'+fmt(v)+'</text>'}
 for(k=0;k<=4;k++){var xv=xmin+(xmax-xmin)*k/4;g+='<text x="'+X(xv)+'" y="'+(H-12)+'" class="ax" text-anchor="middle">'+fmt(xv)+'</text>'}
 g+='<path d="'+p+'" fill="none" stroke="#1E1A17" stroke-width="1.3"/>';
 if(!r.rmsf){var ym=Y(r.mean);g+='<line x1="'+X(x[r.t0])+'" x2="'+(W-pr)+'" y1="'+ym+'" y2="'+ym+'" stroke="#E2603B" stroke-width="2" stroke-dasharray="6 4"/>'}
 g+='<text x="'+(W-pr)+'" y="'+(H-1)+'" class="ax" text-anchor="end">'+(r.rmsf?"residue":"time (ns)")+'</text></svg>';return g}
function fmt(v){var a=Math.abs(v);return a>=1e4||(a>0&&a<0.01)?v.toExponential(1):a>=100?v.toFixed(0):a>=10?v.toFixed(1):v.toFixed(2)}

/* ---------- checklist (paraphrased from Communications Biology 2023, CC BY 4.0) ---------- */
var CK=[
 ["1a","Convergence","التقارب","You show that the quantities you measure have stopped changing (for example, a time series).","تُظهر أن الكميات التي تقيسها توقفت عن التغير (مثلاً بسلسلة زمنية).","auto-eq"],
 ["1b","Convergence","التقارب","You state where equilibration ends, where production starts, and how much production data you analysed.","تذكر أين ينتهي الاستقرار وأين يبدأ الإنتاج، وكم من بيانات الإنتاج حللت.","auto-split"],
 ["1c","Convergence","التقارب","You ran at least three independent simulations per condition and analysed them statistically.","أجريت ثلاث محاكيات مستقلة على الأقل لكل حالة وحللتها إحصائياً.","auto-rep"],
 ["1d","Convergence","التقارب","You show that results do not depend on the starting structure.","تُظهر أن النتائج لا تعتمد على البنية الأولية.",""],
 ["2a","Experiments","التجارب","You compare something you computed with an experiment (mutations, binding, NMR, SAXS, FRET…).","تقارن شيئاً حسبته بتجربة (طفرات، ارتباط، NMR، SAXS، FRET…).",""],
 ["3b","Method","الطريقة","You justify that the model (force field, water model, solvent) is accurate enough for the question.","تبرر أن النموذج (حقل القوة، نموذج الماء، المذيب) دقيق بما يكفي للسؤال.",""],
 ["3c","Method","الطريقة","If the event is slower than plain MD can reach, you used enhanced sampling and reported how; if not, you say why plain MD is enough.","إن كان الحدث أبطأ مما تبلغه المحاكاة العادية فقد استخدمت تقنيات أخذ عينات معززة ووصفتها؛ وإلا فذكرت لماذا تكفي المحاكاة العادية.",""],
 ["4a","Reproducibility","قابلية التكرار","A table of the system: box size, number of atoms and waters, salt concentration.","جدول للنظام: حجم الصندوق، وعدد الذرات وجزيئات الماء، وتركيز الملح.",""],
 ["4b","Reproducibility","قابلية التكرار","Setup details: protonation states, restraints, cutoffs, thermostat and barostat.","تفاصيل الإعداد: حالات البروتنة، والقيود، والمسافات الحدية، ومنظما الحرارة والضغط.",""],
 ["4c","Reproducibility","قابلية التكرار","The simulation and analysis software, with versions.","برامج المحاكاة والتحليل، مع الإصدارات.",""],
 ["4d","Reproducibility","قابلية التكرار","Starting coordinates, input files and final coordinates are shared (supplement or public repository).","الإحداثيات الأولية وملفات الإدخال والإحداثيات النهائية متاحة (ملحق أو مستودع عام).",""],
 ["4e","Reproducibility","قابلية التكرار","Any custom code or parameters are shared.","أي كود أو معاملات خاصة متاحة.",""]];
var ST={};
function autoStatus(id,R){var ts=R.filter(function(r){return!r.rmsf}),bykind={};ts.forEach(function(r){(bykind[r.s.kind]=bykind[r.s.kind]||[]).push(r)});
 var maxRep=Math.max(0,Math.max.apply(null,Object.keys(bykind).map(function(k){return bykind[k].length}).concat([0])));
 if(id==="auto-eq"){if(!ts.length)return null;var dr=ts.filter(function(r){return r.drift});return dr.length?["part",L("Your files show settling, but "+dr.length+" series still drift. Fix that or say so.","ملفاتك تُظهر الاستقرار، لكن "+B(dr.length)+" من السلاسل ما زالت تنجرف. عالج ذلك أو اذكره.")]:["yes",L("Your time series level off after settling. Include these plots.","سلاسلك الزمنية تستقر بعد فترة الاستقرار. أرفق هذه الرسوم.")]}
 if(id==="auto-split"){if(!ts.length)return null;var t=Math.max.apply(null,ts.map(function(r){return r.tEq}));return["part",L("Suggested: treat the first "+t.toFixed(1)+" ns as equilibration and analyse the rest. Write this in your methods.","المقترح: اعتبر أول "+B(t.toFixed(1))+" نانوثانية استقراراً وحلّل الباقي. اكتب ذلك في قسم الطرق.")]}
 if(id==="auto-rep"){if(!ts.length)return null;return maxRep>=3?["yes",L(maxRep+" runs of the same quantity uploaded.",B(maxRep)+" محاكاة للكمية نفسها مرفوعة.")]:["no",L("Only "+maxRep+" run(s) of each quantity uploaded. Three or more independent runs are expected.","رُفعت "+B(maxRep)+" محاكاة فقط لكل كمية. المتوقع ثلاث محاكيات مستقلة أو أكثر.")]}
 return null}
function checklist(R){
 $("ck").innerHTML=CK.map(function(c){var a=c[5]?autoStatus(c[5],R):null,s=ST[c[0]]||(a?a[0]:"");
  return'<div class="ckrow" data-id="'+c[0]+'"><span class="ckid">'+c[0]+'</span><div><p>'+L(c[3],c[4])+'</p>'+(a?'<p class="auto">'+a[1]+'</p>':'')+'</div>'+
   '<div class="seg" role="group">'+["yes","part","no","na"].map(function(v){return'<button data-v="'+v+'" aria-pressed="'+(s===v)+'">'+{yes:L("Yes","نعم"),part:L("Partly","جزئياً"),no:L("No","لا"),na:L("N/A","لا ينطبق")}[v]+'</button>'}).join("")+'</div></div>'}).join("");
 document.querySelectorAll(".ckrow .seg button").forEach(function(b){b.onclick=function(){var id=b.closest(".ckrow").dataset.id;ST[id]=b.dataset.v;b.parentNode.querySelectorAll("button").forEach(function(x){x.setAttribute("aria-pressed",x===b)});score()}});
 CK.forEach(function(c){if(!ST[c[0]]&&c[5]){var a=autoStatus(c[5],R);if(a)ST[c[0]]=a[0]}});score()}
function score(){var done=CK.filter(function(c){return ST[c[0]]==="yes"||ST[c[0]]==="na"}).length;$("ckscore").innerHTML=L(done+" of "+CK.length+" items covered",B(done)+" من "+B(CK.length)+" بنود مستوفاة")}

/* ---------- render ---------- */
var R=[];
function run(){
 R=[];FILES.forEach(function(s){try{R.push(analyse(s))}catch(e){}});
 if(!R.length){$("out").hidden=true;return}
 $("out").hidden=false;
 var warn=R.reduce(function(a,r){return a+r.notes.filter(function(n){return n[0]==="warn"}).length},0);
 $("verdict").className="verdict "+(warn?"v-warn":"v-ok");
 $("verdict").innerHTML=warn?L("<b>"+warn+" thing"+(warn>1?"s":"")+" to look at</b> before you trust these results. Details below.","<b>"+B(warn)+" نقاط تحتاج انتباهك</b> قبل أن تثق بهذه النتائج. التفاصيل أدناه."):L("<b>Nothing alarming.</b> The quantities you uploaded behave like a settled simulation. Check the notes and the checklist below.","<b>لا شيء مقلق.</b> الكميات التي رفعتها تتصرف كمحاكاة مستقرة. راجع الملاحظات وقائمة التحقق أدناه.");
 $("series").innerHTML=R.map(function(r,i){var kn=KN[r.s.kind];
  return'<article class="card ser"><div class="sh"><h3>'+L(kn[0],kn[1])+(r.s.legend&&r.s.kind!=="rmsf"&&kn[0].toLowerCase().indexOf(r.s.legend.toLowerCase())<0?' <span class="muted">'+esc(r.s.legend)+'</span>':'')+'</h3><span class="fn ltr">'+esc(r.s.file)+'</span></div>'+plot(r)+
   '<ul class="notes">'+r.notes.map(function(n){return'<li class="n-'+n[0]+'">'+L(n[1],n[2])+'</li>'}).join("")+'</ul></article>'}).join("");
 // replicas
 var by={};R.filter(function(r){return!r.rmsf}).forEach(function(r){(by[r.s.kind]=by[r.s.kind]||[]).push(r)});
 var rep=Object.keys(by).filter(function(k){return by[k].length>1}).map(function(k){var a=by[k],ms=a.map(function(r){return r.mean}),spread=Math.max.apply(null,ms)-Math.min.apply(null,ms),se=Math.max.apply(null,a.map(function(r){return r.sem}));
  var msd=mean(a.map(function(r){return r.sd})),ok=spread<=Math.max(4*se,msd);return'<li class="n-'+(ok?"ok":"warn")+'">'+L(KN[k][0]+": "+a.length+" runs, averages "+ms.map(function(v){return fmt(v)}).join(", ")+". "+(ok?"They agree.":"They disagree more than their noise: the runs sample different states, so one run alone would mislead."),
   KN[k][1]+": "+B(a.length)+" محاكاة، المتوسطات "+B(ms.map(function(v){return fmt(v)}).join(", "))+". "+(ok?"متوافقة.":"تختلف أكثر من تذبذبها: المحاكيات تأخذ عينات من حالات مختلفة، لذا ستضللك محاكاة واحدة وحدها."))+'</li>'});
 $("reps").innerHTML=rep.length?'<ul class="notes">'+rep.join("")+'</ul>':'<p class="muted">'+L("Upload the same quantity from two or more independent runs (for example rmsd_run1.xvg, rmsd_run2.xvg) to compare them.","ارفع الكمية نفسها من محاكاتين مستقلتين أو أكثر (مثل rmsd_run1.xvg و rmsd_run2.xvg) لمقارنتها.")+'</p>';
 checklist(R)}
function addFiles(list){var n=list.length,done=0;Array.prototype.forEach.call(list,function(f){var rd=new FileReader();rd.onload=function(){var p=parse(f.name,rd.result);if(p)FILES=FILES.concat(p);else bad.push(f.name);if(++done===n){fin()}};rd.readAsText(f)});
 var bad=[];function fin(){$("flist").innerHTML=FILES.map(function(s){return'<span class="chipf ltr">'+esc(s.file)+(s.legend?" · "+esc(s.legend):"")+'</span>'}).join("")+(bad.length?'<p class="muted">'+L("Could not read: ","تعذرت قراءة: ")+esc(bad.join(", "))+'</p>':'');run()}}
$("file").onchange=function(){addFiles(this.files);this.value=""};
var dz=$("drop");["dragenter","dragover"].forEach(function(e){dz.addEventListener(e,function(ev){ev.preventDefault();dz.classList.add("over")})});
["dragleave","drop"].forEach(function(e){dz.addEventListener(e,function(ev){ev.preventDefault();dz.classList.remove("over")})});
dz.addEventListener("drop",function(ev){addFiles(ev.dataTransfer.files)});
$("clear").onclick=function(){FILES=[];ST={};$("flist").innerHTML="";$("out").hidden=true};

/* ---------- example data ---------- */
function rng(seed){return function(){seed=(seed*16807)%2147483647;return(seed-1)/2147483646}}
function gauss(r){return Math.sqrt(-2*Math.log(r()+1e-12))*Math.cos(2*Math.PI*r())}
function xvg(title,xl,yl,pts,leg){return'# example data made by Masfoofa\n@    title "'+title+'"\n@    xaxis  label "'+xl+'"\n@    yaxis  label "'+yl+'"\n'+(leg?'@ s0 legend "'+leg+'"\n':"")+pts.map(function(p){return p[0].toFixed(3)+"  "+p[1].toFixed(5)}).join("\n")}
$("example").onclick=function(){var r=rng(7),f=[],i,t;
 for(var rep=1;rep<=3;rep++){var pts=[];for(i=0;i<=1000;i++){t=i*50;var base=0.17+0.005*(rep-2);pts.push([t,base*(1-Math.exp(-t/4000))+0.012*gauss(r)+(t<200?0:0)])}f.push(["rmsd_run"+rep+".xvg",xvg("RMSD","Time (ps)","RMSD (nm)",pts)])}
 var pr=[];for(i=1;i<=129;i++){var v=0.06+0.03*Math.abs(Math.sin(i/6))+(i<4||i>125?0.25:0)+(i>=45&&i<=50?0.12:0)+(i>=100&&i<=104?0.09:0)+0.01*Math.abs(gauss(r));pr.push([i,v])}f.push(["rmsf.xvg",xvg("RMS fluctuation","Residue","(nm)",pr)]);
 var te=[];for(i=0;i<=1000;i++)te.push([i*50,300+1.9*gauss(r)]);f.push(["temperature.xvg",xvg("GROMACS Energies","Time (ps)","(K)",te,"Temperature")]);
 var pe=[];for(i=0;i<=1000;i++)pe.push([i*50,1+140*gauss(r)]);f.push(["pressure.xvg",xvg("GROMACS Energies","Time (ps)","(bar)",pe,"Pressure")]);
 var rg=[];for(i=0;i<=1000;i++)rg.push([i*50,1.40+0.03*(i/1000)+0.006*gauss(r)]);f.push(["gyrate.xvg",xvg("Radius of gyration (total and around axes)","Time (ps)","Rg (nm)",rg,"Rg")]);
 FILES=[];ST={};f.forEach(function(x){FILES=FILES.concat(parse(x[0],x[1]))});
 $("flist").innerHTML=FILES.map(function(s){return'<span class="chipf ltr">'+esc(s.file)+'</span>'}).join("")+'<p class="muted">'+L("Example data, made up to show what the report looks like.","بيانات مثال مصطنعة لتوضيح شكل التقرير.")+'</p>';run()};

/* ---------- export ---------- */
$("md").onclick=function(){var ar=document.documentElement.dataset.l==="ar",lines=["# Simulation report card","","Made with Masfoofa (masfoofa.github.io/tools/report-card). Checklist items paraphrased from the Reliability and reproducibility checklist for molecular dynamics simulations, Communications Biology 6, 268 (2023), CC BY 4.0.",""];
 R.forEach(function(r){lines.push("## "+KN[r.s.kind][0]+" ("+r.s.file+")");r.notes.forEach(function(n){lines.push("- "+n[1].replace(/<[^>]+>/g,""))});lines.push("")});
 lines.push("## Checklist","","| Item | Status |","| --- | --- |");CK.forEach(function(c){lines.push("| "+c[0]+" "+c[3]+" | "+(ST[c[0]]||"not answered")+" |")});
 var a=document.createElement("a");a.href=URL.createObjectURL(new Blob([lines.join("\n")],{type:"text/markdown"}));a.download="simulation-report-card.md";a.click()};
$("print").onclick=function(){window.print()};
})();
