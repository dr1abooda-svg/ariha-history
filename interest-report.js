/* Imported GA4 aggregate reports stay in this browser. No persistence or transmission. */
(() => {
 "use strict";
 const by=id=>document.getElementById(id), cur=by("interestCurrent"), prev=by("interestPrevious");
 if(!cur||!prev)return;
 const valid=new Set(["unmapped",...gaps.map(g=>g.id)]);
 function parse(text){
   const rows=[];let row=[],col="",quoted=false;
   for(let i=0;i<text.length;i++){const c=text[i];if(quoted){if(c==='"'&&text[i+1]==='"'){col+='"';i++;}else if(c==='"')quoted=false;else col+=c;}
     else if(c==='"')quoted=true;else if(c===','){row.push(col);col="";}else if(c==='\n'){row.push(col.replace(/\r$/,""));rows.push(row);row=[];col="";}else col+=c;}
   if(quoted)throw Error("ملف CSV غير صالح.");if(col||row.length)rows.push([...row,col]);
   const norm=s=>s.trim().replace(/^\uFEFF/,"").toLowerCase().replace(/[_-]/g," ");
   const header=rows.findIndex(r=>{const a=r.map(norm);return a.includes("gap id")&&a.includes("result state")&&a.includes("event count")});
   if(header<0)throw Error("الأعمدة المطلوبة: Gap ID, Result state, Event count (الإنجليزية).");
   const keys=rows[header].map(norm),gi=keys.indexOf("gap id"),si=keys.indexOf("result state"),ci=keys.indexOf("event count");
   const data=new Map();let total=0,zero=0,usable=0;
   for(const r of rows.slice(header+1)){const g=r[gi]?.trim(),s=r[si]?.trim(),n=Number((r[ci]||"").trim().replace(/,/g,""));
     if(!valid.has(g)||!["no_results","has_results"].includes(s)||!(r[ci]||"").trim()||!Number.isSafeInteger(n)||n<0)continue;
     usable++;const a=data.get(g)||{total:0,zero:0};a.total+=n;if(s==="no_results"){a.zero+=n;zero+=n;}total+=n;data.set(g,a);
   }
   if(!usable)throw Error("لا توجد صفوف بحث صالحة؛ تأكد من تصفية الحدث ariha_search.");
   return {data,total,zero};
 }
 const number=n=>n.toLocaleString("en-US"), percent=(z,t)=>t?(100*z/t).toFixed(1)+"%":"—";
 let version=0;
 async function read(){const run=++version;by("interestMetrics").replaceChildren();by("interestRows").replaceChildren();by("interestReportStatus").textContent="";if(!cur.files[0])return;
   try{if(cur.files[0].size>3000000||(prev.files[0]?.size||0)>3000000)throw Error("الحد الأقصى 3 ميغابايت لكل ملف.");
     const a=parse(await cur.files[0].text()),b=prev.files[0]?parse(await prev.files[0].text()):null;if(run!==version)return;
     const metrics=[["عمليات البحث",number(a.total)],["بحث دون نتائج",number(a.zero)],["نسبة البحث دون نتائج",percent(a.zero,a.total)],["التغير في عمليات البحث",b?(a.total-b.total>0?"+":"")+number(a.total-b.total):"غير مقاس"]];
     for(const [label,val] of metrics){const d=document.createElement("div");const strong=document.createElement("strong");strong.textContent=val;d.append(strong,document.createTextNode(label));by("interestMetrics").append(d);}
     for(const [id,v] of [...a.data.entries()].sort((x,y)=>y[1].zero-x[1].zero||y[1].total-x[1].total)){const g=gaps.find(x=>x.id===id),tr=document.createElement("tr"),old=b?.data.get(id);const values=[id, g?.title||"غير مصنف",number(v.total),number(v.zero),percent(v.zero,v.total),b&&old?number(v.total-old.total):"—"];
       values.forEach((v,i)=>{const td=document.createElement("td");if(i===0&&g){const link=document.createElement("a");link.href="#"+id;link.textContent=id;td.append(link);}else td.textContent=v;tr.append(td)});by("interestRows").append(tr);}
     by("interestReportStatus").textContent="الترتيب حسب البحث دون نتائج ثم الحجم؛ هذه إشارة إلى احتياجات القراء وليست إثباتًا تاريخيًا. القيم غير المرصودة لا تعني انعدام الاهتمام.";
   }catch(e){if(run===version)by("interestReportStatus").textContent=e.message;}
 }
 cur.addEventListener("change",read);prev.addEventListener("change",read);by("interestClear").addEventListener("click",()=>{cur.value="";prev.value="";read()});
})();
