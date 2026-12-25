/* Consent-first aggregate measurement. Never transmit the raw query or contribution draft. */
(()=>{"use strict";
 const M="G-MDC8KJC06R",KEY="ariha-analytics-consent-v2",VERSION=window.ARIHA.data.version;
 const $=id=>document.getElementById(id),N=window.ArihaSearch.normalize,D=window.ARIHA.data;
 const production=location.hostname==="dr1abooda-svg.github.io"&&location.pathname.startsWith("/ariha-history/");
 let allowed=false, loaded=false, pref=null;
 try{pref=localStorage.getItem(KEY)}catch{}
 const deny={ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied",analytics_storage:"denied"};
 window["ga-disable-"+M]=true;
 const aliases={
 G01:["1040","دفتر 1040","TD 1040","عليم بن صباح","عبد الرحيم","عبدالرحيم","1526"],
 G02:["397","دفتر 397","TD 397","1536","حارة عليم","أسماء سكان أريحا"],
 G03:["454","493","610","93","مقارنة الدفاتر","1550","1570","1584"],
 G04:["الأنساب","الأسر","العائلات","سجلات النفوس","دفاتر النفوس","NFS.d 3724","3724","دفتر نفوس 1849"],
 G05:["آل المفتي","المفتي","آل زيادة","بنو الشيخ ديب"],
 G06:["سالنامات","سالنامات حلب","القرن التاسع عشر","المحاكم الشرعية","سجلات المحاكم","MVL 1060/9","1877"],
 G07:["الوقف","وقف أريحا","السلطان المؤيد"],
 G08:["الزيت","الزيتون","الذهب","الآقجة","اقتصاد أريحا"],
 G09:["بنو عليم","بني عليم","حمل بن سعدانة","جبل الزاوية","جبل بني عليم"],
 G10:["ياقوت","معجم البلدان","الخانات","القساطل","عين الكرساني"],
 G11:["بيدكر","سوسين","baedeker"],G12:["2004","إحصاء 2004"],G13:["تشاكار","Çakar","دراسة تشاكار"],G14:["العوارض","MAD 678","MAD 3400"],G15:["الخريطة","جبل السماق","حدود النواحي","بسرفوث","كفرلاتا","معربليت","الرويحة"],G16:["سالنامة أريحا","ISAM","ORSAM","4868","862","سالنامة 1908","سالنامة 1906","سالنامة 1313","سالنامة 1315","سالنامة 1326"],G17:["الحكم 191","الحاج حسن باشه بن أبي بكر","HESD","1724"]
 };
 const map=new Map();
 for(const [id,terms] of Object.entries(aliases))for(const v of [id,...terms])map.set(N(v),id);
 // Shared/ambiguous reference names (e.g. نهر الذهب) deliberately stay unmapped.
 const safePage=location.origin+location.pathname;
 const gtag=(...args)=>{window.dataLayer?.push(args)};
 function setup(){
   if(!production||loaded)return;loaded=true;window["ga-disable-"+M]=false;window.dataLayer=window.dataLayer||[];
   window.gtag=gtag;gtag("consent","default",deny);gtag("consent","update",{...deny,analytics_storage:"granted"});
   gtag("js",new Date());gtag("config",M,{send_page_view:false,allow_google_signals:false,allow_ad_personalization_signals:false,page_location:safePage,page_referrer:"",cookie_expires:15552000});
   const s=document.createElement("script");s.async=true;s.src="https://www.googletagmanager.com/gtag/js?id="+M;document.head.append(s);
   emit("page_view",{});
 }
 function emit(event,payload){
  if(!allowed||!loaded||!production)return false;
  gtag("event",event,{...payload,index_version:VERSION,page_location:safePage,page_referrer:""});return true
 }
 const mount=$("consentMount");
 if(!mount)return;
 mount.innerHTML='<aside class="consent" aria-label="خيارات قياس الاستخدام" hidden id="consentBanner"><div class="shell"><p><strong>ساعدنا في تحسين البحث.</strong> Google Analytics اختياري لقياس الموضوعات العامة وحالات النتائج؛ لا نرسل كلمات البحث الحرة. يمكنك الرفض دون تأثر الموقع. إحصاءات Cloudflare مستقلة. <a href="method.html#privacy">الخصوصية</a></p><div class="action-row"><button type="button" class="primary" id="acceptMetrics">السماح</button><button type="button" id="denyMetrics">عدم السماح</button></div></div></aside>';
 const banner=$("consentBanner");
 function setPref(value,store=true){
   pref=value;allowed=value==="yes";
   if(store)try{localStorage.setItem(KEY,value)}catch{}
   if(allowed){window["ga-disable-"+M]=false;if(!loaded)setup();else gtag("consent","update",{...deny,analytics_storage:"granted"})}
   else{window["ga-disable-"+M]=true;if(loaded)gtag("consent","update",deny);
     for(const c of document.cookie.split(";")){const name=c.split("=")[0].trim();if(/^_ga(?:_|$)/.test(name))for(const path of ["/","/ariha-history/"])document.cookie=name+"=; Max-Age=0; path="+path+"; SameSite=Lax"}
   }
   banner.hidden=true;const b=$("privacySettings");if(b)b.textContent=allowed?"التحليلات: مسموحة · تغيير":"التحليلات: غير مفعلة · تغيير";
 }
 function show(){banner.hidden=false;banner.scrollIntoView({block:"start"});$("denyMetrics").focus()}
 $("acceptMetrics").addEventListener("click",()=>{setPref("yes");document.querySelector("h1")?.scrollIntoView({block:"nearest"})});
 $("denyMetrics").addEventListener("click",()=>{setPref("no");document.querySelector("h1")?.scrollIntoView({block:"nearest"})});
 $("privacySettings")?.addEventListener("click",show);
 if(pref==="yes"||pref==="no")setPref(pref,false);else banner.hidden=false;
 document.addEventListener("ariha:search",e=>{
   const {q,scope,count}=e.detail;if(!N(q)||!Number.isSafeInteger(count)||count<0)return;
   if(!["global","sources","archives","claims","names","families","gaps","places","timeline","evidence","latepeople"].includes(scope))return;
   emit("ariha_search",{gap_id:map.get(N(q))||"unmapped",search_scope:scope,result_state:count?"has_results":"no_results",result_count:count})
 });
 document.addEventListener("ariha:result",e=>{const {scope,kind,rank}=e.detail;if(scope==="global"&&["sources","archives","claims","names","families","gaps","people","places","timeline","evidence","settlements","latepeople","laterecords","access","articles","relationships","witnesses","memory"].includes(kind))emit("ariha_result_open",{search_scope:scope,result_type:kind,result_rank:rank<=5?"1-5":rank<=20?"6-20":"21+"})});
 document.addEventListener("ariha:place_open",e=>{if(D.places.some(p=>p.id===e.detail.id))emit("ariha_place_open",{resource_id:e.detail.id})});
 document.addEventListener("ariha:compare",()=>emit("ariha_compare",{search_scope:"archives"}));
 document.addEventListener("toggle",e=>{const el=e.target;if(el.matches("details[data-gap]")&&el.open&&D.gaps.some(g=>g.id===el.dataset.gap))emit("ariha_gap_interest",{gap_id:el.dataset.gap,interest_action:"open_details"})},true);
 document.addEventListener("click",e=>{
   const a=e.target.closest("a,button");if(!a)return;
   if(a.id==="exportFiltered")emit("ariha_download",{resource_id:document.body.dataset.page});
   if(a.tagName!=="A")return;
   const raw=a.getAttribute("href")||"",r=raw.match(/sources\.html#(S\d{2,})$/),g=raw.match(/research\.html#(G\d{2})$/);
   if(r)emit("ariha_reference_open",{resource_id:r[1]});
   if(g)emit("ariha_gap_interest",{gap_id:g[1],interest_action:"follow_link"});
   if(a.dataset.external){const id=a.closest("[id^='S']")?.id;if(id&&D.sources.some(s=>s.id===id))emit("ariha_resource_click",{resource_id:id})}
 });
 $("topicForm")?.addEventListener("submit",e=>{
   e.preventDefault();const id=$("interestTopic").value;
   if(!id){$("topicStatus").textContent="اختر موضوعًا محددًا أولًا.";return}
   if(!allowed){$("topicStatus").textContent="لم يُسجّل الاهتمام. يمكنك تغيير خيار التحليلات أو استخدام مسار التصحيح.";show();return}
   if(id!=="unmapped"&&!D.gaps.some(g=>g.id===id))return;
   $("topicStatus").textContent=emit("ariha_topic_request",{gap_id:id})?"أُضيف الموضوع إلى قائمة القياس الاختياري؛ لا يمثل طلبًا بحثيًا مؤكدًا.":"لم يُرسل الحدث في بيئة المعاينة.";
 });
})();
