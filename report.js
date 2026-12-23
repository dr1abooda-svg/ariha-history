/* Local report only. Files are never uploaded. */
(function(root){
 "use strict";
 function parse(text,ack=false,version="3.2"){
  const rows=[];let row=[],col="",quoted=false;
  for(let i=0;i<text.length;i++){const c=text[i];if(quoted){if(c==='"'&&text[i+1]==='"'){col+='"';i++}else if(c==='"')quoted=false;else col+=c}else if(c==='"'&&col==="")quoted=true;else if(c===','){row.push(col);col=""}else if(c==='\n'){row.push(col.replace(/\r$/,""));rows.push(row);row=[];col=""}else col+=c}
  if(quoted)throw Error("ملف CSV غير صالح: علامات اقتباس غير مغلقة.");if(col||row.length)rows.push([...row,col.replace(/\r$/,"")]);
  const n=s=>s.trim().replace(/^\uFEFF/,"").toLowerCase().replace(/[_-]/g," ");
  const required=["gap id","result state","event count"];
  const h=rows.findIndex(r=>required.every(k=>r.map(n).includes(k)));
  if(h<0)throw Error("الأعمدة المطلوبة: Gap ID, Result state, Event count.");
  const head=rows[h].map(n),[gi,si,ci]=required.map(k=>head.indexOf(k)),ei=head.indexOf("event name"),vi=head.indexOf("index version"),scope=head.indexOf("search scope");
  if((ei<0||vi<0)&&!ack)throw Error("الملف لا يثبت الحدث والإصدار. أعد تصديره أو أقر بالتصفية اليدوية.");
  const data=new Map(),seen=new Set(),rejected={excluded:0,invalid:0,duplicate:0,summary:0};let usable=0;
  for(const r of rows.slice(h+1)){
   if(r.every(c=>!c.trim()))continue;
   const id=r[gi]?.trim(),state=r[si]?.trim(),raw=r[ci]?.trim(),value=Number(raw?.replaceAll(",",""));
   if(!id||/^total|^grand total|^الإجمالي/i.test(id)){rejected.summary++;continue}
   if((ei>=0&&r[ei]?.trim()!=="ariha_search")||(vi>=0&&r[vi]?.trim()!==version)){rejected.excluded++;continue}
   if(!/^(G(?:0[1-9]|1[0-6])|unmapped)$/.test(id)||!["has_results","no_results"].includes(state)||!raw||!/^\d+(?:,\d{3})*$/.test(raw)||!Number.isSafeInteger(value)||value<0){rejected.invalid++;continue}
   const key=[id,state,scope>=0?r[scope]?.trim():""].join("|");
   if(seen.has(key)){rejected.duplicate++;continue}seen.add(key);
   usable++;const v=data.get(id)||{total:0,zero:0};v.total+=value;if(state==="no_results")v.zero+=value;data.set(id,v);
  }
  if(!usable)throw Error("لا توجد صفوف بحث صالحة لهذا الإصدار.");
  return {data,total:[...data.values()].reduce((s,v)=>s+v.total,0),zero:[...data.values()].reduce((s,v)=>s+v.zero,0),rejected,usable};
 }
 function merge(current,previous){
  return [...new Set([...current.data.keys(),...(previous?[...previous.data.keys()]:[])])].map(id=>{
   const a=current.data.get(id),b=previous?.data.get(id);
   return {id,current:a??null,previous:b??null,delta:a&&b?a.total-b.total:null}
  }).sort((a,b)=>(b.current?.zero??-1)-(a.current?.zero??-1)||(b.current?.total??-1)-(a.current?.total??-1))
 }
 if(typeof module==="object"){module.exports={parse,merge};return}
 const $=id=>document.getElementById(id),num=x=>x==null?"غير مرصود":x.toLocaleString("en-US"),pct=x=>x?.total?(x.zero/x.total*100).toFixed(1)+"%":"—";
 let generation=0;
 $("runReport").addEventListener("click",async()=>{
  const run=++generation,result=$("reportResult"),status=$("reportStatus");result.replaceChildren();status.textContent="";
  try{
   let a=$("currentFile").files[0],b=$("previousFile").files[0],ack=$("ack").checked;
   if(!a)throw Error("اختر ملف الفترة الحالية.");if(a.size>3000000||b?.size>3000000)throw Error("الحد الأقصى 3 ميغابايت للملف.");
   if(b&&!ack)throw Error("أقر بأن الفترتين متساويتان ومفلترتان قبل المقارنة.");
   const version=$("reportVersion").value;const current=parse(await a.text(),ack,version),previous=b?parse(await b.text(),ack,version):null;if(run!==generation)return;
   const summary=document.createElement("p");summary.textContent="عمليات البحث: "+num(current.total)+" · دون نتائج: "+num(current.zero)+" ("+pct(current)+")"+(previous?" · الفترة السابقة: "+num(previous.total):"");result.append(summary);
   const wrap=document.createElement("div");wrap.className="table-wrap";wrap.tabIndex=0;wrap.setAttribute("role","region");wrap.setAttribute("aria-label","جدول الاهتمامات");const table=document.createElement("table");table.innerHTML="<caption>الأولوية الأولية بحسب عمليات البحث دون نتيجة؛ تحتاج مراجعة السبب</caption><thead><tr><th>الفجوة</th><th>الحالي</th><th>دون نتائج</th><th>النسبة</th><th>السابق</th><th>التغير</th></tr></thead><tbody></tbody>";
   for(const r of merge(current,previous)){const tr=document.createElement("tr");for(const [i,v] of [r.id,num(r.current?.total),num(r.current?.zero),pct(r.current),num(r.previous?.total),num(r.delta)].entries()){const td=document.createElement("td");if(i===0&&r.id!=="unmapped"){const a=document.createElement("a");a.href="research.html#"+r.id;a.textContent=r.id;td.append(a)}else td.textContent=v;tr.append(td)}table.tBodies[0].append(tr)}
   wrap.append(table);result.append(wrap);
   const msg=(x,label)=>label+": "+x.usable+" صف صالح، "+x.rejected.excluded+" خارج التصفية، "+x.rejected.invalid+" غير صالح، "+x.rejected.duplicate+" مكرر مستبعد، "+x.rejected.summary+" إجمالي/بلا معرّف مستبعد.";
   status.textContent=msg(current,"الحالي")+(previous?" "+msg(previous,"السابق"):"")+" غياب صف لا يعني صفرًا. تحقق من الصفوف المستبعدة قبل اعتماد التقرير.";
  }catch(e){if(run===generation)status.textContent=e.message}
 });
})(globalThis);
