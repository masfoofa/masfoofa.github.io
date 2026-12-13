#!/usr/bin/env python3
"""Builds training/try/index.html, an in-browser Python and R playground. Run: python3 try.py"""
import json
from doodles import FILTERS, laptop

PYV = "0.27.8"; WEBRV = "0.6.1"
REPO = "https://github.com/masfoofa/training"
FILES = ["samples.tsv","genes.tsv","counts.tsv","proteins.fasta","variants.vcf","genes.gff3"]

PY = {
"2.1 · Basics": '''seq = "ATGGCGTACGCTTAGGCGCATTAA"
gc = (seq.count("G") + seq.count("C")) / len(seq)
print("length:", len(seq))
print(f"GC content: {gc:.2f}")

codons = [seq[i:i+3] for i in range(0, len(seq), 3)]
print("codons:", codons)''',
"2.3 · Read a FASTA file": '''lengths = {}
name = None
with open("data/proteins.fasta") as f:
    for line in f:
        line = line.strip()
        if line.startswith(">"):
            name = line[1:].split()[0]
            lengths[name] = 0
        else:
            lengths[name] += len(line)

print(len(lengths), "proteins")
longest = max(lengths, key=lengths.get)
print("longest:", longest, lengths[longest], "aa")''',
"2.4 · Tables with pandas": '''import pandas as pd

counts = pd.read_csv("data/counts.tsv", sep="\\t", index_col="gene_id")
samples = pd.read_csv("data/samples.tsv", sep="\\t", index_col="sample_id")

print(counts.shape)
lib = counts.sum().rename("total_reads")
print(samples.join(lib).groupby("condition")["total_reads"].mean())''',
"2.5 · A plot with matplotlib": '''import pandas as pd
import matplotlib.pyplot as plt

counts = pd.read_csv("data/counts.tsv", sep="\\t", index_col="gene_id")
samples = pd.read_csv("data/samples.tsv", sep="\\t", index_col="sample_id")
lib = counts.sum() / 1000
colors = ["#F2A93B" if c == "control" else "#E2603B" for c in samples.loc[lib.index, "condition"]]

fig, ax = plt.subplots(figsize=(7, 3.5))
ax.bar(lib.index, lib.values, color=colors)
ax.set_ylabel("reads (thousands)")
ax.set_title("Library size per sample (yellow = control, orange = heat)")
plt.tight_layout()''',
"2.6 · Biopython": '''from Bio import SeqIO
from Bio.SeqUtils.ProtParam import ProteinAnalysis

for rec in list(SeqIO.parse("data/proteins.fasta", "fasta"))[:5]:
    seq = str(rec.seq).replace("*", "")
    p = ProteinAnalysis(seq)
    print(f"{rec.id}  {len(seq)} aa  {p.molecular_weight()/1000:.1f} kDa  pI {p.isoelectric_point():.1f}")''',
}
R = {
"3.1 · Basics": '''x <- c(12, 7, 30, 4)
names(x) <- c("S01", "S02", "S03", "S04")
mean(x)
x[x > 10]
log2(x + 1)''',
"3.2 · dplyr": '''library(readr)
library(dplyr)

genes <- read_tsv("data/genes.tsv", show_col_types = FALSE)
genes |>
  mutate(length_kb = (end - start) / 1000) |>
  group_by(biotype) |>
  summarise(n = n(), median_kb = median(length_kb)) |>
  arrange(desc(n))''',
"3.3 · tidyr: long tables and joins": '''library(readr)
library(dplyr)
library(tidyr)

counts  <- read_tsv("data/counts.tsv", show_col_types = FALSE)
samples <- read_tsv("data/samples.tsv", show_col_types = FALSE)

counts |>
  pivot_longer(-gene_id, names_to = "sample_id", values_to = "count") |>
  left_join(samples, by = "sample_id") |>
  group_by(condition) |>
  summarise(total_reads = sum(count))''',
"3.4 · ggplot2": '''library(readr)
library(dplyr)
library(tidyr)
library(ggplot2)

counts  <- read_tsv("data/counts.tsv", show_col_types = FALSE)
samples <- read_tsv("data/samples.tsv", show_col_types = FALSE)

long <- counts |>
  pivot_longer(-gene_id, names_to = "sample_id", values_to = "count") |>
  left_join(samples, by = "sample_id")

ggplot(long, aes(sample_id, log2(count + 1), fill = condition)) +
  geom_boxplot(outlier.size = 0.4) +
  scale_fill_manual(values = c(control = "#F2A93B", heat = "#E2603B")) +
  labs(x = NULL, y = "log2(count + 1)") +
  theme_minimal()''',
}

PAGE = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Try it in your browser · Masfoofa training</title>
<meta name="description" content="Run Python and R from the Masfoofa training path in your browser, with the course data already loaded. Nothing to install.">
<meta name="theme-color" content="#F6EEE3"><link rel="icon" href="../../assets/favicon.svg" type="image/svg+xml">
<meta name="claude:search" content="Masfoofa in-browser code playground: Python (Pyodide) and R (webR) editors with the training course data preloaded, examples from Stages 2 and 3, output and plots shown below. Warm cream design.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Geist+Mono&family=Noto+Kufi+Arabic:wght@500;600&family=Noto+Naskh+Arabic:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../assets/style.css"><link rel="stylesheet" href="../../assets/try.css">
<script>document.documentElement.classList.add("js")</script></head><body>
{FILTERS}
<header class="top"><a class="brand" href="../../" aria-label="Masfoofa home"><img src="../../assets/wordmark.svg" alt="مصفوفة" width="150" height="40"><span class="latin">Masfoofa</span></a>
<a class="pill" href="../">The training path</a></header>
<main class="try">
<div class="try-hero"><div>
<p class="kicker">Training · Try it <span lang="ar">· جرّب في المتصفح</span></p>
<h1>Run the code right here.</h1>
<p class="sub">Python and R from Stages 2 and 3, running inside your browser, with the course data already loaded. Nothing to install.</p>
<p class="sub ar" lang="ar" dir="rtl">شغّل كود بايثون وR من المرحلتين 2 و3 داخل متصفحك، مع بيانات المسار جاهزة. لا تحتاج إلى تثبيت أي شيء.</p></div>{laptop()}</div>

<div class="ide">
 <div class="bar">
  <div class="tabs" role="tablist"><button role="tab" data-lang="py" aria-selected="true">Python</button><button role="tab" data-lang="r" aria-selected="false">R</button></div>
  <select id="ex" aria-label="Example"></select>
  <button id="run" class="runbtn">Run ▶</button>
 </div>
 <textarea id="code" spellcheck="false" autocapitalize="off" autocomplete="off" aria-label="Code"></textarea>
 <div class="status" id="status">Press Run. The first run downloads Python (about 30 MB), so give it a moment.</div>
 <pre id="out" aria-live="polite"></pre>
 <div id="plots"></div>
</div>

<section class="notes">
<div><h3>Your data is here</h3><p>The files from <code>data/</code> are loaded for you: {", ".join(f"<code>{f}</code>" for f in FILES)}. Open them with the same paths as in the lessons, for example <code>data/counts.tsv</code>.</p></div>
<div><h3>Good to know</h3><p><b>Ctrl+Enter</b> runs the code. Everything runs on your own device, nothing is sent to us. The page forgets your code when you close it, so copy anything you want to keep.</p></div>
<div><h3>What this can't do</h3><p>Stage 1 (the Linux terminal) and the tools in Stages 4 and 5 (salmon, DESeq2 on full data, GROMACS) need a real computer. Set yours up with <a href="{REPO}/tree/main/stage0">Stage 0</a>.</p></div>
</section>
</main>
<footer class="foot"><span lang="ar">مصفوفة</span> · Masfoofa<span class="sep"></span>Python by Pyodide · R by webR<span class="sep"></span>Code MIT · Content CC BY 4.0</footer>
<script type="module">
const EX={{py:{json.dumps(PY)},r:{json.dumps(R)}}};
const FILES={json.dumps(FILES)};
const $=id=>document.getElementById(id), code=$("code"), out=$("out"), plots=$("plots"), status=$("status");
let lang="py", py=null, webR=null, shelter=null, rpk=false, busy=false;
const drafts={{}};
function fill(){{const s=$("ex");s.innerHTML="";for(const k of Object.keys(EX[lang])){{const o=document.createElement("option");o.textContent=k;s.appendChild(o)}};code.value=drafts[lang]??EX[lang][s.value]}}
$("ex").onchange=()=>{{code.value=EX[lang][$("ex").value];drafts[lang]=code.value}};
code.oninput=()=>drafts[lang]=code.value;
code.onkeydown=e=>{{if((e.ctrlKey||e.metaKey)&&e.key==="Enter"){{e.preventDefault();run()}}
 if(e.key==="Tab"){{e.preventDefault();const s=code.selectionStart;code.setRangeText("    ",s,code.selectionEnd,"end");drafts[lang]=code.value}}}};
document.querySelectorAll(".tabs button").forEach(b=>b.onclick=()=>{{lang=b.dataset.lang;
 document.querySelectorAll(".tabs button").forEach(x=>x.setAttribute("aria-selected",x===b));fill();out.textContent="";plots.innerHTML="";
 status.textContent=lang==="py"?(py?"Python is ready.":"Press Run. The first run downloads Python (about 30 MB)."):(webR?"R is ready.":"Press Run. The first run downloads R and its packages (about 60 MB), which can take a minute.")}});
async function getData(){{const d={{}};for(const f of FILES){{d[f]=new Uint8Array(await (await fetch("data/"+f)).arrayBuffer())}};return d}}
async function startPy(){{status.textContent="Downloading Python…";
 const {{loadPyodide}}=await import("https://cdn.jsdelivr.net/pyodide/v{PYV}/full/pyodide.mjs");
 py=await loadPyodide();status.textContent="Loading pandas, matplotlib and Biopython…";
 await py.loadPackage(["pandas","matplotlib","biopython"]);
 py.FS.mkdirTree("/home/pyodide/data");const d=await getData();for(const f in d)py.FS.writeFile("/home/pyodide/data/"+f,d[f]);
 py.runPython('import os; os.chdir("/home/pyodide"); import matplotlib; matplotlib.use("AGG"); import matplotlib.pyplot')}}
async function startR(){{status.textContent="Downloading R…";
 const {{WebR}}=await import("https://webr.r-wasm.org/v{WEBRV}/webr.mjs");
 webR=new WebR();await webR.init();status.textContent="Installing readr, dplyr, tidyr and ggplot2… (first time only)";
 await webR.installPackages(["readr","dplyr","tidyr","ggplot2"],{{quiet:true}});
 await webR.FS.mkdir("/home/web_user/data");const d=await getData();for(const f in d)await webR.FS.writeFile("/home/web_user/data/"+f,d[f]);
 await webR.evalRVoid('setwd("/home/web_user")');shelter=await new webR.Shelter();}}
async function run(){{if(busy)return;busy=true;$("run").disabled=true;out.textContent="";plots.innerHTML="";out.classList.remove("err");
 try{{
  if(lang==="py"){{if(!py)await startPy();status.textContent="Running…";
   let buf="";py.setStdout({{batched:s=>buf+=s+"\\n"}});py.setStderr({{batched:s=>buf+=s+"\\n"}});
   try{{const r=await py.runPythonAsync(code.value);if(r!==undefined&&r!==null&&buf==="")buf=String(r)}}
   catch(e){{const L=String(e.message).split("\\n"),k=L.findIndex(l=>l.includes('File "<exec>"'));buf+=(k>0?["Traceback (most recent call last):"].concat(L.slice(k)):L).join("\\n");out.classList.add("err")}}
   const imgs=py.runPython(`
import matplotlib.pyplot as plt, io, base64
_o=[]
for _n in plt.get_fignums():
    _b=io.BytesIO(); plt.figure(_n).savefig(_b, format="png", dpi=110); _o.append(base64.b64encode(_b.getvalue()).decode())
plt.close("all"); _o`).toJs();
   for(const b of imgs){{const i=new Image();i.src="data:image/png;base64,"+b;plots.appendChild(i)}}
   out.textContent=buf||(imgs.length?"":"(no output)");status.textContent="Done.";
  }}else{{if(!webR)await startR();status.textContent="Running…";
   const res=await shelter.captureR(code.value,{{withAutoprint:true,captureStreams:true,captureConditions:false,captureGraphics:{{width:760,height:440}}}});
   out.textContent=res.output.map(o=>o.data).join("\\n")||(res.images.length?"":"(no output)");
   if(res.output.some(o=>o.type==="stderr"&&/^Error/.test(o.data)))out.classList.add("err");
   for(const im of res.images){{const c=document.createElement("canvas");c.width=im.width;c.height=im.height;c.getContext("2d").drawImage(im,0,0);plots.appendChild(c)}}
   await shelter.purge();status.textContent="Done.";}}
 }}catch(e){{out.textContent=String(e.message||e);out.classList.add("err");status.textContent="Something went wrong. Check your internet connection and try again."}}
 busy=false;$("run").disabled=false}}
$("run").onclick=run;fill();
const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{e.target.classList.add("in");io.unobserve(e.target)}}}}),{{threshold:.3}});
document.querySelectorAll(".doodle").forEach(d=>io.observe(d));
</script></body></html>"""
open("training/try/index.html","w").write(PAGE)
print("built try")

from shell import retrofit
retrofit("training/try/index.html", "../../", "training/", ("../", "The training path"))
