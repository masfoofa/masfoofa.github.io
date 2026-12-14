/* Shared language switch: html[data-l], buttons .lsw button[data-l], remembers choice */
(function(){function set(l){document.documentElement.dataset.l=l;document.querySelectorAll(".lsw button").forEach(function(b){b.setAttribute("aria-pressed",b.dataset.l===l)});try{localStorage.setItem("mf-lang",l)}catch(e){}document.dispatchEvent(new CustomEvent("mf-lang",{detail:l}))}
document.querySelectorAll(".lsw button").forEach(function(b){b.onclick=function(){set(b.dataset.l)}});
var q=new URLSearchParams(location.search).get("lang"),s=null;try{s=localStorage.getItem("mf-lang")}catch(e){}set(q||s||"ar");
window.MF_L=function(en,ar){return'<span class="t-en">'+en+'</span><span class="t-ar" dir="rtl">'+ar+'</span>'};})();
