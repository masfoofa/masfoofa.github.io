#!/usr/bin/env python3
"""Builds tools/gromacs-errors/index.html"""
import os
from shell import page
from doodles import laptop
def L(en, ar, tag="span"): return f'<{tag} class="t-en">{en}</{tag}><{tag} class="t-ar" dir="rtl">{ar}</{tag}>'
body = f'''<main class="tool"><div class="pagehead"><div><p class="kicker">Tools · GROMACS error explainer · مفسّر أخطاء GROMACS</p>
{L("<h1>Paste your GROMACS error. Get the fix.</h1>","<h1>الصق خطأ GROMACS. خذ الحل.</h1>","div")}
{L('<p class="sub">A checked library of the errors beginners hit most, each with what it means, why it happened and exactly what to do. No guessing chatbot: every answer was written and reviewed by hand.</p>','<p class="sub">مكتبة مُراجعة لأكثر الأخطاء التي يواجهها المبتدئون، لكل منها معناه وسببه وما تفعله بالضبط. لا روبوت محادثة يخمّن: كل جواب كُتب وروجع يدوياً.</p>',"div")}
<div class="lsw" role="group" aria-label="Language"><button data-l="ar">العربية</button><button data-l="en">English</button></div></div>{laptop()}</div>
<div class="wrap">
<textarea id="err" class="errbox" rows="7" spellcheck="false" placeholder="Fatal error:&#10;number of coordinates in coordinate file (solv_ions.gro, 33892)&#10;does not match topology (topol.top, 33898)"></textarea>
<div class="btnrow"><button id="go">{L("Explain","فسّر")}</button><button id="ex" class="ghostb">{L("Show an example","اعرض مثالاً")}</button></div>
<div id="res" class="res"></div>
<h2>{L("Browse all errors","تصفح كل الأخطاء")}</h2>
<input id="q" class="qbox" type="search" placeholder="Search · ابحث: LINCS, topology, charge…" aria-label="Search errors">
<p id="count" class="muted"></p><div id="all"></div>
<p class="credit">Causes and fixes are based on the GROMACS user guide, “Common errors when using GROMACS”, rewritten in plain language, with common beginner cases added. Always read the full message GROMACS prints. Missing an error? Reply to any Masfoofa issue email and we will add it.</p>
</div></main>'''
os.makedirs("tools/gromacs-errors", exist_ok=True)
open("tools/gromacs-errors/index.html","w").write(page("tools/gromacs-errors/","GROMACS error explainer · Masfoofa",
 "Paste a GROMACS error and get what it means and how to fix it, in Arabic and English. A hand-checked library of common errors.",
 "Masfoofa GROMACS error explainer: paste an error message to get matched, hand-written explanations and step-by-step fixes in Arabic and English, plus a searchable library of common pdb2gmx, grompp and mdrun errors linked to training lessons.",
 body,"../../","tools/",css=("bi.css","tools.css"),scripts='<script src="../../assets/bi.js"></script><script src="../../assets/gmxerrors.js"></script>'))
print("built gromacs errors")
