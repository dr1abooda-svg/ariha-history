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
 const {appendPeriod,matchesPeriod,readPeriod}=window.ArihaPeriod;
 const from=$("periodFrom"),to=$("periodTo"),undated=$("periodUndated");
 const incoming=new URLSearchParams(location.search);
 const read=()=>readPeriod(from.value,to.value,undated.checked);
 function rangeChanged(){
  const period=read();
  from.disabled=to.disabled=period.undated;
  from.setAttribute("aria-invalid",String(!period.valid));
  to.setAttribute("aria-invalid",String(!period.valid));
  $("periodError").textContent=period.valid?"":"أدخل سنوات ميلادية صحيحة واجعل البداية قبل النهاية أو مساوية لها.";
  return period;
 }
 function resetPeriod(){
  from.value=to.value="";
  undated.checked=false;
 }
 function atlasLink(path,{place="",anchor="",period=read()}={}){
  const params=new URLSearchParams();
  appendPeriod(params,period);
  if(place)params.set("place",place);
  const query=params.toString();
  return path+(query?"?"+query:"")+(anchor?"#"+anchor:"");
 }
 if(from){
  const period=readPeriod(incoming.get("from"),incoming.get("to"),incoming.get("undated")==="1");
  if(period.valid){
   from.value=period.from??"";
   to.value=period.to??"";
   undated.checked=period.undated;
  }
 }
 if($("mapViewport")){
  const vp=$("mapViewport"),grid=$("mapGrid"),markers=$("mapMarkers"),list=$("mapList"),detail=$("mapSelected");
  const home={lat:35.795,lon:36.59,zoom:1,maxZoom:4},state={...home};let selected=places[0],shown=[];
  const query=$("placeQuery"),kind=$("placeKind");
  const eventsByPlace=new Map(places.map(p=>[p.id,rows.filter(t=>parts(t.places).includes(p.id))]));
  const boundaryCanvas=$("mapBoundaries"),boundaryToggle=$("mapShowBoundaries");
  const boundaryLegend=$("mapBoundaryLegend"),boundaryContext=boundaryCanvas.getContext("2d");
  const boundaryLayer=JSON.parse($("mapBoundaryData").textContent);
  const vertices=boundaryLayer.flatMap(feature=>feature.polygons.flat(2));
  const lons=vertices.map(([lon])=>lon),lats=vertices.map(([,lat])=>lat);
  const minLat=Math.min(...lats),maxLat=Math.max(...lats),minLon=Math.min(...lons),maxLon=Math.max(...lons);
  function resetView(){
   Object.assign(state,home);
   if(boundaryToggle.checked){state.lat=(minLat+maxLat)/2;state.lon=(minLon+maxLon)/2}
  }
  // Approximate local equirectangular projection, equal ground scales on both axes.
  const aspect=()=>Math.max(.65,vp.clientWidth/Math.max(1,vp.clientHeight));
  function bounds(){
   const cosine=Math.cos(state.lat*Math.PI/180);
   const fit=Math.max(maxLat-minLat,(maxLon-minLon)*cosine/aspect())*1.12;
   const h=(boundaryToggle.checked&&state.maxZoom===home.maxZoom?Math.max(.34,fit):.34)/state.zoom;
   const w=h*aspect()/cosine;
   return {h,w,north:state.lat+h/2,west:state.lon-w/2};
  }
  const xy=(lat,lon,b)=>({x:(lon-b.west)/b.w*100,y:(b.north-lat)/b.h*100});
  function drawBoundaries(b){
   boundaryCanvas.hidden=boundaryLegend.hidden=!boundaryToggle.checked;
   if(boundaryCanvas.hidden||!boundaryContext)return;
   const width=vp.clientWidth,height=vp.clientHeight;
   const scale=Math.min(window.devicePixelRatio||1,3);
   boundaryCanvas.width=Math.round(width*scale);
   boundaryCanvas.height=Math.round(height*scale);
   boundaryContext.setTransform(scale,0,0,scale,0,0);
   boundaryContext.lineWidth=1.25;
   for(const feature of boundaryLayer){
    boundaryContext.beginPath();
    for(const polygon of feature.polygons)for(const ring of polygon){
     for(const [index,[lon,lat]] of ring.entries()){
      const {x,y}=xy(lat,lon,b);
      if(index===0)boundaryContext.moveTo(width*x/100,height*y/100);
      else boundaryContext.lineTo(width*x/100,height*y/100);
     }
     boundaryContext.closePath();
    }
    boundaryContext.fillStyle=feature.color;
    boundaryContext.globalAlpha=.28;
    boundaryContext.fill("evenodd");
    boundaryContext.strokeStyle=feature.color;
    boundaryContext.globalAlpha=1;
    boundaryContext.stroke();
   }
  }
  function draw(){
   const b=bounds();
   const [step,decimals]=state.zoom>=95?[.0005,4]:state.zoom>=30?[.001,3]:state.zoom>=8?[.005,3]:[state.zoom>2?.02:.05,2];
   grid.replaceChildren();markers.replaceChildren();
   drawBoundaries(b);
   for(let lon=Math.ceil(b.west/step)*step;lon<b.west+b.w;lon+=step){const {x}=xy(state.lat,lon,b),line=el("span",null,"grid-long");line.style.left=x+"%";line.append(el("small",lon.toFixed(decimals)));grid.append(line)}
   for(let lat=Math.ceil((b.north-b.h)/step)*step;lat<b.north;lat+=step){const {y}=xy(lat,state.lon,b),line=el("span",null,"grid-lat");line.style.top=y+"%";line.append(el("small",lat.toFixed(decimals)));grid.append(line)}
   for(const p of shown.filter(p=>p.lat!=null)){
    const {x,y}=xy(p.lat,p.lon,b);
    if(x<2||x>98||y<3||y>96)continue;
    const centerOnSelect=p.focusZoom!=null&&state.zoom<30;
    const m=btn(p.id.slice(1),()=>choose(p,true,centerOnSelect),"pin "+p.kind+(p.id===selected?.id?" active":""));
    m.dataset.placePin=p.id;
    m.style.left=x+"%";m.style.top=y+"%";m.title=p.name;m.setAttribute("aria-label",p.name+"، "+D.placeKinds[p.kind]);m.setAttribute("aria-pressed",String(p.id===selected?.id));
    if(p.id===selected?.id||(state.zoom<30&&(p.id==="L01"||p.id==="L02"||state.zoom>=3)))m.append(el("span",p.name,"pin-label"));
    markers.append(m);
   }
   $("mapZoom").textContent="التكبير ×"+state.zoom.toFixed(1);
   $("mapZoomIn").disabled=state.zoom>=state.maxZoom;$("mapZoomOut").disabled=state.zoom<=1;
   const km=b.w*Math.cos(state.lat*Math.PI/180)*111.2;
   const target=[5,2,1,.5,.2,.1,.05,.02].find(length=>length<=km/4)??.02;
   $("mapScale").style.width=(target/km*100)+"%";
   $("mapScale").textContent=(target>=1?target+" كم":target*1000+" م")+" تقريبًا";
   $("mapCenter").disabled=selected?.lat==null;
  }
  function details(){
   detail.replaceChildren();
   if(!selected){detail.append(el("p","لا يوجد موضع مطابق. امسح التصفية."));return}
   const p=selected;
   detail.append(el("h3",p.name),el("span",D.placeKinds[p.kind],"badge "+p.state),el("p",p.period,"muted"),el("p",p.description),el("p",p.coordState,"muted"));
   if(p.lat!=null){
    const precision=p.coordPrecision??5;
    const coordinate=el("p",p.lat.toFixed(precision)+", "+p.lon.toFixed(precision),"coordinate");coordinate.dir="ltr";
    const src=a(p.coordURL,"مصدر الإحداثيات ↗","ref");src.target="_blank";src.rel="noopener noreferrer";
    detail.append(coordinate,src);
   }
   detail.append(refBox(p.refs,"sources.html#",id=>D.sources.find(s=>s.id===id)?.title),a("#"+p.id,"عرض بطاقة الموضع الكاملة","button"));
   const witnessList=el("ul",null,"atlas-witnesses");
   const witnesses=eventsByPlace.get(p.id).filter(t=>matchesPeriod(t,read()));
   for(const t of witnesses){
    const item=el("li");
    item.append(a(atlasLink("timeline.html",{place:p.id,anchor:t.id}),t.period+" · "+t.title));
    witnessList.append(item);
   }
   if(witnesses.length){
    detail.append(el("h4","شواهد الفترة"),witnessList);
   }else{
    detail.append(el("p","لا يظهر لهذا الموضع شاهد زمني في الفترة المختارة.","muted"));
   }
   detail.append(a(atlasLink("timeline.html",{place:p.id}),"افتح الخط الزمني لهذا الموضع","button"));
   if(p.lat==null)detail.append(el("p","لا توجد علامة على الخريطة لهذا الموضع.","callout"));
  }
  function renderList(){
   list.replaceChildren();
   for(const p of shown){
    const item=btn(p.id+" · "+p.name,()=>choose(p,true,true),"place-choice"+(p.id===selected?.id?" chosen":""));
    item.dataset.placeChoice=p.id;
    item.setAttribute("aria-pressed",String(p.id===selected?.id));item.append(el("small",D.placeKinds[p.kind]));list.append(item)
   }
  }
  function choose(p,record=false,center=false){
   const focused=document.activeElement?.dataset;
   selected=p;
   if(!shown.includes(p)){query.value="";kind.value="";filter(false,false)}
   if(center&&p.lat!=null){
    state.lat=p.lat;state.lon=p.lon;state.zoom=p.focusZoom??2.4;state.maxZoom=p.focusZoom??home.maxZoom;
   }
   // Preserve shareable location and browser anchor navigation, never put free query in URL.
   if(record){history.replaceState(null,"",atlasLink("map.html",{anchor:p.id}));signal("place_open",{id:p.id})}
   const switchLink=document.querySelector(".atlas-switch");
   if(switchLink)switchLink.href=atlasLink("timeline.html",{place:p.id});
   details();renderList();draw();
   if(focused?.placePin===p.id)markers.querySelector('[data-place-pin="'+p.id+'"]')?.focus({preventScroll:true});
   if(focused?.placeChoice===p.id)list.querySelector('[data-place-choice="'+p.id+'"]')?.focus({preventScroll:true});
  }
  function filter(record=false,resetSelection=true){
   const period=rangeChanged();
   const restrict=period.undated||period.from!==null||period.to!==null;
   shown=places.filter(p=>period.valid&&(!kind.value||p.kind===kind.value)
    &&match(query.value,[p.id,p.name,p.aliases,p.period,p.description,p.refs].join(" "))
    &&(!restrict||eventsByPlace.get(p.id).some(t=>matchesPeriod(t,period))));
   for(const p of places)document.querySelector('[data-place-card="'+p.id+'"]').hidden=!shown.includes(p);
   $("placeCount").textContent=shown.length+" موضعًا مطابقًا · "+shown.filter(p=>p.lat!=null).length+" نقطة على الخريطة · "+shown.filter(p=>p.lat==null).length+" دون إحداثيات";
   if(resetSelection&&!shown.includes(selected))selected=shown[0]||null;
   const switchLink=document.querySelector(".atlas-switch");
   if(switchLink)switchLink.href=atlasLink("timeline.html",{place:selected?.id,period});
   if(record&&query.value.trim())signal("search",{q:query.value,scope:"places",count:shown.length});
   details();renderList();draw()
  }
  query.addEventListener("input",()=>filter());query.addEventListener("change",()=>filter(true));kind.addEventListener("change",()=>{resetView();filter()});
  [from,to,undated].forEach(input=>input.addEventListener("change",()=>{
   filter();
   if(read().valid)history.replaceState(null,"",atlasLink("map.html",{anchor:selected?.id}));
  }));
  $("placeReset").addEventListener("click",()=>{query.value="";kind.value="";resetPeriod();selected=places[0];resetView();filter();history.replaceState(null,"","map.html")});
  $("mapZoomIn").addEventListener("click",()=>{state.zoom=Math.min(state.maxZoom,state.zoom*1.35);draw()});
  $("mapZoomOut").addEventListener("click",()=>{state.zoom=Math.max(1,state.zoom/1.35);draw()});
  $("mapReset").addEventListener("click",()=>{resetView();draw()});
  boundaryToggle.addEventListener("change",()=>{resetView();draw()});
  $("mapCenter").addEventListener("click",()=>{if(selected?.lat!=null)choose(selected,false,true)});
  for(const [id,dy,dx] of [["mapNorth",1,0],["mapSouth",-1,0],["mapWest",0,-1],["mapEast",0,1]])$(id).addEventListener("click",()=>{const b=bounds();state.lat=Math.max(35.55,Math.min(36.05,state.lat+dy*b.h*.2));state.lon=Math.max(36.35,Math.min(36.85,state.lon+dx*b.w*.2));draw()});
  // Keep entire dataset in scope: narrow phones use the same ground scale, with enough vertical range.
  const go=()=>{const p=places.find(x=>x.id===hash());if(p&&shown.includes(p)){choose(p,false,true);requestAnimationFrame(()=>$(p.id)?.scrollIntoView({block:"start"}))}};
  document.querySelectorAll("[data-map-select]").forEach(n=>n.addEventListener("click",()=>{choose(places.find(p=>p.id===n.dataset.mapSelect),true,true);vp.scrollIntoView({block:"center"})}));
  resetView();filter();go();window.addEventListener("hashchange",go);if(window.ResizeObserver)new ResizeObserver(draw).observe(vp);
 }
 if($("timeQuery")){
  const q=$("timeQuery"),era=$("timeEra"),topic=$("timeTopic"),level=$("timeLevel"),place=$("timePlace");
  const incomingPlace=incoming.get("place");
  if(places.some(p=>p.id===incomingPlace)||incomingPlace==="unlocated")place.value=incomingPlace;
  function filter(record=false){
   const period=rangeChanged();
   const shown=rows.filter(t=>matchesPeriod(t,period)
    &&(!place.value||(place.value==="unlocated"?!t.places:parts(t.places).includes(place.value)))
    &&(!era.value||t.era===era.value)&&(!topic.value||t.topic===topic.value)
    &&(!level.value||t.level===level.value)
    &&match(q.value,[t.id,t.title,t.period,t.description,t.refs,t.archive,t.topic].join(" ")));
   for(const t of rows)$(t.id).hidden=!shown.includes(t);
   for(const k of Object.keys(D.eras))$("era-"+k).hidden=!shown.some(t=>t.era===k);
   $("timeCount").textContent=shown.length+" سجلًا مطابقًا من "+rows.length+(shown.length?"":"؛ جرّب إزالة التصفية.");
   document.querySelectorAll("[data-era]").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.era===era.value)));
   for(const link of document.querySelectorAll(".timeline-place")){
    const anchor=new URL(link.href).hash.slice(1);
    link.href=atlasLink("map.html",{anchor,period});
   }
   const switchLink=document.querySelector(".atlas-switch");
   if(switchLink)switchLink.href=atlasLink("map.html",{anchor:place.value!=="unlocated"?place.value:"",period});
   if(record&&q.value.trim())signal("search",{q:q.value,scope:"timeline",count:shown.length});
  }
  const reset=()=>{q.value="";era.value="";topic.value="";level.value="";place.value="";resetPeriod();filter();history.replaceState(null,"","timeline.html")};
  q.addEventListener("input",()=>filter());q.addEventListener("change",()=>filter(true));[era,topic,level].forEach(n=>n.addEventListener("change",()=>filter()));
  [place,from,to,undated].forEach(input=>input.addEventListener("change",()=>{
   filter();
   if(read().valid)history.replaceState(null,"",atlasLink("timeline.html",{place:place.value}));
  }));
  $("timeReset").addEventListener("click",reset);
  document.querySelectorAll("[data-era]").forEach(b=>b.addEventListener("click",()=>{era.value=era.value===b.dataset.era?"":b.dataset.era;filter()}));
  const go=()=>{if(rows.some(t=>t.id===hash())&&!$(hash()).hidden){requestAnimationFrame(()=>$(hash())?.scrollIntoView({block:"start"}))}};
  filter();go();window.addEventListener("hashchange",go);
 }
})();
