#!/usr/bin/env python3
"""Builds the Masfoofa home page. Run: python3 build.py"""
import math
from doodles import FILTERS, dna, protein, matrix, laptop, cell, kidsun, arrow
BASE = "https://masfoofa.github.io"
SUB = "https://masfoofa.substack.com"
SAF, TER, BUR, INK = "#F2A93B", "#E2603B", "#9E3B2C", "#1E1A17"

def sun(cls="sun"):
    dots = []
    st, C = 18, 120
    for r in range(7):
        for c in range(7):
            d = math.hypot(r - 3, c - 3)
            if d < 1.2:
                continue
            x, y = C + (c - 3) * st, C + (r - 3) * st
            if d < 1.8: col, rad = SAF, 5
            elif d < 2.6: col, rad = TER, 4.2
            elif d < 3.3: col, rad = BUR, 3.4
            else: col, rad = "currentColor", 2.6
            op = ' fill-opacity=".18"' if col == "currentColor" else ""
            dots.append(f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{col}"{op} style="--d:{d:.2f}"/>')
    return (f'<svg class="{cls}" viewBox="0 0 240 240" aria-hidden="true">'
            f'<path class="br" d="M58 40H38V200H58M182 40H202V200H182" fill="none" stroke="currentColor" stroke-width="10"/>'
            + "".join(dots) + f'<circle class="core" cx="120" cy="120" r="15" fill="{TER}"/></svg>')

HEAD = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{{title}}</title><meta name="description" content="{{desc}}">
<meta property="og:title" content="{{title}}"><meta property="og:description" content="{{desc}}"><meta property="og:image" content="{BASE}/assets/og.png"><meta property="og:type" content="website">
<meta name="theme-color" content="#F6EEE3"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<meta name="claude:search" content="Home page of Masfoofa (مصفوفة), a project spreading structural bioinformatics and omics knowledge and raising bioinformatics research in Iraq. Warm cream page with a logo of a sun glowing through a matrix of dots inside square brackets, a hand-drawn Kufic wordmark, links to the weekly newsletter, the free training path and student projects, and a newsletter sign-up.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Noto+Kufi+Arabic:wght@400;600&family=Noto+Naskh+Arabic:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css"><script>document.documentElement.classList.add("js")</script></head><body>
@@FILTERS@@
<header class="top"><a class="brand" href="./" aria-label="Masfoofa home"><img src="assets/wordmark.svg" alt="مصفوفة" width="150" height="40"><span class="latin">Masfoofa</span></a>
<a class="pill" href="#subscribe">Get the newsletter</a></header>
"""
FOOT = """<footer class="foot"><span lang="ar">مصفوفة</span> · Masfoofa<span class="sep"></span>For research and education only. Not medical advice.<span class="sep"></span>Code MIT · Content CC BY 4.0</footer>
<script>(function(){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target)}})},{threshold:.35});document.querySelectorAll(".doodle").forEach(function(d){io.observe(d)})})()</script></body></html>"""

INDEX = HEAD.replace("@@FILTERS@@", FILTERS).format(title="Masfoofa · مصفوفة — Life, written in matrices",
                    desc="Masfoofa (مصفوفة): structural bioinformatics and omics, explained clearly, with code you can rerun. A weekly newsletter, a free training path and open student projects, from Iraq.") + f"""
<main>
<section class="hero">
  <div class="words">
    <p class="kicker">Bioinformatics, from Iraq <span lang="ar">· المعلوماتية الحيوية، من العراق</span></p>
    <h1>Life, written in <em>matrices.</em></h1>
    <p class="ar" lang="ar" dir="rtl">الحياة، مكتوبة في مصفوفات.</p>
  </div>
  {sun("sun hero-sun")}
</section>

<section class="why">
  <div class="why-art">{matrix()}{cell()}</div>
  <p class="big">Every protein structure is a matrix. So is every gene-expression table. <span>We teach how to read them, with code you can rerun, so more people in Iraq can do real research with real data.</span></p>
  <p class="ar" lang="ar" dir="rtl">كل بنية بروتين مصفوفة، وكل جدول تعبير جيني مصفوفة. نعلّم كيف تُقرأ، بكود يمكنك إعادة تشغيله، حتى يقوم في العراق بحثٌ حقيقي على بيانات حقيقية.</p>
</section>

<section class="list" aria-labelledby="next">
  <h2 id="next">What we do {arrow()}</h2>
  <ol>
    <li><span class="n">01</span>{protein()}<div><h3>The newsletter</h3><p>Every week: what moved in the field, what we built, and one idea explained properly, with the code to rerun it.</p></div><a href="issues/01/">Read Issue 01 →</a></li>
    <li><span class="n">02</span>{laptop()}<div><h3>A free training path</h3><p>Seven stages, from Linux, Python and R to omics, structural bioinformatics and a capstone on real data, with automatic checking at every step. Lessons in Arabic.</p></div><a href="training/">See the path →</a></li>
    <li><span class="n">03</span>{dna()}<div><h3>Open science</h3><p>Small projects done in public, published with their code and data, often with students as authors.</p></div><a href="students/">Student work →</a></li>
  </ol>
</section>

<section class="signup" id="subscribe">
  <div>{kidsun()}<h2>First light, in your inbox.</h2><p>Free. Every week. No spam, unsubscribe any time.</p></div>
  <div class="embed"><iframe src="{SUB}/embed" title="Subscribe to Masfoofa" loading="lazy" frameborder="0" scrolling="no"></iframe>
<p class="alt">Trouble with the box? Subscribe on <a href="{SUB}/subscribe" target="_blank" rel="noopener">Substack</a>.</p></div>
</section>
</main>
""" + FOOT

E404 = HEAD.replace("@@FILTERS@@", FILTERS).format(title="Page not found · Masfoofa", desc="This page does not exist.") + f"""
<main><section class="hero"><div class="words"><p class="kicker">404</p><h1>This page is still in the dark.</h1><p><a href="./">Back to the light →</a></p></div>{sun("sun hero-sun")}</section></main>
""" + FOOT

open("index.html", "w").write(INDEX)
open("404.html", "w").write(E404)
open("sitemap.xml", "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{BASE}/</loc></url><url><loc>{BASE}/training/</loc></url><url><loc>{BASE}/training/try/</loc></url><url><loc>{BASE}/issues/01/</loc></url><url><loc>{BASE}/issues/</loc></url><url><loc>{BASE}/glossary/</loc></url><url><loc>{BASE}/protein/</loc></url><url><loc>{BASE}/students/</loc></url><url><loc>{BASE}/tools/</loc></url><url><loc>{BASE}/tools/report-card/</loc></url><url><loc>{BASE}/tools/gromacs-errors/</loc></url><url><loc>{BASE}/atlas/</loc></url></urlset>\n')
open("robots.txt", "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
print("built")

from shell import retrofit
retrofit("index.html", "", None, ("#subscribe", "Get the newsletter"))
