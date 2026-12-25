"use strict";
(()=>{
 const A=window.ARIHA, D=A.data, {normalize,match,filteredSearch}=window.ArihaSearch;
 const $=id=>document.getElementById(id), esc=v=>String(v??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
 const page=document.body.dataset.page;
 const signal=(event,detail)=>document.dispatchEvent(new CustomEvent("ariha:"+event,{detail}));
 const lookup=id=>D.sources.find(s=>s.id===id);
 const ref=id=>'<a class="ref" href="sources.html#'+esc(id)+'">'+esc(id)+'</a>';
 const cf=(name,value)=>{const x=$(name);if(x)x.value=value;};
 const anchor=()=>{try{return decodeURIComponent(location.hash.slice(1))}catch{return ""}};
 // Preserve published fragment URLs. Use replace to avoid an extra history entry.
 const oldSections={study:"td1040.html",archives:"archives.html",people:"names.html#people",families:"families.html",economy:"td397.html#economy",claims:"claims.html",sources:"sources.html",research:"research.html",method:"method.html"};
 function routeLegacy(){
   const h=anchor();if(page==="index.html"){
    let dest=oldSections[h];if(/^S\d{2,}$/.test(h))dest="sources.html#"+h;
    if(/^C\d{2,}$/.test(h))dest="claims.html#"+h;
    if(/^G\d{2}$/.test(h))dest="research.html#"+h;
    if(/^family\d+$/.test(h))dest="families.html#"+h;
    if(/^N\d{3}$/.test(h))dest="names.html#"+h;
    if(dest){location.replace(dest);return true}
   }return false
 }
 if(routeLegacy())return;
 window.addEventListener("hashchange",routeLegacy);
 function csv(name,headers,rows){
   const safe=x=>{let s=String(x??"");if(/^[\s]*[=+@-]/.test(s)||/^[\t\r\n]/.test(s))s="'"+s;return '"'+s.replaceAll('"','""')+'"'};
   const blob=new Blob(["\uFEFF"+[headers,...rows].map(r=>r.map(safe).join(",")).join("\r\n")],{type:"text/csv;charset=utf-8"});
   const url=URL.createObjectURL(blob),a=document.createElement("a");a.href=url;a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),2500)
 }
 function announce(s){const a=$("actionStatus");if(a){a.textContent=s;a.classList.remove("sr");a.classList.add("status");a.style.position="fixed";a.style.bottom="12px";a.style.left="12px";a.style.zIndex="5";a.style.background="#fff";a.style.padding="8px 12px";setTimeout(()=>a.classList.add("sr"),2600)}}
 async function copy(text){try{await navigator.clipboard.writeText(text);announce("تم نسخ النص")}catch{const x=document.createElement("textarea");x.value=text;document.body.append(x);x.select();let ok=false;try{ok=document.execCommand("copy")}catch{};x.remove();announce(ok?"تم نسخ النص":"تعذر النسخ التلقائي؛ يمكنك تحديد النص ونسخه.")}}
 document.addEventListener("click",e=>{let x=e.target.closest("[data-copy], [data-copy-target]");if(x)copy(x.dataset.copy??$(x.dataset.copyTarget)?.textContent??"")});
 const labels={memory:"الذاكرة المصوّرة والشفوية",witnesses:'مقارنة الشواهد',relationships:"العلاقات بين السجلات",articles:"تاريخ أريحا عبر العصور",access:"دليل الوصول إلى الوثائق",latepeople:"الأسماء في السجلات المتأخرة",laterecords:"السجلات المتأخرة",evidence:"الوثائق والخرائط",settlements:"قيود القرى والمزارع",sources:"المصادر",archives:"الدفاتر",claims:"المعلومات",families:"الأسر",gaps:"الفجوات والتساؤلات",people:"أعلام في الإحالات",names:"القراءات الاسمية",places:"المواضع الجغرافية",timeline:"الخط الزمني"};
 const global=$("globalForm");
 if(global){
   const controls={kind:"searchKind",era:"searchEra",place:"searchPlace",level:"searchLevel"};
   const filterState=()=>Object.fromEntries(Object.entries(controls).map(([key,id])=>[key,$(id).value]));
   const clearFilters=()=>Object.values(controls).forEach(id=>cf(id,""));
   let activeQuery="",opened=false;
   function resultGroup(title,list,mode){
     const box=document.createElement("section");box.className="result-group";const heading=document.createElement("h3");heading.textContent=title+" ("+list.length+")";box.append(heading);
     const listBox=document.createElement("div");box.append(listBox);let limit=0,button;
     function more(){const start=limit;limit=Math.min(list.length,limit+20);for(let i=start;i<limit;i++){let r=list[i],a=document.createElement("a");a.className="result-link";a.href=r.href;a.dataset.result=r.kind;a.dataset.mode=mode;a.dataset.rank=String(i+1);a.dataset.id=r.id;const b=document.createElement("strong");b.textContent=r.title;const s=document.createElement("span");s.textContent=r.id+" · "+r.desc;a.append(b,s);listBox.append(a)}if(limit===list.length)button.hidden=true;else button.textContent="عرض "+Math.min(20,list.length-limit)+" أخرى ("+limit+" من "+list.length+")"}
     button=document.createElement("button");button.type="button";button.addEventListener("click",more);box.append(button);more();$("searchGroups").append(box)
   }
   function renderGlobal(q,record=true,scroll=true){
    q=q.trim();const filters=filterState();
    if(!normalize(q)&&!Object.values(filters).some(Boolean)){$("searchResults").hidden=true;return}
    activeQuery=q;opened=false;
    const {exact,suggestions}=filteredSearch(q,A.index,filters);
    $("searchResults").hidden=false;
    $("searchCount").textContent=exact.length+" نتيجة مطابقة"+(suggestions.length?"، مع اقتراحات منفصلة":"");
    const by=new Map();for(const r of exact){if(!by.has(r.kind))by.set(r.kind,[]);by.get(r.kind).push(r)}
    $("searchGroups").replaceChildren();
    for(const [kind,list] of by)resultGroup(labels[kind],list,"match");
    if(suggestions.length)resultGroup("اقتراحات تحتوي كلمات البحث",suggestions,"suggestion");
    if(!exact.length&&!suggestions.length){
     $("searchGroups").innerHTML='<div class="empty"><p>لا توجد مطابقة. جرّب إزالة المرشّحات أو ابحث بكلمة أقصر أو برقم السجل.</p><button type="button" id="emptyClear">مسح المرشّحات</button> <a class="button" href="research.html">تصفح الفجوات</a></div>';
     $("emptyClear").addEventListener("click",()=>{clearFilters();renderGlobal($("globalQ").value,false);$("globalQ").focus()});
    }
    if(record&&q)signal("search",{q,scope:"global",count:exact.length});
    if(scroll)$("searchResults").scrollIntoView({block:"start"});
   }
   global.addEventListener("submit",e=>{e.preventDefault();renderGlobal($("globalQ").value)});
   Object.values(controls).forEach(id=>$(id).addEventListener("change",()=>renderGlobal($("globalQ").value,false,false)));
   $("clearSearchFilters").addEventListener("click",()=>{clearFilters();renderGlobal($("globalQ").value,false,false)});
   document.querySelectorAll("[data-query]").forEach(el=>el.addEventListener("click",()=>{cf("globalQ",el.dataset.query);renderGlobal(el.dataset.query)}));
   $("closeSearch").addEventListener("click",()=>{$("searchResults").hidden=true;activeQuery="";cf("globalQ","");clearFilters();try{sessionStorage.removeItem("ariha-return")}catch{};$("globalQ").focus()});
   $("searchGroups").addEventListener("click",e=>{const a=e.target.closest("[data-result]");if(!a)return;
     if(!opened&&a.dataset.mode==="match"){opened=true;signal("result",{scope:"global",kind:a.dataset.result,rank:+a.dataset.rank})}
     // Local tab only, used just for browser Back. No query in URLs.
     try{sessionStorage.setItem("ariha-return",JSON.stringify({q:activeQuery,filters:filterState(),scroll:scrollY,time:Date.now()}))}catch{}
   });
   try{const saved=JSON.parse(sessionStorage.getItem("ariha-return")||"null");if(saved&&Date.now()-saved.time<1800000&&(performance.getEntriesByType("navigation")[0]?.type==="back_forward"||anchor()==="search")){
    cf("globalQ",saved.q);for(const [key,id] of Object.entries(controls))cf(id,saved.filters?.[key]||"");
    $("searchOptions").open=Object.values(filterState()).some(Boolean);renderGlobal(saved.q,false,false);
    requestAnimationFrame(()=>scrollTo(0,saved.scroll));sessionStorage.removeItem("ariha-return")
   }}catch{}
 }
 if(!global&&page!=="operator.html"){
  try{if(sessionStorage.getItem("ariha-return")){const a=document.createElement("a");a.className="button return";a.href="index.html#search";a.textContent="العودة إلى البحث السابق";$("main").prepend(a)}}catch{}
 }
 // Catalogues: all records present in static HTML except the high-volume names view.
 const ff=$("filterForm");
 if(ff){
  const scope=ff.dataset.scope, entries=[...document.querySelectorAll("[data-entry]")], filters=[...ff.querySelectorAll("select")], q=$("filterQ");
  let shown=[], namePage=0, printMode=false;
  const fatherCode=n=>n.fatherState.includes("مختلف")?"disputed":n.fatherState==="غير مقروء"?"unknown":"tentative";
  function filteredNames(){
    const a=$("filterQuarter").value,b=$("filterFather").value;
    return D.candidates.filter(n=>match(q.value,[n.key,n.name,n.father,n.name+" بن "+n.father,n.alternativeFather,n.quarter].join(" "))&&(!a||a===n.quarter)&&(!b||b===fatherCode(n)))
  }
  function field(s){return '<span class="field-state '+(s.includes("مختلف")?"disputed":"")+'">'+esc(s)+'</span>'}
  function namesRender(){
    const size=25,pages=Math.max(1,Math.ceil(shown.length/size));namePage=Math.max(0,Math.min(namePage,pages-1));
    const view=printMode?shown:shown.slice(namePage*size,(namePage+1)*size);
    $("namesResults").innerHTML='<div class="table-wrap" role="region" aria-label="القراءات الاسمية" tabindex="0"><table><caption>'+shown.length+' بندًا مطابقًا · v'+D.version+' · حالة التحقق بجانب كل اسم</caption><thead><tr>'+["البند","الاسم وحالته","الأب وحالته","المحلة","موضع القيد","المصدر / تصحيح"].map(h=>'<th scope="col">'+h+'</th>').join("")+'</tr></thead><tbody>'+view.map(n=>'<tr id="'+n.key+'"><td><a href="#'+n.key+'">'+n.key+'</a><small class="field-state">داخل المحلة '+n.n+'</small></td><td>'+esc(n.name)+field(n.nameState)+'</td><td>'+esc(n.father||"غير مقروء")+field(n.fatherState)+(n.alternativeFather?'<small>في المقتطف: '+esc(n.alternativeFather)+'</small> <a href="updates.html#reading-changes">سبب الاختلاف</a>':"")+'</td><td>'+esc(n.quarter)+'</td><td>'+esc(n.page)+field(n.line ? "السطر "+n.line : "لم يثبت السطر")+'</td><td>'+(n.originalReview ? ref(n.originalReview.source) : ref(n.source))+' <a class="quiet" href="contribute.html#'+n.key+'">تصحيح</a></td></tr>').join("")+'</tbody></table></div>'+(shown.length?"":'<p class="empty">لا توجد نتائج. امسح المرشحات أو جرّب كتابة مختلفة.</p>');
    $("pageInfo").textContent="صفحة "+(namePage+1)+" من "+pages;
    $("prevNames").disabled=namePage===0;$("nextNames").disabled=namePage+1===pages;
  }
  function update(){
    if(scope==="names"){shown=filteredNames();namesRender()}
    else{shown=entries.filter(el=>{const ok=match(q.value,el.dataset.search)&&filters.every(f=>!f.value||el.dataset[f.id.slice(6).toLowerCase()]===f.value);el.hidden=!ok;return ok});
      // Hide empty source groups only when filtering.
      if(scope==="sources")document.querySelectorAll("section[id^='type-']").forEach(s=>s.hidden=![...s.querySelectorAll("[data-entry]")].some(x=>!x.hidden))
    }
    $("filterCount").textContent=shown.length+" نتيجة مطابقة"+(scope==="names"?" · من "+D.candidates.length+" بندًا مرشحًا":"");
    if(!shown.length&&scope!=="names")$("filterCount").textContent+=" — جرّب مسح الفلاتر أو كتابة مختلفة.";
  }
  function reset(){q.value="";filters.forEach(f=>f.value="");namePage=0;update()}
  ff.addEventListener("submit",e=>{e.preventDefault();namePage=0;update();if(normalize(q.value))signal("search",{q:q.value,scope,count:shown.length})});
  // typing previews are local until a deliberate submit
  q.addEventListener("input",()=>{namePage=0;update()});filters.forEach(f=>f.addEventListener("change",()=>{namePage=0;update()}));
  $("resetFilters").addEventListener("click",reset);
  document.querySelectorAll("[data-gap-status]").forEach(a=>a.addEventListener("click",()=>{cf("filterStatus",a.dataset.gapStatus);update()}));
  function route(){
    const h=anchor();
    if(scope==="names"&&/^N\d{3}$/.test(h)){const ix=D.candidates.findIndex(n=>n.key===h);if(ix>=0){reset();namePage=Math.floor(ix/25);namesRender();requestAnimationFrame(()=>$(h)?.scrollIntoView({block:"center"}))}}
    else if(scope==="sources"&&h.startsWith("type-")){cf("filterType",h.slice(5));update()}
    else if(h&&$(h)?.hasAttribute("data-entry")&&$(h).hidden){reset();requestAnimationFrame(()=>$(h)?.scrollIntoView())}
  }
  if(scope==="names"){
   $("prevNames").addEventListener("click",()=>{namePage--;namesRender();$("namesResults").scrollIntoView()});
   $("nextNames").addEventListener("click",()=>{namePage++;namesRender();$("namesResults").scrollIntoView()});
   $("printNames").addEventListener("click",()=>{printMode=true;namesRender();window.print();printMode=false;namesRender()});
   window.addEventListener("beforeprint",()=>{printMode=true;namesRender()});window.addEventListener("afterprint",()=>{printMode=false;namesRender()});
  }
  $("exportFiltered").addEventListener("click",()=>{
    if(scope==="names"){csv("ariha-readings-v3.csv",["المعرف","رقم داخل الحارة","المحلة","الاسم","حالة الاسم","الأب","حالة الأب","البديل","الموضع التقديري","المصدر","الإصدار"],shown.map(n=>[n.key,n.n,n.quarter,n.name,n.nameState,n.father,n.fatherState,n.alternativeFather,n.page,n.source,D.version]));return}
    const ids=new Set(shown.map(x=>x.id));let rows=[],headers=[];
    if(scope==="latepeople"){headers=["المعرف","الاسم","الرسم","الفترة","السجل","الصفة","النطاق","الحدود","المصدر","الموضع","الحالة","النوع","الإصدار"];rows=D.latePeople.filter(x=>ids.has(x.id)).map(x=>[x.id,x.name,x.latin,x.period,x.record,x.role,x.scope,x.note,x.refs,x.locator,D.lateStates[x.state],D.lateKinds[x.kind],D.version])}
    if(scope==="evidence"){headers=["المعرف","النوع","الفترة","العنوان","المصدر","الموضع","الرابط","الحالة","الحدود","الحقوق"];rows=D.evidence.filter(x=>ids.has(x.id)).map(x=>[x.id,D.evidenceCategories[x.category],x.period,x.title,x.refs,x.locator,x.url,D.evidenceStates[x.state],x.limit,x.rights])}
    if(scope==="sources"){headers=["المعرف","العنوان","النوع","الوصول المسجل","التفاصيل","الرابط","الرابط البديل","تاريخ السجل"];rows=D.sources.filter(x=>ids.has(x.id)).map(x=>[x.id,x.title,x.kind,x.access,x.detail,x.url,x.direct,x.statusDate])}
    if(scope==="archives"){headers=["المعرف","ميلادي","هجري","الدفتر","موضع","الحدود","الإسناد","المصادر"];rows=D.archives.filter(x=>ids.has(x.id)).map(x=>[x.id,x.year,x.hijri,x.number,x.page,x.description,D.levels[x.level][0],x.refs])}
    if(scope==="claims"){headers=["المعرف","الموضوع","الفترة","العبارة","الحدود","الدرجة","المصادر"];rows=D.claims.filter(x=>ids.has(x[0])).map(x=>[...x.slice(0,5),D.levels[x[5]][0],x[6]])}
    if(scope==="families"){headers=["المعرف","الأسرة","التسميات","الأعلام","الحدود","الصفحة","المصدر"];rows=D.families.filter(x=>ids.has(x.id)).map(x=>[x.id,x.title,x.aliases,x.people,x.description,x.page,x.refs])}
    if(scope==="gaps"){headers=["المعرف","التساؤل","الحالة","الأولوية","المعروف","المطلوب","سبب القيد","الخطوة","شرط الإغلاق","المراجع","العبارات","المسؤول","المتابعة"];rows=D.gaps.filter(x=>ids.has(x.id)).map(x=>[x.id,x.title,D.gapStatuses[x.status][0],D.gapPriorities[x.priority],x.known,x.missing,x.reason,x.next,x.close,x.refs,x.claims,x.owner,x.followUp])}
    csv("ariha-"+scope+"-v3.csv",headers,rows)
  });
  update();route();window.addEventListener("hashchange",route);
 }
 const table=(headers,rows,caption)=>'<div class="table-wrap" tabindex="0" role="region" aria-label="'+esc(caption)+'"><table><caption>'+esc(caption)+'</caption><thead><tr>'+headers.map(h=>'<th scope="col">'+esc(h)+'</th>').join("")+'</tr></thead><tbody>'+rows.map(r=>'<tr>'+r.map(c=>'<td>'+c+'</td>').join("")+'</tr>').join("")+'</tbody></table></div>';
 if($("compareForm")){
   cf("compareA","td1040");cf("compareB","td397");
   function compare(){
    const a=D.archives.find(x=>x.id===$("compareA").value),b=D.archives.find(x=>x.id===$("compareB").value);if(!a||!b)return;
    const row=(k,fn)=>[k,fn(a),fn(b)];
    $("comparison").innerHTML=table(["الحقل",a.number,b.number],[row("السنة",x=>esc(x.year+" / "+x.hijri)),row("الموضع",x=>esc(x.page)),row("البيان",x=>esc(x.description)),row("الاستناد",x=>esc(D.levels[x.level][0])),row("صورة الأصل",()=>"غير معاينة في الفهرس"),row("الأسماء المحققة في المنصة",()=>"لا قائمة محققة"),row("المراجع",x=>x.refs.split(" ").map(ref).join(" ")),row("سؤال التحقق",x=>'<a href="research.html#'+esc(x.gap)+'">'+esc(x.gap)+'</a>')],"مقارنة وصفية للسجلين")+((a.id===b.id)?'<p class="callout">اختر دفترين مختلفين لمقارنة فترتين.</p>':'<p class="callout">لا يمكن حساب فروق سكانية أو صلة نسب دون قوائم متجانسة وأدلة مستقلة.</p>')
   }
   $("compareForm").addEventListener("submit",e=>{e.preventDefault();compare();signal("compare",{})});compare()
 }
 if($("releaseA")){
   cf("releaseA",D.releases.at(-2).version);cf("releaseB",D.releases.at(-1).version);
   function compareReleases(){
    const a=D.releases.find(x=>x.version===$("releaseA").value),b=D.releases.find(x=>x.version===$("releaseB").value);
    const labels={articles:"تاريخ أريحا عبر العصور",access:"دليل الوصول إلى الوثائق",sources:"بطاقات المراجع",claims:"العبارات",archives:"الدفاتر",names:"البنود الترجيحية",families:"الأسر",gaps:"الفجوات المسجلة",verifiedNames:"أسماء محققة من الأصل",disputedFields:"حقول أب مختلفة مسجلة",places:"المواضع في الأطلس",mappedPlaces:"النقاط ذات إحداثيات مرجعية",timelineEvents:"سجلات الخط الزمني",evidenceRecords:"مواد المكتبة",villageRecords:"قيود القرى",farmRecords:"قيود المزارع",latePeople:"مواضع ذكر أسماء متأخرة",lateRecords:"بطاقات سجلات متأخرة",lateStats:"مؤشرات سكانية وصفية"};
    $("releaseComparison").innerHTML=table(["المؤشر",a.version,b.version,"التغير"],Object.entries(labels).map(([k,label])=>{const x=a[k],y=b[k];return [label,esc(x??"لم يُقَس"),esc(y??"لم يُقَس"),x==null||y==null?"غير قابل للمقارنة":y-x===0?"دون تغير":(y-x>0?"+":"")+(y-x)]}),"المقارنة بين إصدارات منشورة");
   }
   $("releaseA").addEventListener("change",compareReleases);$("releaseB").addEventListener("change",compareReleases);compareReleases()
 }
 $("contribution")?.addEventListener("submit",e=>{e.preventDefault();$("draftText").textContent="## تصحيح مقترح\nالمادة: "+$("contributionId").value+"\nالنوع: "+$("contributionType").value+"\nالإصدار: "+D.version+"\n\n"+$("contributionText").value+"\n\nالمصدر وشروطه: "+$("contributionSource").value;$("draft").hidden=false;$("draft").scrollIntoView()});
 if($("contributionId")&&anchor())cf("contributionId",anchor().slice(0,70));
})();
