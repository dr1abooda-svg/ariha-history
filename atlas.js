"use strict";
(()=>{
 const D=window.ARIHA.data,{match}=window.ArihaSearch;
 const $=id=>document.getElementById(id);
 const parts=s=>s?s.split(" ").filter(Boolean):[];
 const el=(tag,text,cls)=>{const n=document.createElement(tag);if(text!=null)n.textContent=text;if(cls)n.className=cls;return n};
 const a=(href,text,cls)=>{const n=el("a",text,cls);n.href=href;return n};
 const btn=(text,fn,cls)=>{const n=el("button",text,cls);n.type="button";n.addEventListener("click",fn);return n};
 const hash=()=>{try{return decodeURIComponent(location.hash.slice(1))}catch{return ""}};
 const signal=(event,detail)=>document.dispatchEvent(new CustomEvent("ariha:"+event,{detail}));
 const refBox=(ids,prefix,map)=>{const box=el("div",null,"refs");for(const id of parts(ids))box.append(a(prefix+id,id+" · "+(map(id)||id),"ref"));return box};
 const places=D.places,rows=D.timeline;
 if($("mapViewport")){
  const vp=$("mapViewport"),grid=$("mapGrid"),markers=$("mapMarkers"),list=$("mapList"),detail=$("mapSelected");
  const home={lat:35.795,lon:36.59,zoom:1},state={...home};let selected=places[0],shown=[];
  const query=$("placeQuery"),kind=$("placeKind");
  // Approximate local equirectangular projection, equal ground scales on both axes.
  const aspect=()=>Math.max(.65,vp.clientWidth/Math.max(1,vp.clientHeight));
  function bounds(){
   const h=.34/state.zoom,w=h*aspect()/Math.cos(state.lat*Math.PI/180);
   return {h,w,north:state.lat+h/2,west:state.lon-w/2};
  }
  const xy=(lat,lon,b)=>({x:(lon-b.west)/b.w*100,y:(b.north-lat)/b.h*100});
  function draw(){
   const b=bounds(),step=state.zoom>2?.02:.05;grid.replaceChildren();markers.replaceChildren();
   for(let lon=Math.ceil(b.west/step)*step;lon<b.west+b.w;lon+=step){const {x}=xy(state.lat,lon,b),line=el("span",null,"grid-long");line.style.left=x+"%";line.append(el("small",lon.toFixed(2)));grid.append(line)}
   for(let lat=Math.ceil((b.north-b.h)/step)*step;lat<b.north;lat+=step){const {y}=xy(lat,state.lon,b),line=el("span",null,"grid-lat");line.style.top=y+"%";line.append(el("small",lat.toFixed(2)));grid.append(line)}
   for(const p of shown.filter(p=>p.lat!=null)){
    const {x,y}=xy(p.lat,p.lon,b);
    if(x<2||x>98||y<3||y>96)continue;
    const m=btn(p.id.slice(1),()=>choose(p,true,false),"pin "+p.kind+(p.id===selected?.id?" active":""));
    m.style.left=x+"%";m.style.top=y+"%";m.title=p.name;m.setAttribute("aria-label",p.name+"، "+D.placeKinds[p.kind]);m.setAttribute("aria-pressed",String(p.id===selected?.id));
    if(p.id===selected?.id||p.id==="L01"||p.id==="L02"||state.zoom>=3)m.append(el("span",p.name,"pin-label"));
    markers.append(m);
   }
   $("mapZoom").textContent="التكبير ×"+state.zoom.toFixed(1);
   $("mapZoomIn").disabled=state.zoom>=4;$("mapZoomOut").disabled=state.zoom<=1;
   const km=b.w*Math.cos(state.lat*Math.PI/180)*111.2;const target=km>25?5:km>10?2:1;
   $("mapScale").style.width=(target/km*100)+"%";$("mapScale").textContent=target+" كم تقريبًا";
   $("mapCenter").disabled=selected?.lat==null;
  }
  function details(){
   detail.replaceChildren();
   if(!selected){detail.append(el("p","لا يوجد موضع مطابق. امسح التصفية."));return}
   const p=selected;
   detail.append(el("h3",p.name),el("span",D.placeKinds[p.kind],"badge "+p.state),el("p",p.period,"muted"),el("p",p.description),el("p",p.coordState,"muted"));
   if(p.lat!=null){
    const coordinate=el("p",p.lat.toFixed(5)+", "+p.lon.toFixed(5),"coordinate");coordinate.dir="ltr";
    const src=a(p.coordURL,"مصدر الإحداثيات ↗","ref");src.target="_blank";src.rel="noopener noreferrer";
    detail.append(coordinate,src);
   }
   detail.append(refBox(p.refs,"sources.html#",id=>D.sources.find(s=>s.id===id)?.title),a("#"+p.id,"عرض بطاقة الموضع الكاملة","button"));
   if(p.lat==null)detail.append(el("p","لا توجد علامة على الخريطة لهذا الموضع.","callout"));
  }
  function renderList(){
   list.replaceChildren();
   for(const p of shown){
    const item=btn(p.id+" · "+p.name,()=>choose(p,true,true),"place-choice"+(p.id===selected?.id?" chosen":""));
    item.setAttribute("aria-pressed",String(p.id===selected?.id));item.append(el("small",D.placeKinds[p.kind]));list.append(item)
   }
  }
  function choose(p,record=false,center=false){
   selected=p;
   if(!shown.includes(p)){query.value="";kind.value="";filter(false,false)}
   if(center&&p.lat!=null){state.lat=p.lat;state.lon=p.lon;state.zoom=2.4}
   // Preserve shareable location and browser anchor navigation, never put free query in URL.
   if(record){history.replaceState(null,"","#"+p.id);signal("place_open",{id:p.id})}
   details();renderList();draw()
  }
  function filter(record=false,resetSelection=true){
   shown=places.filter(p=>(!kind.value||p.kind===kind.value)&&match(query.value,[p.id,p.name,p.aliases,p.period,p.description,p.refs].join(" ")));
   for(const p of places)document.querySelector('[data-place-card="'+p.id+'"]').hidden=!shown.includes(p);
   $("placeCount").textContent=shown.length+" موضعًا مطابقًا · "+shown.filter(p=>p.lat!=null).length+" نقطة على الخريطة · "+shown.filter(p=>p.lat==null).length+" دون إحداثيات";
   if(resetSelection&&!shown.includes(selected))selected=shown[0]||null;
   if(record&&query.value.trim())signal("search",{q:query.value,scope:"places",count:shown.length});
   details();renderList();draw()
  }
  query.addEventListener("input",()=>filter());query.addEventListener("change",()=>filter(true));kind.addEventListener("change",()=>{Object.assign(state,home);filter()});
  $("placeReset").addEventListener("click",()=>{query.value="";kind.value="";selected=places[0];Object.assign(state,home);filter()});
  $("mapZoomIn").addEventListener("click",()=>{state.zoom=Math.min(4,state.zoom*1.35);draw()});
  $("mapZoomOut").addEventListener("click",()=>{state.zoom=Math.max(1,state.zoom/1.35);draw()});
  $("mapReset").addEventListener("click",()=>{Object.assign(state,home);draw()});
  $("mapCenter").addEventListener("click",()=>{if(selected?.lat!=null)choose(selected,false,true)});
  for(const [id,dy,dx] of [["mapNorth",1,0],["mapSouth",-1,0],["mapWest",0,-1],["mapEast",0,1]])$(id).addEventListener("click",()=>{const b=bounds();state.lat=Math.max(35.55,Math.min(36.05,state.lat+dy*b.h*.2));state.lon=Math.max(36.35,Math.min(36.85,state.lon+dx*b.w*.2));draw()});
  // Keep entire dataset in scope: narrow phones use the same ground scale, with enough vertical range.
  const go=()=>{const p=places.find(x=>x.id===hash());if(p){choose(p,false,true);requestAnimationFrame(()=>$(p.id)?.scrollIntoView({block:"start"}))}};
  document.querySelectorAll("[data-map-select]").forEach(n=>n.addEventListener("click",()=>{choose(places.find(p=>p.id===n.dataset.mapSelect),true,true);vp.scrollIntoView({block:"center"})}));
  filter();go();window.addEventListener("hashchange",go);if(window.ResizeObserver)new ResizeObserver(draw).observe(vp);
 }
 if($("timeQuery")){
  const q=$("timeQuery"),era=$("timeEra"),topic=$("timeTopic"),level=$("timeLevel");
  function filter(record=false){
   const shown=rows.filter(t=>(!era.value||t.era===era.value)&&(!topic.value||t.topic===topic.value)&&(!level.value||t.level===level.value)&&match(q.value,[t.id,t.title,t.period,t.description,t.refs,t.archive,t.topic].join(" ")));
   for(const t of rows)$(t.id).hidden=!shown.includes(t);
   for(const k of Object.keys(D.eras))$("era-"+k).hidden=!shown.some(t=>t.era===k);
   $("timeCount").textContent=shown.length+" سجلًا مطابقًا من "+rows.length+(shown.length?"":"؛ جرّب إزالة التصفية.");
   document.querySelectorAll("[data-era]").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.era===era.value)));
   if(record&&q.value.trim())signal("search",{q:q.value,scope:"timeline",count:shown.length});
  }
  const reset=()=>{q.value="";era.value="";topic.value="";level.value="";filter()};
  q.addEventListener("input",()=>filter());q.addEventListener("change",()=>filter(true));[era,topic,level].forEach(n=>n.addEventListener("change",()=>filter()));
  $("timeReset").addEventListener("click",reset);
  document.querySelectorAll("[data-era]").forEach(b=>b.addEventListener("click",()=>{era.value=era.value===b.dataset.era?"":b.dataset.era;filter()}));
  const go=()=>{if(rows.some(t=>t.id===hash())){reset();requestAnimationFrame(()=>$(hash())?.scrollIntoView({block:"start"}))}};
  filter();go();window.addEventListener("hashchange",go);
 }
})();
