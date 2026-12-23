"use strict";
const typeFor=s=>sourceTypes.find(t=>t.id===sourceMetadata[s.id]?.[0]);
const metaFor=s=>sourceMetadata[s.id]||["reference","indirect","غير محدد"];
const sourceTitles={S01:"دفتر 397 · الجزء الأول",S02:"دفتر 1040",S03:"دفتر 397 · المصوّر",S04:"فهارس لواء حلب",S05:"مدونة محمد أحمد لاطة",S06:"دفتر العوارض 1616",S07:"دفتر العوارض MAD 678",S08:"فهرس الطابو",S09:"بغية الطلب",S10:"معجم البلدان",S11:"كتب التراجم",S12:"جمهرة الأنساب",S13:"أطروحة تشاكار",S14:"ملخصات المحاكم",S15:"وصف سجلات حلب",S16:"دراسة النفوس",S17:"نهر الذهب",S18:"إحصاءات منقولة",S19:"بوابة الأرشيف",S20:"الأسر الشهيرة في ريحا",S21:"الموسوعة العربية",S22:"سالنامات حلب",S23:"كتاب تشاكار (2003)",S24:"دليل بيدكر (1906)"};
const getSourceCount=t=>sources.filter(s=>metaFor(s)[0]===t).length;
$("archiveTotal").textContent=archives.length;
$("nameTotal").textContent=candidates.length;
$("claimTotal").textContent=claims.length;
$("familyTotal").textContent=families.length;
$("sourceCategories").innerHTML=sourceTypes.map(t=>{const ss=sources.filter(s=>metaFor(s)[0]===t.id);return '<button class="source-category" data-category="'+t.id+'" title="'+esc(t.desc)+'"><span class="category-top"><span class="category-icon" aria-hidden="true">'+t.icon+'</span><span class="category-number">'+ss.length+'</span></span><b>'+esc(t.label)+'</b><span class="category-examples">'+esc(ss.slice(0,3).map(s=>sourceTitles[s.id]).join(' · '))+(ss.length>3?'…':'')+'</span><span class="category-action">تصفّح النوع ←</span></button>'}).join('');
$("accessSummary").innerHTML=Object.entries(accessLabels).map(([k,v])=>'<button class="access-pill '+k+'" data-access="'+k+'">'+esc(v)+' · '+sources.filter(s=>metaFor(s)[1]===k).length+'</button>').join('');
$("sourceType").innerHTML+=sourceTypes.map(t=>'<option value="'+t.id+'">'+esc(t.label)+' ('+getSourceCount(t.id)+')</option>').join('');
$("sourceAccess").innerHTML+=Object.entries(accessLabels).map(([k,v])=>'<option value="'+k+'">'+esc(v)+'</option>').join('');
let filteredSources=[];
function renderSources(){
 const q=$("sourceSearch").value,t=$("sourceType").value,a=$("sourceAccess").value;
 filteredSources=sources.filter(s=>{const m=metaFor(s);return match(q,[...Object.values(s),sourceTitles[s.id],typeFor(s)?.label,m[2],accessLabels[m[1]]].join(" "))&&(!t||m[0]===t)&&(!a||m[1]===a)});
 $("sourceCount").textContent=filteredSources.length+" من "+sources.length+" مرجعًا وقناة وصول";
 $("sourceGrid").innerHTML=sourceTypes.map(type=>{const list=filteredSources.filter(s=>metaFor(s)[0]===type.id);if(!list.length)return "";return '<section class="source-group"><h3 class="group-title"><span aria-hidden="true">'+type.icon+'</span>'+esc(type.label)+' <small>('+list.length+')</small></h3><div class="sources">'+list.map(s=>{
 const m=metaFor(s), related=claims.filter(c=>c[6].split(" ").includes(s.id)).length;
 const linkLabel=m[1]==="indirect"?"فتح الإحالة الثانوية ↗":m[1]==="restricted"?(s.id==="S02"||s.id==="S19"?"فتح بوابة الأرشيف ↗":s.id==="S03"?"محاولة فتح النسخة ↗":"فتح الفهرس / الوصف ↗"):"فتح المصدر ↗";
 return '<article class="source" id="'+s.id+'"><div class="source-top"><span>'+esc(s.id)+' · '+esc(s.kind)+'</span><span class="access-tag '+m[1]+'">'+esc(accessLabels[m[1]])+'</span></div><h3>'+esc(s.title)+'</h3><p>'+esc(s.detail)+'</p><div class="source-meta"><b>المتاح فعليًا:</b> '+esc(m[2])+'<br><b>حالة الوصول:</b> '+esc(s.access)+'</div><div class="source-links"><a href="'+esc(s.url)+'" target="_blank" rel="noopener">'+linkLabel+'</a>'+(s.direct?'<a href="'+esc(s.direct)+'" target="_blank" rel="noopener">موضع أو رابط إضافي ↗</a>':'')+'</div><div class="source-linked">'+(related?related+' معلومات مرتبطة':'دليل وصول / مرجع سياقي')+'</div></article>'}).join("")+'</div></section>'}).join("")||'<div class="panel empty">لا توجد مراجع مطابقة. جرّب تعديل البحث أو مسح الفلاتر.</div>';
}
function resetSources(){["sourceSearch","sourceType","sourceAccess"].forEach(id=>$(id).value="");renderSources()}
["sourceSearch","sourceType","sourceAccess"].forEach(id=>$(id).addEventListener("input",renderSources));
$("clearSources").addEventListener("click",resetSources);
$("allSourcesHome").addEventListener("click",resetSources);
function jump(id){const e=$(id);if(e){location.hash=id;e.scrollIntoView({block:"start",behavior:"smooth"})}}
$("sourceCategories").addEventListener("click",e=>{const b=e.target.closest("[data-category]");if(!b)return;resetSources();$("sourceType").value=b.dataset.category;renderSources();jump("sources")});
$("accessSummary").addEventListener("click",e=>{const b=e.target.closest("[data-access]");if(!b)return;resetSources();$("sourceAccess").value=b.dataset.access;renderSources();jump("sources")});
document.addEventListener("click",e=>{const a=e.target.closest('a[href^="#S"]');if(a&&/^#S\d+$/.test(a.getAttribute("href"))&&!$(a.hash.slice(1)))resetSources()});
renderSources();
$("downloadSources").addEventListener("click",()=>csv("ariha-source-catalog.csv",["المرجع","العنوان","النوع","حالة الوصول","المتاح فعليًا","تفاصيل","الرابط"],filteredSources.map(s=>[s.id,s.title,typeFor(s).label,accessLabels[metaFor(s)[1]],metaFor(s)[2],s.detail,s.url])));
let visibleFamilies=[];
function renderFamilies(){const q=$("familySearch").value;visibleFamilies=families.filter(f=>match(q,f.join(" ")));$("familyCount").textContent=visibleFamilies.length+" من "+families.length+" أسر وردت في فصل الغزي";$("familyGrid").innerHTML=visibleFamilies.map(f=>'<article class="family-card" id="family'+families.indexOf(f)+'"><div class="claim-head"><span>نهر الذهب · ص '+esc(f[4])+'</span>'+badge("verified")+'</div><h3>'+esc(f[0])+'</h3><p><b>أسماء أخرى:</b> '+esc(f[1])+'</p><p><b>أعلام مذكورون:</b> '+esc(f[2])+'</p><p>'+esc(f[3])+'</p><div>'+ref("S20")+'</div></article>').join("")||'<div class="panel empty">لا توجد أسر مطابقة في هذا المصدر؛ لا يعني ذلك غيابها من تاريخ المدينة.</div>'}
$("familySearch").addEventListener("input",renderFamilies);renderFamilies();
$("downloadFamilies").addEventListener("click",()=>csv("ariha-families-al-ghazzi.csv",["الأسرة","تسميات أخرى","أعلام","ملاحظة","الصفحة","المصدر"],visibleFamilies.map(f=>[...f,"S20"])));
const globalForm=$("globalForm");
let globalResults=[];
function searchAll(q){
 const groups=[
 ["مصدر","sources",sources.filter(s=>match(q,Object.values(s).join(" ")+" "+sourceTitles[s.id])).map(s=>[s.title,s.detail,s.id])],
 ["دفتر","archives",archives.filter(a=>match(q,a.join(" "))).map(a=>[a[2]+" · "+a[0],a[4],a[2]])],
 ["معلومة","claims",claims.filter(c=>match(q,c.join(" "))).map(c=>[c[3],levels[c[5]][0]+" · "+c[2],c[0]])],
 ["أسرة","families",families.filter(f=>match(q,f.join(" "))).map(f=>[f[0],f[1]+" · "+f[2],"family"+families.indexOf(f)])],
 ["اسم موثق بالإحالة","people",people.filter(p=>match(q,p.join(" "))).map(p=>[p[0],p[1]+" · "+levels[p[4]][0],p[0]])],
 ["قراءة اسمية غير محققة","people",candidates.filter(n=>match(q,[n.name,n.father,n.name+" بن "+n.father].join(" "))).map(n=>[n.name+" بن "+n.father,n.quarter+" · "+n.status,n.name+" بن "+n.father])]
 ];
 const count=groups.reduce((n,g)=>n+g[2].length,0);
 $("globalCount").textContent=count+" نتيجة في المنصة · تُعرض أول 5 نتائج من كل نوع";
 $("searchResults").hidden=false;globalResults=[];
 $("globalResults").innerHTML=groups.filter(g=>g[2].length).map(g=>'<section class="result-group"><h3>'+esc(g[0])+' ('+g[2].length+')</h3>'+g[2].slice(0,5).map(r=>{let index=globalResults.push([g[0],g[1],r[2]])-1;return '<article class="result-card"><strong>'+esc(r[0])+'</strong><p>'+esc(r[1])+'</p><button class="filter-btn" data-result="'+index+'">عرض النتيجة ←</button></article>'}).join("")+'</section>').join("")||'<div class="panel empty">لا توجد نتائج. جرّب اسمًا أقصر أو رقم الدفتر.</div>';
 jump("searchResults");
}
globalForm.addEventListener("submit",e=>{e.preventDefault();let q=$("globalSearch").value.trim();if(q)searchAll(q)});
$("closeSearch").addEventListener("click",()=>{$("searchResults").hidden=true;$("globalSearch").focus()});
$("globalResults").addEventListener("click",e=>{const b=e.target.closest("[data-result]");if(!b)return;const [kind,section,key]=globalResults[Number(b.dataset.result)];
 if(kind==="مصدر"){resetSources();jump(key)}else if(kind==="معلومة"){$("claimSearch").value="";$("claimCat").value="";$("claimStatus").value="";renderClaims();jump(key)}else if(kind==="أسرة"){$("familySearch").value="";renderFamilies();jump(key)}else if(kind==="دفتر"){$("archiveSearch").value=key;$("archiveStatus").value="";renderArchives();jump(section)}else if(kind==="قراءة اسمية غير محققة"){$("nameSearch").value=key;$("quarterFilter").value="";$("nameStatus").value="";renderNames(true);jump(section)}else jump(section);
});
$("navToggle").addEventListener("click",()=>{const open=$("mainNav").classList.toggle("open");$("navToggle").setAttribute("aria-expanded",String(open))});
$("mainNav").addEventListener("click",()=>{$("mainNav").classList.remove("open");$("navToggle").setAttribute("aria-expanded","false")});
