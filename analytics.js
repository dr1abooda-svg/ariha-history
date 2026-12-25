/* Aggregate research interest measurement; private queries never leave the browser. */
(() => {
  "use strict";
  const ID = "G-MDC8KJC06R", KEY = "ariha-analytics-consent-v1";
  const get = id => document.getElementById(id);
  const normalize = value => String(value || "").normalize("NFKC").toLowerCase()
    .replace(/[\u064b-\u065f\u0670ـ]/g,"").replace(/[أإآٱ]/g,"ا").replace(/ى/g,"ي")
    .replace(/[٠-٩]/g,c=>String(c.charCodeAt(0)-1632)).replace(/\s+/g," ").trim();
  // Fixed catalogue terms: do not send raw search input, even when no match.
  const topics = [
    ["G01","عليم بن صباح وعبد الرحيم",["عليم","عليم بن صباح","صباح","عبد الرحيم","عبدالرحيم","1040","دفتر 1040","TD 1040"]],
    ["G02","أسماء سكان أريحا 1536",["397","دفتر 397","TD 397","1536","حارة عليم","أسماء سكان أريحا","أسماء سكان أريحا 1536"]],
    ["G03","مقارنة التحريرات العثمانية",["93","454","493","610","دفتر 93","دفتر 454","دفتر 493","دفتر 610","1550","1570","1584","مقارنة الدفاتر"]],
    ["G04","سجلات النفوس والأنساب",["الأنساب","العائلات","الأسر","دفاتر النفوس","النفوس","آل عبدو","آل سالم","آل شريف","آل الباشا","آل عبد الكريم","بنو الغادري"]],
    ["G05","تاريخ آل المفتي",["المفتي","آل المفتي","آل زيادة","بنو الشيخ ديب","شجرة نسب آل المفتي"]],
    ["G06","سالنامات حلب",["سالنامات","سالنامات حلب","ولاية حلب","القرن التاسع عشر"]],
    ["G07","وقف السلطان المؤيد",["الوقف","الأوقاف","جامع المؤيد","وقف أريحا","السلطان المؤيد"]],
    ["G08","اقتصاد أريحا التاريخي",["الاقتصاد","الزيت","الزيتون","الآقجة","الذهب","الحمام"]],
    ["G09","بنو عليم وحمل بن سعدانة",["بنو عليم","بني عليم","حمل بن سعدانة","جبل بني عليم","جبل الزاوية","جبل الأربعين"]],
    ["G10","جغرافية أريحا وتراثها",["ياقوت","ياقوت الحموي","معجم البلدان","الخانات","القساطل","عين الكرساني","حارة عليم اليوم"]],
    ["G11","دليل بيدكر",["بيدكر","سوسين","baedeker"]],
    ["G12","إحصاء السكان 2004",["السكان","إحصاء 2004","2004"]],
    ["G13","دراسات لواء حلب",["تشاكار","الدفاتر العثمانية","لواء حلب","بغية الطلب","نهر الذهب"]],
    ["G14","سجلات العوارض",["العوارض","MAD 678","MAD 3400","1616","1678"]]
  ];
  const lookup = new Map();
  for(const [gap,label,aliases] of topics) for(const alias of [gap,label,...aliases]) lookup.set(normalize(alias),{gap_id:gap,research_topic:label,search_term:alias});
  const classify = q => lookup.get(normalize(q)) || {gap_id:"unmapped",research_topic:"موضوع غير مصنف",search_term:"غير مصنف"};
  const consent = () => { try{return localStorage.getItem(KEY)}catch{return null} };
  let allowed=false, loaded=false, preference=consent();
  const deny = {ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied",analytics_storage:"denied"};
  const safePage = location.origin + location.pathname;
  function setup() {
    if(loaded)return; loaded=true;
    window["ga-disable-"+ID]=false;
    window.dataLayer=window.dataLayer||[];
    window.gtag=window.gtag||function(){window.dataLayer.push(arguments)};
    gtag("consent","default",deny);
    gtag("consent","update",{...deny,analytics_storage:"granted"});
    gtag("js",new Date());
    gtag("config",ID,{allow_google_signals:false,allow_ad_personalization_signals:false,
      send_page_view:false,page_location:safePage,page_referrer:"",
      cookie_expires:15552000});
    gtag("event","page_view",{page_location:safePage,page_referrer:""});
    const script=document.createElement("script");
    script.async=true; script.src="https://www.googletagmanager.com/gtag/js?id="+ID;
    document.head.append(script);
  }
  function emit(event, data={}) {
    if(!allowed||!loaded)return;
    gtag("event",event,{...data,page_location:safePage,page_referrer:""});
  }
  function setPreference(value){
    preference=value;
    try{localStorage.setItem(KEY,value)}catch{}
    allowed=value==="yes";
    if(allowed){window["ga-disable-"+ID]=false; if(!loaded)setup();else gtag("consent","update",{...deny,analytics_storage:"granted"});}
    else if(loaded){gtag("consent","update",deny);window["ga-disable-"+ID]=true;
      for(const c of document.cookie.split(";")){const name=c.split("=")[0].trim();if(/^_ga(?:_|$)/.test(name))for(const path of ["/","/ariha-history/"])document.cookie=name+"=; Max-Age=0; path="+path+"; SameSite=Lax";}
    }
    if(get("analyticsConsent"))get("analyticsConsent").hidden=true;
    if(get("analyticsState"))get("analyticsState").textContent=allowed?"القياس الاختياري مفعّل":"القياس الاختياري غير مفعّل";
  }
  const footer=document.querySelector("footer .container");
  if(footer){
    const control=document.createElement("div");control.className="analytics-controls";
    control.innerHTML='<button type="button" class="filter-btn" id="analyticsSettings">إعدادات الخصوصية والتحليلات</button> <span id="analyticsState" class="small"></span>';
    footer.append(control);
  }
  const banner=document.createElement("aside");banner.id="analyticsConsent";banner.className="analytics-consent";banner.setAttribute("aria-label","خيارات التحليلات");
  banner.innerHTML='<strong>ساعدنا في تحسين أرشيف أريحا</strong><p>بموافقتك، نقيس الموضوعات التاريخية والنتائج غير المتاحة والتفاعل بصورة إجمالية عبر Google Analytics. لا نرسل نص البحث الحر أو بيانات الاتصال؛ ويستمر الموقع بالعمل عند الرفض. تبقى إحصاءات الزيارات الأساسية عبر Cloudflare منفصلة.</p><div><button type="button" class="filter-btn" id="analyticsYes">السماح بالتحليلات</button> <button type="button" class="filter-btn" id="analyticsNo">عدم السماح</button></div>';
  document.body.append(banner);
  get("analyticsYes").addEventListener("click",()=>setPreference("yes"));
  get("analyticsNo").addEventListener("click",()=>setPreference("no"));
  get("analyticsSettings")?.addEventListener("click",()=>{banner.hidden=false;get("analyticsYes").focus()});
  if(preference==="yes"||preference==="no")setPreference(preference); else banner.hidden=false;
  function countFrom(id){const t=get(id)?.textContent||"";const m=t.match(/\d+/);return m?Number(m[0]):null}
  function search(q,scope,count){
    if(!normalize(q)||count===null)return;
    emit("ariha_search",{...classify(q),search_scope:scope,result_state:count===0?"no_results":"has_results",result_count:count});
  }
  const fields = [
    ["nameSearch","nameCount","names"],["familySearch","familyCount","families"],
    ["archiveSearch","archiveCount","archives"],["claimSearch","claimCount","claims"],
    ["sourceSearch","sourceCount","sources"],["gapSearch","gapCount","gaps"]
  ];
  fields.forEach(([field,count,scope])=>{
    const input=get(field);if(!input)return;let timer,last="";
    function record(){clearTimeout(timer);const q=normalize(input.value);if(!q){last="";return}if(q===last)return;last=q;search(q,scope,countFrom(count));}
    input.addEventListener("input",()=>{clearTimeout(timer);timer=setTimeout(record,1500)});
    input.addEventListener("keydown",e=>{if(e.key==="Enter")record()});
    input.addEventListener("blur",record);
  });
  get("globalForm")?.addEventListener("submit",()=>search(get("globalSearch").value,"global",countFrom("globalCount")));
  document.addEventListener("click",e=>{
    const target=e.target.closest("button,a,summary");if(!target)return;
    if(target.id?.startsWith("download"))emit("ariha_download",{resource_id:target.id});
    if(target.hasAttribute("data-result"))emit("ariha_result_open",{search_scope:"global"});
    const card=target.closest(".source[id]");if(card&&target.matches("a[href^='http']"))emit("ariha_resource_click",{resource_id:card.id});
    const gap=target.closest(".gap-card[id]");
    if(gap&&target.matches("summary"))emit("ariha_gap_interest",{gap_id:gap.id});
    const href=target.getAttribute("href")||"",m=href.match(/#(G\d{2}|S\d{2,})$/);
    if(m){if(m[1][0]==="G")emit("ariha_gap_interest",{gap_id:m[1]});else emit("ariha_reference_open",{resource_id:m[1]});}
  });
  for(const s of ["compareA","compareB"])get(s)?.addEventListener("change",()=>emit("ariha_compare",{search_scope:"archives"}));
  const feedback=get("interestTopic");
  if(feedback){
    feedback.innerHTML='<option value="">اختر موضوعًا</option>'+topics.map(([id,label])=>'<option value="'+id+'">'+label+'</option>').join("")+'<option value="unmapped">موضوع آخر غير مصنف</option>';
    get("interestSubmit").addEventListener("click",()=>{
      if(!allowed){banner.hidden=false;get("interestStatus").textContent="يلزم السماح بالتحليلات الاختيارية لتسجيل هذا الطلب.";return;}
      if(!feedback.value){get("interestStatus").textContent="اختر موضوعًا أولًا.";return;}
      const topic=topics.find(r=>r[0]===feedback.value);
      emit("ariha_topic_request",{gap_id:feedback.value,research_topic:topic?.[1]||"موضوع غير مصنف"});
      get("interestStatus").textContent="أضيف الطلب إلى قائمة أحداث التحليلات للإرسال. لا يمثل طلبًا فرديًا أو وعدًا بالبحث.";
      get("interestSubmit").disabled=true;
    });
    feedback.addEventListener("change",()=>{get("interestSubmit").disabled=false;get("interestStatus").textContent=""});
  }
})();
