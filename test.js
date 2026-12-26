const assert=require('node:assert/strict'),fs=require('fs'),vm=require('vm'),{search,normalize,match}=require('./search-core'),{parse,merge}=require('./report');
const c={window:{}};vm.createContext(c);vm.runInContext(fs.readFileSync('catalog-data.js','utf8'),c);vm.runInContext(fs.readFileSync('catalog-index.js','utf8'),c);let {data:d,index}=c.window.ARIHA;const ids=q=>search(q,index).map(r=>r.id).join('|');
assert.ok(index.length >= 777);
const currentRelease=d.releases.at(-1);
for(const [field,collection] of Object.entries({names:"candidates",claims:"claims",sources:"sources",archives:"archives",families:"families",gaps:"gaps"})){
 assert.equal(currentRelease[field],d[collection].length);
}
for(const [a,b] of [['1040','١٠٤٠'],['1040','۱۰۴۰'],['عبد الرحيم','عبدالرحيم'],['عَبْد الرَّحِيم','عبد الرحيم'],['آل المفتي','ال المفتي']]){assert.ok(ids(a),a);assert.equal(ids(a),ids(b),a+" = "+b);}
assert.ok(ids('G01').includes('G01'));assert.ok(ids('آل المفتي').includes('G05'));assert.ok(ids('N017').startsWith('N017'));
assert.equal(search('يوسف بن حسن',index).filter(r=>r.kind==='names'&&r.title==='يوسف · الأب: حسن').length,54);
assert.equal(d.candidates.filter(n=>n.alternativeFather).length,7);
const verifiedNames=d.candidates.filter(n=>n.originalReviewed);
assert.equal(verifiedNames.length,currentRelease.verifiedNames);
assert.ok(verifiedNames.every(n=>n.line&&n.originalReview?.approval&&n.originalReview?.source));
assert.equal(new Set(d.candidates.map(n=>n.key)).size,d.candidates.length);
assert.ok(d.candidates.length >= 500);
assert.ok(d.gaps.every(g=>g.refs.split(' ').every(id=>d.sources.some(s=>s.id===id))&&g.claims.split(' ').every(id=>d.claims.some(c=>c[0]===id))));
const header='Gap ID,Result state,Event count,Event name,Index version\n';
const a=parse(header+'G01,no_results,3,ariha_search,3.0\nG02,has_results,5,ariha_search,3.0\nG02,has_results,5,ariha_search,3.0\nG99,no_results,4,ariha_search,3.0\nG03,no_results,4,ariha_search,2.2\nTotal,,99,,\n',false,'3.0');
const b=parse(header+'G05,no_results,2,ariha_search,3.0\nG01,no_results,1,ariha_search,3.0\n',false,'3.0');
assert.equal(a.total,8);assert.equal(a.zero,3);assert.equal(a.rejected.duplicate,1);assert.equal(a.rejected.excluded,1);assert.equal(a.rejected.invalid,1);
assert.equal(merge(a,b).find(x=>x.id==='G05').current,null);assert.equal(merge(a,b).find(x=>x.id==='G01').delta,2);
assert.throws(()=>parse('Gap ID,Result state,Event count\nG01,no_results,2\n'),/الإصدار/);
assert.equal(parse('Gap ID,Result state,Event count\nG01,no_results,2\n',true).total,2);
assert.ok(fs.readFileSync('operator.html','utf8').includes('noindex'));assert.ok(!fs.readFileSync('operator.html','utf8').match(/metrics\.js|cloudflareinsights|googletagmanager/));
assert.equal(d.places.length,65);assert.equal(d.places.filter(p=>p.lat!=null).length,36);
for(let i=1;i<=37;i++)assert.ok(d.timeline.some(t=>t.id==="T"+String(i).padStart(2,"0")));
const idsBy={sources:new Set(d.sources.map(x=>x.id)),claims:new Set(d.claims.map(x=>x[0])),gaps:new Set(d.gaps.map(x=>x.id)),places:new Set(d.places.map(x=>x.id)),archives:new Set(d.archives.map(x=>x.id))};
for(const r of [...d.places,...d.timeline]){for(const [key,group] of [['refs','sources'],['claims','claims'],['gaps','gaps'],['places','places'],['archive','archives']])for(const id of (r[key]||'').split(' ').filter(Boolean))assert.ok(idsBy[group].has(id),r.id+': '+id)}
const geo=JSON.parse(fs.readFileSync('places.geojson'));assert.equal(geo.features.length,36);
assert.ok(geo.features.every(f=>f.geometry.type==='Point'&&f.geometry.coordinates[0]>36.4&&f.geometry.coordinates[0]<36.8&&f.geometry.coordinates[1]>35.6&&f.geometry.coordinates[1]<36&&f.properties.coordURL));
assert.ok(d.places.filter(p=>p.kind==='unknown').every(p=>p.lat===null&&p.lon===null));
assert.ok(!geo.features.some(feature=>feature.properties.id==="L39"));
assert.deepEqual(geo.features.find(feature=>feature.properties.id==="L40").geometry.coordinates,[36.58217,35.69633]);
const serjillaPoint=geo.features.find(feature=>feature.properties.id==="L32");
assert.deepEqual(serjillaPoint.geometry.coordinates,[36.5836,35.6708]);
assert.equal(serjillaPoint.properties.coordSource,"S449");
const registration=JSON.parse(fs.readFileSync("ariha-survey-registration.json","utf8"));
assert.equal(registration.fit.matchingPoints.length,23);
const surveyIds=["L31","L51","L52","L53","L54","L55","L56","L57","L58","L59","L60","L61","L43","L44","L45"];
assert.deepEqual(registration.sites.map(site=>site.figureLabel),surveyIds.map((_,i)=>i+1));
const {extent,width,height}=registration.reference;
const degrees=180/Math.PI;
for(const [i,site] of registration.sites.entries()){
 const id=surveyIds[i];
 const feature=geo.features.find(item=>item.properties.id===id);
 assert.equal(d.urbanSurvey[i].placeId,id);
 assert.equal(d.urbanSurvey[i].name,site.name);
 const [x,y]=site.figurePoint;
 const [px,py]=registration.fit.matrix.map(([a,b,c])=>a*x+b*y+c);
 const lon=(extent.xmin+(extent.xmax-extent.xmin)*px/width)/6378137*degrees;
 const lat=Math.atan(Math.sinh((extent.ymax-(extent.ymax-extent.ymin)*py/height)/6378137))*degrees;
 assert.deepEqual(site.location,{lat:Number(lat.toFixed(4)),lon:Number(lon.toFixed(4))});
 assert.deepEqual(feature.geometry.coordinates,[site.location.lon,site.location.lat]);
 assert.equal(feature.properties.state,i===0?"verified":"inferred");
 assert.equal(feature.properties.coordURL,registration.figure.url);
 assert.equal(feature.properties.coordPrecision,4);
 assert.ok(feature.properties.focusZoom>4);
}
assert.equal(d.places.find(place=>place.id==="L21").lat,null);
assert.equal(d.places.find(place=>place.id==="L22").lat,null);
assert.equal(d.places.find(place=>place.id==="L37").lat,null);
for(const id of ["L46","L47","L48","L49"]){
 const place=d.places.find(item=>item.id===id);
 assert.equal(place.lat,null);
 assert.equal(place.lon,null);
 assert.equal(place.state,"indirect");
 assert.ok(!geo.features.some(feature=>feature.properties.id===id));
}
assert.ok(ids('L17').includes('L17'));assert.ok(ids('T07').includes('T07'));assert.ok(ids('كفرلاتا').includes('L03'));assert.ok(ids('الرويحة').includes('L14'));
const v31=parse(header+'G15,no_results,4,ariha_search,3.1\nG01,has_results,7,ariha_search,3.0\n',false,'3.1');assert.equal(v31.total,4);assert.equal(v31.rejected.excluded,1);
console.log('PASS: atlas coordinates, no fabricated geometry, historical references, timeline cross-links and versioned report');
console.log('PASS: dataset counts, 5 normalization pairs, gap links, duplicate name records, field disputes, 7 report checks, no trackers on operator page');

assert.equal(d.evidence.length,124);assert.equal(d.villages.length,11);assert.equal(d.farms.length,14);assert.equal(d.villages.reduce((s,r)=>s+r.households,0),397);assert.equal(d.villages.reduce((s,r)=>s+(r.bachelors??0),0),46);assert.equal(d.villages.reduce((s,r)=>s+r.imams,0),13);assert.equal(d.villages.find(r=>r.id==='V04').bachelors,null);assert.ok(d.evidence.every(r=>r.refs.split(' ').every(id=>idsBy.sources.has(id))));assert.equal(d.claims.find(c=>c[0]==='C22')[5],'verified');assert.ok(ids('بسرفوث').includes('F04'));assert.ok(ids('كفرلاتا').includes('V09'));assert.ok(ids('D09').startsWith('D09'));assert.equal(parse(header+'G16,no_results,2,ariha_search,3.2\n',false,'3.2').total,2);console.log('PASS: evidence catalog, village and farm extraction, total counts, search, source references and 3.2 measurements');

assert.equal(d.latePeople.length,115);assert.equal(d.lateRecords.length,71);assert.equal(d.lateRelations.length,4);assert.equal(d.lateStats.length,25);
assert.ok(d.latePeople.every(p=>d.lateRecords.some(r=>r.id===p.record)&&p.refs.split(' ').every(id=>idsBy.sources.has(id))));
assert.ok(d.lateRelations.every(rel=>[rel.parent,rel.child].every(id=>d.latePeople.some(p=>p.id===id&&p.record===rel.record))));
assert.ok(d.latePeople.find(p=>p.id==="P05").scope.includes("غير مثبتة"));
assert.equal(d.latePeople.find(p=>p.id==="P17").name,"الحاج محمد آغا");
assert.equal(d.latePeople.find(p=>p.id==="P21").refs,"S62 S66 S63");
assert.match(d.latePeople.find(p=>p.id==="P21").name,/^محمد نوري/);
assert.equal(d.latePeople.find(p=>p.id==="P22").role,"مدير الناحية");
assert.ok(d.lateStats.some(r=>r.record==="R09"&&r.scope==="بلدة أريحا"&&r.value.includes("4,670")));
assert.ok(d.lateStats.some(r=>r.record==="R09"&&r.scope==="ناحية أريحا"&&r.value==="90 قرية"));
assert.ok(d.lateStats.some(r=>r.record==="R40"&&r.scope==="بلدة أريحا"&&r.value.includes("4,106")));
assert.ok(d.lateStats.some(r=>r.record==="R40"&&r.scope==="ناحية أريحا"&&r.value==="51 قرية"));
assert.ok(d.lateStats.some(r=>r.record==="R41"&&r.scope==="بلدة أريحا"&&r.value==="653 خانة؛ 4,150 نسمة"));
assert.ok(ids("3724").includes("nfs3724"));assert.ok(ids("محمد نجيب").includes("P11"));assert.ok(ids("أحمد فهمي").includes("P16"));assert.ok(ids("الحكم 191").includes("R01"));
assert.equal(parse(header+'G17,no_results,2,ariha_search,3.3\n').total,2);
console.log('PASS: late Ottoman register, mentions vs identity, relationship and source references, archival search, 3.3 report');

const history=fs.readFileSync("history.html","utf8");
assert.equal(d.articles.length,5);
for(const record of d.articles){
 assert.ok(history.includes(`id="${record.id}"`));
 assert.ok(index.some(r=>r.kind==="articles"&&r.id===record.id&&r.href==="history.html#"+record.id));
 assert.ok(record.text.every(([,refs])=>refs.split(" ").every(id=>idsBy.sources.has(id))));
}
for(let i=1;i<=31;i++){
 const id="A"+String(i).padStart(2,"0");
 assert.equal(search(id,index)[0].href,"archive-access.html#"+id);
}
assert.ok(d.gaps.every(g=>g.reviewLog?.length&&g.lastUpdate===g.reviewLog.at(-1).date));
assert.ok(d.gaps.find(g=>g.id==="G10").refs.includes("S43"));
assert.equal(d.timeline.find(t=>t.id==="T05").refs,"S43 S09");
assert.ok(d.timeline.some(t=>t.id==="T40"&&t.places==="L01"));
const correctionPage=fs.readFileSync("contribute.html","utf8");
assert.ok(correctionPage.includes("form-action &apos;none&apos;"));
assert.ok(correctionPage.includes("connect-src &apos;none&apos;"));
assert.ok(correctionPage.includes("site.js?v="));
assert.doesNotMatch(correctionPage,/\/issues\/new|metrics\.js|cloudflareinsights\.com|private-contribute\.html/);
console.log("PASS: five research articles, source references, archival access cards and saved editorial reviews");

const {readPeriod,matchesPeriod,appendPeriod}=require("./period-filter");
const event=id=>d.timeline.find(t=>t.id===id);
assert.ok(matchesPeriod(event("T28"),readPeriod("١٨٨٠","１８８０".normalize("NFKC"))));
assert.ok(!matchesPeriod(event("T28"),readPeriod("1909","1933")));
assert.ok(matchesPeriod(event("T04"),readPeriod("","",true)));
assert.ok(!matchesPeriod(event("T04"),readPeriod("1100","1500")));
assert.equal(readPeriod("2021","1900").valid,false);
assert.equal(readPeriod("1900x","").valid,false);
const dateLink=new URLSearchParams();
appendPeriod(dateLink,readPeriod("۱۵۳۶","1536"));
assert.equal(dateLink.toString(),"from=1536&to=1536");
assert.ok(event("T08").places.includes("L18"));
assert.equal(d.places.find(p=>p.id==="L18").lat,null);
console.log("PASS: overlapping periods, Arabic years, approximate dates and undetermined geography");

const {filteredSearch}=require("./search-core");
const selected=filteredSearch("عبدالرحيم",index,{kind:"relationships",era:"early",place:"L17",level:"indirect"});
assert.equal(selected.exact.map(r=>r.id).join(","),"K05");
assert.equal(filteredSearch("عبدالرحيم",index,{kind:"relationships",era:"modern"}).exact.length,0);
assert.equal(filteredSearch("",index,{kind:"relationships",level:"pending"}).exact[0].id,"K06");
const reordered=filteredSearch("صباح عليم",index,{kind:"relationships"});
assert.equal(reordered.exact.length,0);
assert.ok(reordered.suggestions.some(r=>r.id==="K05"));
assert.ok(d.relationships.every(r=>r.refs.split(" ").every(id=>idsBy.sources.has(id))));
assert.equal(d.relationships.find(r=>r.id==="K06").level,"pending");
console.log("PASS: filtered Arabic search, separate suggestions and evidence-linked relationships");

const witnesses=fs.readFileSync("witnesses.html","utf8");
assert.equal(d.comparisons.length,99);
assert.deepEqual(Array.from(d.timeline.find(event=>event.id==="T461").gregorianRange),[420,420]);
assert.match(d.evidence.find(record=>record.id==="D118").period,/٤٢٠/);
assert.match(d.claims.find(claim=>claim[0]==="C529")[4],/٤٢٠.*هيليادس.*٣٩٩/);
assert.match(d.lateRecords.find(record=>record.id==="R71").detail,/٣٬٥٨٠.*١٢٣.*٣٬٧٠٣/);
assert.match(d.evidence.find(record=>record.id==="D124").detail,/٢١٨–٣٩٥.*٢٣٢–٤١٦/);
for(const comparison of d.comparisons){
 assert.equal(comparison.sides.length,({W01:3,W02:4,W05:6,W09:3,W10:5,W11:7,W13:4,W14:4,W15:5,W16:11,W17:4,W18:4,W19:4,W20:3,W21:4,W22:3,W23:10,W24:4,W25:4,W27:8,W29:3,W30:6,W31:5,W32:3,W33:5,W35:4,W37:3,W39:8,W40:6,W42:4,W43:3,W44:5,W46:4,W47:5,W48:4,W49:3,W50:13,W52:3,W54:3,W55:4,W56:7,W58:3,W61:3,W62:6,W63:3,W64:3,W65:4,W66:6,W67:5,W68:8,W69:4,W70:3,W71:4,W73:12,W74:6,W75:3,W76:4,W77:3,W78:4,W79:3,W81:3,W82:3,W83:3,W84:3,W85:3,W86:3,W87:5,W88:6,W89:4,W90:8,W91:3,W92:3,W93:3,W94:4,W95:4,W96:3,W97:2,W99:3})[comparison.id]??2);
 assert.ok(comparison.sides.every(([id,locator,status])=>idsBy.sources.has(id)&&locator&&status));
 assert.equal(search(comparison.id,index)[0].href,"witnesses.html#"+comparison.id);
 assert.ok(witnesses.includes('id="'+comparison.id+'"'));
}
assert.ok(witnesses.includes("قراءات قائمة ١٥٣٦"));
assert.ok(witnesses.includes("الأصل غير متاح للمقابلة"));
assert.match(d.comparisons.find(item=>item.id==="W61").direct.S386,/bsb10249440_00092/);
assert.match(d.comparisons.find(item=>item.id==="W62").direct.S387,/fileId=135#page=264$/);
assert.match(d.comparisons.find(item=>item.id==="W62").direct.S416,/fileId=136#page=256$/);
assert.match(d.lateRecords.find(item=>item.id==="R68").url,/130300000015#page=148$/);
assert.match(d.lateRecords.find(item=>item.id==="R63").url,/130200000014#page=146$/);
assert.equal(d.latePeople.find(item=>item.id==="P103").name,"نجيب أفندي");
console.log("PASS: comparison locators, stable citations, and original-access distinctions");

const waqfRegister=d.archives.find(item=>item.id==="tk-kka556");
assert.match(waqfRegister.number,/TKG\. KK\.TTd\.389/);
assert.match(waqfRegister.description,/٩٩٢هـ.*٩٥٧هـ/);
assert.equal(waqfRegister.originalReviewed,false);
assert.match(d.evidence.find(item=>item.id==="D39").limit,/خربة حاس/);
assert.equal(event("T199").level,"indirect");
assert.equal(event("T200").era,"modern");
assert.match(event("T200").description,/العدد المعلن ٣٤٬٠٠٠ مستفيد للمشروع بمجمله/);
assert.ok(d.articles.every(item=>item.text.some(([,refs])=>refs.split(" ").some(id=>Number(id.slice(1))>=255))));
assert.match(d.archives.find(item=>item.id==="tk-kka3").number,/TKG\. KK\.TTd\.75/);
for(const [id,page] of [["td422","٨٩"],["td279","٧٤"],["td280","250"]]){
 const archive=d.archives.find(item=>item.id===id);
 assert.ok(archive.page.includes(page));
 assert.equal(archive.originalReviewed,false);
}
assert.equal(d.evidence.find(item=>item.id==="D42").state,"catalog-only");
assert.equal(d.latePeople.find(item=>item.id==="P68").name,"مختار أفندي");
assert.equal(d.latePeople.find(item=>item.id==="P73").role,"رئيس مجلس البلدية");
assert.match(d.lateRecords.find(item=>item.id==="R02").detail,/عينتاب.*قسم أريحا في الدفتر غير معيّن/);
assert.equal(d.places.find(item=>item.id==="L41").lat,null);
assert.ok(!geo.features.some(feature=>feature.properties.id==="L41"));

const memoryPage=fs.readFileSync("memory.html","utf8");
assert.equal(d.memory.length,9);
for(const item of d.memory){
 assert.equal(search(item.id,index)[0].href,"memory.html#"+item.id);
 assert.ok(memoryPage.includes('id="'+item.id+'"'));
}
assert.ok(memoryPage.includes("ruweiha-1940.jpg")&&memoryPage.includes("ruweiha-2009.jpg"));
assert.ok(memoryPage.includes("Licence Ouverte 2.0")&&memoryPage.includes("CC BY-SA 3.0"));
assert.ok(!memoryPage.includes("<video")&&!memoryPage.includes("<audio"));
assert.ok(d.timeline.some(t=>t.id==="T41"&&t.gregorianRange[0]===1940));
assert.ok(d.timeline.some(t=>t.id==="T42"&&t.gregorianRange[0]===2009));
assert.ok(memoryPage.includes('src="memory-media/ariha-2023.jpg"')&&memoryPage.includes("CC BY-SA 4.0"));
assert.ok(memoryPage.match(/<article class="card" id="M05">.*?<\/article>/s)?.[0].includes("https://syrmh.com/2024/11/02/"));
assert.ok(!memoryPage.includes('src="https://syrmh.com/'));
assert.ok(d.timeline.some(t=>t.id==="T46"&&t.places==="L01"&&t.gregorianRange[0]===2023));
assert.ok(d.timeline.some(t=>t.id==="T47"&&t.level==="indirect"&&t.gregorianRange[0]===1984));
console.log("PASS: licensed image records and external oral-history reference");

assert.equal(d.timeline.find(t=>t.id==="T43").places,"");
assert.equal(d.timeline.find(t=>t.id==="T44").places,"L01");
assert.equal(d.timeline.find(t=>t.id==="T44").gregorianRange[0],2026);
assert.ok(d.articles.find(article=>article.id==="contemporary").refs.includes("S53"));
const censusFact=d.claims.find(claim=>claim[0]==="C27");
assert.equal(censusFact[5],"verified");
assert.equal(censusFact[6],"S54 S55 S56");
assert.equal(d.gaps.find(gap=>gap.id==="G12").status,"resolved");
assert.ok(d.gaps.find(gap=>gap.id==="G12").closureEvidence.includes("TAB07-24"));
assert.equal(d.gaps.find(gap=>gap.id==="G11").status,"resolved");
assert.match(d.gaps.find(gap=>gap.id==="G11").closureEvidence,/ص٦١٦/);
assert.ok(d.sources.find(source=>source.id==="S24").direct.endsWith("#page=566"));
assert.equal(d.timeline.find(item=>item.id==="T45").dateKind,"سنة نشر الدليل");
assert.ok(d.articles.find(article=>article.id==="modern").refs.includes("S54"));
assert.equal(d.claims.find(claim=>claim[0]==="C25")[6],"S61 S24 S71 S97 S102");
assert.match(d.claims.find(claim=>claim[0]==="C67")[4],/١٨٬٠٠٠/);
assert.match(d.timeline.find(item=>item.id==="T38").description,/٩٣٢/);
assert.equal(d.timeline.find(item=>item.id==="T48").places,"L14");
assert.equal(d.timeline.find(item=>item.id==="T51").places,"L01");
assert.deepEqual(Array.from(d.comparisons.find(c=>c.id==="W02").sides,([id])=>id),["S259","S251","S62","S63"]);
assert.deepEqual(Object.fromEntries(d.articles.map(a=>[a.id,a.refs.split(" ").filter(id=>Number(id.slice(1))>=59)])),{
 ancient:["S59","S68","S72","S71","S79","S80","S84","S92","S100","S105","S106","S113","S123","S129","S81","S136","S144","S154","S160","S162","S166","S164","S165","S176","S184","S193","S199","S198","S206","S207","S216","S226","S232","S241","S245","S248","S255","S265","S271","S279","S268","S287","S296","S302","S310","S322","S327","S328","S329","S341","S350","S351","S356","S357","S366","S367","S379","S380","S384","S385","S395","S399","S407","S414","S422","S430","S436","S445","S454","S462","S467","S471","S472","S479","S488","S496","S497","S504","S512","S520","S521","S529","S530","S535","S536","S543"],medieval:["S60","S69","S72","S71","S81","S79","S85","S86","S93","S101","S107","S114","S124","S128","S134","S137","S131","S143","S151","S155","S145","S161","S162","S167","S171","S177","S185","S182","S183","S194","S195","S201","S208","S217","S225","S224","S232","S230","S231","S236","S237","S244","S249","S256","S257","S259","S264","S272","S280","S283","S288","S289","S297","S303","S311","S323","S335","S337","S325","S346","S353","S358","S368","S369","S378","S386","S394","S400","S408","S415","S421","S423","S424","S431","S437","S438","S446","S452","S455","S462","S468","S473","S474","S480","S481","S489","S490","S498","S505","S513","S514","S522","S523","S531","S537","S544","S545"],ottoman:["S61","S62","S63","S66","S67","S76","S71","S74","S75","S78","S87","S88","S89","S94","S95","S96","S104","S108","S112","S115","S121","S116","S117","S118","S122","S126","S127","S130","S135","S138","S146","S147","S142","S143","S150","S152","S157","S158","S172","S173","S174","S175","S180","S181","S189","S191","S190","S202","S209","S210","S211","S218","S219","S223","S224","S229","S235","S250","S251","S252","S253","S258","S259","S262","S263","S267","S273","S274","S275","S281","S282","S290","S291","S292","S295","S298","S304","S305","S306","S312","S313","S153","S314","S315","S319","S320","S316","S324","S321","S330","S333","S334","S340","S338","S339","S352","S347","S348","S349","S359","S360","S361","S370","S371","S372","S381","S383","S387","S388","S389","S393","S396","S406","S401","S409","S410","S411","S416","S417","S425","S429","S432","S439","S440","S447","S453","S459","S460","S461","S465","S466","S475","S482","S483","S485","S484","S491","S492","S499","S500","S506","S507","S511","S515","S524","S532","S538","S546"],modern:["S64","S61","S71","S80","S81","S90","S97","S98","S102","S109","S119","S133","S139","S148","S142","S154","S159","S164","S178","S186","S131","S203","S206","S218","S227","S233","S234","S238","S242","S246","S247","S260","S266","S216","S268","S276","S277","S284","S283","S293","S113","S232","S299","S300","S307","S309","S317","S325","S331","S332","S342","S354","S59","S363","S364","S362","S375","S376","S377","S390","S391","S397","S402","S412","S418","S426","S427","S433","S429","S441","S442","S448","S456","S463","S469","S476","S477","S486","S493","S494","S501","S508","S509","S516","S517","S518","S525","S526","S527","S533","S539","S547"],contemporary:["S65","S70","S77","S82","S91","S99","S103","S110","S111","S120","S125","S131","S132","S140","S137","S141","S145","S149","S156","S142","S163","S168","S169","S170","S179","S187","S196","S197","S205","S214","S220","S221","S222","S228","S226","S232","S239","S240","S243","S249","S261","S269","S255","S270","S278","S285","S286","S294","S301","S308","S318","S326","S336","S343","S344","S345","S355","S365","S373","S374","S382","S392","S398","S403","S404","S405","S413","S419","S420","S428","S434","S443","S444","S450","S449","S451","S457","S458","S464","S470","S478","S487","S495","S502","S503","S510","S519","S528","S534","S540","S541","S542","S548"]
});
assert.equal(d.gaps.find(gap=>gap.id==="G02").status,"partial");
assert.equal(d.gaps.find(gap=>gap.id==="G16").status,"resolved");
assert.equal(d.gaps.find(gap=>gap.id==="G13").status,"resolved");
assert.match(d.gaps.find(gap=>gap.id==="G13").missing,/صفحات مدينة ريحا/);
assert.equal(d.gaps.filter(gap=>gap.status!=="resolved").length,12);
assert.equal(d.gaps.find(gap=>gap.id==="G09").status,"resolved");
assert.equal(d.claims.find(claim=>claim[0]==="C19")[5],"pending");
assert.equal(d.gaps.find(gap=>gap.id==="G07").status,"partial");
assert.match(d.claims.find(claim=>claim[0]==="C126")[4],/٦٤٬٤٦١.*حصة ريحا/);
assert.equal(d.places.find(place=>place.id==="L30").lat,null);
assert.equal(d.timeline.find(event=>event.id==="T95").level,"indirect");
assert.equal(d.sources.find(source=>source.id==="S03").direct,"https://www.devletarsivleri.gov.tr/cdn?fileId=136#page=151");
assert.equal(d.evidence.find(record=>record.id==="D09").state,"linked-scan");
assert.deepEqual(Array.from(d.lateStats.filter(record=>record.record==="R10"),record=>record.value),[
 "7 محلات؛ 862 خانة؛ 4,868 نسمة","6 محلات","59 قرية"
]);
assert.equal(d.candidates.filter(record=>record.originalReviewed).length,0);
assert.equal(d.timeline.find(record=>record.id==="T53").places,"L32");
assert.equal(d.timeline.find(record=>record.id==="T56").period,"٣١ آب ١٨٤٦");
assert.match(d.claims.find(record=>record[0]==="C28")[4],/٢٧.*١٧.*١٩/);
assert.match(d.evidence.find(record=>record.id==="D05").url, /fileId=135#page=153$/);
assert.equal(d.placeCollations.length,21);
assert.equal(search("Q01",index)[0].href,"evidence.html#Q01");
assert.deepEqual(Array.from(d.placeCollations[0].witnesses,witness=>witness[1].split("#page=")[1]),["352","31","309"]);
assert.equal(d.placeCollations.find(record=>record.id==="Q09").witnesses[1],null);
assert.equal(d.archives.find(record=>record.id==="td998").originalReviewed,false);
assert.equal(search("AR10",index)[0].href,"td397.html#AR10");
assert.equal(d.registerSamples.find(record=>record.id==="AR10").candidate,"");
assert.equal(search("P26",index)[0].href,"late-ottoman.html#P26");
assert.equal(d.latePeople.find(record=>record.id==="P26").refs,"S89");
assert.match(d.sources.find(record=>record.id==="S88").direct,/128500000002#page=48$/);
assert.equal(d.places.find(record=>record.id==="L23").lat,null);
assert.match(d.timeline.find(record=>record.id==="T64").period,/٣٨٦/);
assert.deepEqual([535,536,537].map(page=>d.registerRows.filter(row=>row.page===page).length),[23,25,7]);
assert.equal(d.registerSamples.find(reading=>reading.candidate==="N001").row,"A535-L01");
assert.equal(d.candidates.find(record=>record.key==="N001").originalReviewed,false);
assert.equal(d.registerRows.find(row=>row.id==="A537-L07").pdfPage,150);
assert.equal(fs.readFileSync("td397-rows.csv","utf8").trim().split(/\r?\n/).length,73);
assert.match(d.sources.find(record=>record.id==="S97").direct,/#page=319$/);
assert.equal(d.registerSamples.find(record=>record.id==="AR04").row,"A537-L02");
const readingsCsv=fs.readFileSync("td397-readings.csv","utf8");
assert.equal(readingsCsv.trim().split(/\r?\n/).length,d.registerSamples.length+1);
const newReadings=d.registerSamples.slice(-19);
assert.deepEqual(Array.from(newReadings, record=>record.id),["AR18","AR19","AR20","AR21","AR22","AR23","AR24","AR25","AR26","AR27","AR28","AR29","AR30","AR31","AR32","AR33","AR34","AR35","AR36"]);
assert.ok(newReadings.every(record=>!record.candidate&&readingsCsv.includes(record.id)));
assert.equal(d.registerSamples.find(record=>record.id==="AR04").reading,"عبد…");
assert.equal(d.registerSamples.find(record=>record.id==="AR09").column,"الموضع الثامن من اليمين");
assert.equal(search("AR35",index)[0].level,"pending");
assert.equal(search("AR36",index)[0].level,"pending");
assert.equal(d.registerSamples.find(record=>record.id==="AR36").row,"A537-L02");
assert.equal(search("AR27",index)[0].href,"td397.html#AR27");
assert.match(event("T327").description,/٧٬٠٤٢.*٢٣٣–٤٢٩/);
assert.equal(event("T326").level,"inferred");
assert.deepEqual([575,576].map(page=>d.registerRows.filter(row=>row.page===page).length),[10,7]);
assert.equal(d.registerRows.find(row=>row.id==="A576-L01").pdfPage,131);
assert.deepEqual(Array.from(search("AR28",index)[0].places),["L04"]);
assert.deepEqual(Array.from(search("AR31",index)[0].places),["L03"]);
assert.equal(search("AR28",index)[0].level,"pending");
assert.match(event("T333").description,/١٢ رجب ٨٢٣هـ.*٨ تموز ١٩٠٩/);
assert.equal(d.latePeople.find(person=>person.id==="P110").name,"يحيى أفندي");
assert.equal(d.comparisons.find(record=>record.id==="W09").sides[0][0],"S102");
assert.equal(search("S102",index)[0].href,"sources.html#S102");
assert.equal(d.timeline.find(record=>record.id==="T78").places,"L26");
assert.equal(d.timeline.find(record=>record.id==="T24").places,"L01 L26");
assert.equal(d.places.find(record=>record.id==="L26").lat,null);
assert.equal(d.evidence.find(record=>record.id==="D13").category,"original-map");
assert.equal(d.timeline.find(record=>record.id==="T80").places.split(" ").length,11);
assert.ok(d.timeline.find(record=>record.id==="T80").places.split(" ").includes("L40"));
assert.deepEqual(Array.from(d.comparisons.find(record=>record.id==="W10").sides, side=>side[0]),
 ["S105","S100","S106","S84","S296"]);
assert.match(d.sources.find(record=>record.id==="S112").direct,/#page=116$/);
assert.deepEqual(Array.from(d.comparisons.find(record=>record.id==="W11").sides, side=>side[0]),
 ["S32","S29","S30","S31","S109","S439","S440"]);
assert.equal(d.timeline.find(record=>record.id==="T57").refs,"S74 S116 S117 S118 S75");
assert.match(d.sources.find(record=>record.id==="S121").direct,/#page=348$/);
assert.equal(d.timeline.find(record=>record.id==="T85").places,"L01 L27");
assert.equal(new URL(d.sources.find(record=>record.id==="S102").direct).searchParams.get("pg"),"PA616");
assert.match(d.sources.find(record=>record.id==="S23").direct,/#page=119$/);
assert.deepEqual(Array.from(d.comparisons.find(record=>record.id==="W12").sides,side=>side[0]),["S76","S122"]);
assert.equal(d.timeline.find(record=>record.id==="T87").places,"L26");
assert.equal(d.gaps.find(gap=>gap.id==="G08").status,"partial");
assert.match(d.claims.find(record=>record[0]==="C67")[4],/٦٠ × ٣٠٠ × ٢ = ٣٦٬٠٠٠/);
assert.match(d.claims.find(record=>record[0]==="C119")[4],/٦٠٠ و٥٢٥ و٥٠٠/);
assert.equal(d.claims.find(record=>record[0]==="C122")[5],"inferred");
assert.match(d.sources.find(record=>record.id==="S130").direct,/#page=13$/);
assert.ok(fs.readFileSync("family-mufti.html","utf8").includes("الحاج مصطفى أفندي"));
assert.equal(d.evidence.find(record=>record.id==="D14").category,"reference-map");
assert.equal(d.places.find(record=>record.id==="L29").lat,null);
assert.equal(d.timeline.find(record=>record.id==="T91").places,"L03");
assert.match(memoryPage,/<figure class="memory-photo" id="M07">.*?kafr-lata-1940\.jpg.*?Licence Ouverte 2\.0/s);
console.log("PASS: recent education and judiciary reports retain their geographic scope");
console.log("PASS: 2004 census is sourced by administrative scope and the 1906 guide is dated by publication");
console.log("PASS: all five period articles link to the collated source records and retain the geographic scope");

const urbanPage=fs.readFileSync("evidence.html","utf8");
assert.deepEqual(Array.from(d.urbanSurvey,item=>item.number),Array.from({length:21},(_,i)=>i+1));
for(const entry of d.urbanSurvey){
 assert.ok(urbanPage.includes('id="'+entry.id+'"'));
 assert.equal(search(entry.id,index)[0].href,"evidence.html#"+entry.id);
 if(entry.placeId)assert.ok(urbanPage.includes('href="map.html#'+entry.placeId+'">'+entry.name+'</a>'));
}
assert.match(d.urbanSurvey[12].name,/خان السوق/);
assert.equal(d.claims.find(item=>item[0]==="C136")[5],"inferred");
assert.equal(d.gaps.find(item=>item.id==="G10").status,"partial");
assert.equal(d.timeline.find(item=>item.id==="T106").places,"L01");
console.log("PASS: numbered urban survey, cautious attribution of the minaret, and scoped archival station announcement");

assert.match(d.lateRecords.find(record=>record.id==="R21").detail,/٥٠٬٠٠٠ قرش.*٥٠ قرش/);
assert.equal(d.latePeople.find(person=>person.id==="P30").record,"R20");
assert.equal(d.archives.find(record=>record.id==="mhm73").originalReviewed,false);
assert.equal(d.places.find(place=>place.id==="L34").lat,null);
assert.ok(ids("أورم الجوز").includes("L34"));
assert.ok(ids("محمد بن إبراهيم العاري").includes("P33"));
assert.ok(ids("ذيب بن محمد بن ذيب بن قاسم").includes("P35"));
assert.equal(d.sources.find(source=>source.id==="S174").workKey,d.sources.find(source=>source.id==="S175").workKey);

assert.equal(d.lateRecords.find(record=>record.id==="R24").state,"facsimile");
assert.match(d.claims.find(claim=>claim[0]==="C177")[4],/١٢٠٨هـ.*١١٠٨هـ.*١١٣٤هـ/);
assert.equal(d.evidence.find(record=>record.id==="D23").url.split("#").at(-1),"page=158");
assert.equal(d.relationships.find(record=>record.id==="K07").level,"indirect");
assert.ok(ids("إسماعيل بن محمد بن إبراهيم العاري").includes("P36"));
assert.match(d.timeline.find(record=>record.id==="T135").period,/٢ كانون الأول.*٣ منه/);
console.log("PASS: inspected biographies, dated readings, epigraphic plate, family links and contemporary date variants");

const muftiPage=fs.readFileSync("family-mufti.html","utf8");
assert.deepEqual(Array.from(d.muftiAppointments,entry=>entry.person),["P38","P39","P40","P41","P42"]);
assert.ok(d.muftiAppointments.every(entry=>muftiPage.includes('href="late-ottoman.html#'+entry.person+'"')));
assert.ok(ids("أحمد ديب").includes("P40"));
assert.match(d.lateRecords.find(record=>record.id==="R28").locator,/٥٦أ.*١٤٣/);
assert.match(d.lateRecords.find(record=>record.id==="R31").locator,/٤٨ب.*١١٥/);
assert.equal(d.lateRecords.find(record=>record.id==="R30").state,"archive-scan");
assert.equal(d.archives.find(record=>record.id==="mesihat-mufti-35-36").originalReviewed,false);
assert.equal(d.relationships.find(record=>record.id==="K08").level,"indirect");
assert.equal(d.gaps.find(record=>record.id==="G05").status,"partial");
assert.equal(d.places.find(record=>record.id==="L33").lat,null);
assert.match(d.timeline.find(record=>record.id==="T80").description,/Kafer Nadjd/);
assert.equal(d.timeline.find(record=>record.id==="T148").refs,"S196");
assert.equal(d.timeline.find(record=>record.id==="T149").period,"٢٢ أيار ٢٠٢٢م");
console.log("PASS: separate mufti appointments and rank, precise register locators, and dated water records");

const kafrNajd=geo.features.find(feature=>feature.properties.id==="L35");
assert.deepEqual(kafrNajd.geometry.coordinates,[36.58876415,35.823417416]);
assert.equal(kafrNajd.properties.coordSource,"S203");
assert.match(kafrNajd.properties.coordState,/C6608/);
assert.ok(!geo.features.some(feature=>feature.properties.id==="L33"));
assert.ok(ids("C6608").includes("L35"));
assert.match(d.comparisons.find(record=>record.id==="W23").finding,/معر تاريخ/);
assert.equal(d.claims.find(record=>record[0]==="C195")[5],"inferred");
assert.match(d.claims.find(record=>record[0]==="C197")[4],/٣٠ قنطارًا وحاصل ١٨٬٠٠٠/);
assert.equal(d.gaps.find(gap=>gap.id==="G08").status,"partial");
assert.match(d.timeline.find(record=>record.id==="T153").description,/محطة المسطومة/);
console.log("PASS: separate village geometry, tentative Olba identification, comparative oil counts, and reporting dates");

assert.match(d.sources.find(s=>s.id==="S206").direct,/0333_0000$/);
assert.match(d.timeline.find(t=>t.id==="T160").description,/Kafrandjid/);
assert.equal(d.claims.find(c=>c[0]==="C202")[5],"inferred");
const nahlaFamily=d.relationships.find(r=>r.id==="K09");
assert.deepEqual(Array.from(nahlaFamily.links,link=>link[0].split("#")[1]),["P46","P47","P48","P49"]);
assert.match(nahlaFamily.description,/٩٥٠هـ.*٩٥٣هـ.*٩٨٩هـ/);
assert.equal(d.latePeople.find(p=>p.id==="P51").role,"مفتٍ في إمبابة");
assert.match(d.timeline.find(t=>t.id==="T162").description,/١٤٤، ص١٢٦/);
const sergillaBath=d.timeline.find(item=>item.id==="T163");
assert.deepEqual(Array.from(sergillaBath.gregorianRange),[473,473]);
assert.equal(sergillaBath.places,"L32");
assert.equal(d.sources.find(item=>item.id==="S216").workKey,"S80");
assert.equal(d.sources.find(item=>item.id==="S223").workKey,"S38");
assert.match(d.sources.find(item=>item.id==="S38").detail,/ص١١، قسم التعريف/);
assert.match(d.lateRecords.find(item=>item.id==="R01").locator,/ص68–69/);
for(const id of ["L36","L37"]){
 const fountain=d.places.find(item=>item.id===id);
 assert.equal(fountain.lat,null);
 assert.equal(fountain.state,"indirect");
 assert.equal(fountain.refs,id==="L36"?"S218":"S218 S429");
}
const novemberOpening=d.timeline.find(item=>item.id==="T169");
assert.equal(novemberOpening.places,"L30");
assert.match(novemberOpening.description,/مقطع إدلب–المسطومة.*مؤقتة/);
assert.match(d.lateRecords.find(item=>item.id==="R01").limit,/رقم حفظ دفتر الأوامر الحالي قيد البحث/);
const muayyad=d.timeline.find(event=>event.id==="T170");
assert.deepEqual(Array.from(muayyad.gregorianRange),[1420,1420]);
assert.equal(muayyad.level,"indirect");
assert.match(muayyad.description,/Arbiḥā.*٤٣٠–٤٣٥/);
assert.match(d.gaps.find(gap=>gap.id==="G07").missing,/صورة الأسطر ٤٣٠–٤٣٥/);
assert.equal(d.sources.find(source=>source.id==="S225").workKey,"S217");
assert.match(d.comparisons.find(item=>item.id==="W36").sides[1][4],/تعيينًا مستقلًا/);
assert.equal(d.archives.find(item=>item.id==="halep-sicil6").originalReviewed,false);
assert.equal(d.latePeople.find(item=>item.id==="P54").record,"R35");
assert.match(d.lateRecords.find(item=>item.id==="R36").locator,/ص١٠٦، الوثيقة ٥٠٢/);
assert.equal(d.timeline.find(item=>item.id==="T176").gregorianRange,null);
assert.match(d.claims.find(item=>item[0]==="C226")[4],/مدخل ٣٥٢.*الفهرس المطبوع/);
assert.equal(d.evidence.find(item=>item.id==="D29").url.split("#").at(-1),"page=5");
assert.match(d.timeline.find(item=>item.id==="T177").period,/٦٩٤هـ/);
assert.equal(d.sources.find(item=>item.id==="S114").workKey,d.sources.find(item=>item.id==="S225").workKey);
assert.match(d.timeline.find(t=>t.id==="T161").description,/سبعة آبار.*ثلاث مجموعات/);
console.log("PASS: Feissel page locator, Nahla generations and waqf sequence, and census and water reports");
assert.deepEqual(Array.from(d.lateStats.filter(record=>record.record==="R43"),
 record=>[record.scope,record.value]),[
 ["بلدة أريحا","653 خانة"],["أريحا مع القرى","15,331 نسمة"],["قضاء إدلب","47,315 نسمة"]
]);
assert.equal(d.sources.find(source=>source.id==="S275").workKey,"S274");
assert.deepEqual(Array.from(d.comparisons.find(entry=>entry.id==="W51").sides,([id])=>id),["S272","S257"]);
assert.match(d.evidence.find(record=>record.id==="D51").url,/hal-02519639/);
const riha544=d.archives.find(record=>record.id==="td544");
assert.match(riha544.page,/نفس ريحا ص٣٣/);
assert.equal(riha544.originalReviewed,false);
assert.match(d.evidence.find(record=>record.id==="D58").url,/#page=221$/);
assert.equal(d.places.find(record=>record.id==="L41").lat,null);
assert.equal(event("T219").level,"inferred");
assert.equal(event("T221").level,"indirect");
assert.match(event("T229").description,/٤٢٬٧٦٢.*٤٢٬٧٢٢/);
assert.equal(d.latePeople.find(item=>item.id==="P78").record,"R46");
assert.equal(d.lateStats.find(item=>item.record==="R47").value,"653 خانة؛ 4,150 نسمة");
assert.match(d.evidence.find(item=>item.id==="D61").url,/#page=146$/);
assert.match(d.evidence.find(item=>item.id==="D63").url,/#page=205$/);
assert.match(event("T229").description,/٩٢٠.*٩٦٠.*٤٢٬٧٦٢/);
assert.match(d.comparisons.find(item=>item.id==="W52").direct.S01,/#page=56$/);
assert.match(d.claims.find(item=>item[0]==="C102")[4],/CIG 4455/);
assert.equal(event("T234").gregorianRange,null);
assert.match(event("T235").description,/٥٢٤هـ/);
assert.match(fs.readFileSync("archive-access.html","utf8"),/TEZ 956\.101531 DAĞh/);
assert.equal(d.evidence.find(item=>item.id==="D67").state,"catalog-only");
assert.match(event("T237").description,/٢٩٬٥٢٠ مترًا مكعبًا للمشروع|٢٩٬٥٢٠ مترًا مكعبًا من مياه الشرب للمشروع/);
assert.match(event("T238").description,/الحجرة اليسرى.*٣٨٦م/);
assert.match(event("T239").description,/عمل معرة النعمان.*عمل ريحا/);
assert.match(d.comparisons.find(item=>item.id==="W53").sides[0][4],/٨٬٧٩٢/);
assert.equal(d.lateStats.find(item=>item.record==="R48").value,"653 خانة؛ 4,150 نسمة");
assert.equal(d.latePeople.find(item=>item.id==="P79").scope,"قضاء إدلب");
assert.equal(d.sources.find(item=>item.id==="S307").accessCode,"partial");
assert.equal(d.evidence.find(item=>item.id==="D72").state,"text-only");
assert.ok(search("4 H 172",index).some(item=>item.href==="archive-access.html#A32"));
assert.ok(search("طلعت 2083",index).some(item=>item.href==="archive-access.html#A37"));
assert.equal(d.sources.find(item=>item.id==="S432").accessCode,"partial");
assert.match(d.sources.find(item=>item.id==="S459").direct,/AAlexandrina-094127.*#page=46$/);
assert.match(d.claims.find(item=>item[0]==="C120")[4],/١٣٠٦هـ/);
assert.equal(d.lateRecords.find(item=>item.id==="R70").state,"facsimile");
assert.ok(search("431/18989",index).some(item=>item.href==="archive-access.html#A39"));
assert.equal(d.claims.find(item=>item[0]==="C417")[5],"indirect");
assert.ok(search("R60 n° 76",index).some(item=>item.href==="archive-access.html#A38"));
assert.ok(filteredSearch("R60 76",index,{kind:"access"}).suggestions.some(item=>item.href==="archive-access.html#A38"));
assert.equal(d.sources.find(item=>item.id==="S440").accessCode,"partial");
assert.match(d.comparisons.find(item=>item.id==="W74").direct.S437,/#page=396$/);
assert.equal(d.timeline.find(item=>item.id==="T167").places,"L01 L53");
assert.equal(d.timeline.find(item=>item.id==="T368").places,"L01");
assert.ok(search("حمام الجمعة",index).some(item=>item.href==="map.html#L53"));
assert.ok(search("الحمام الريحاوي",index).some(item=>item.href==="map.html#L53"));
assert.equal(d.archives.filter(item=>item.id==="nfs3727").length,1);
assert.equal(d.archives.find(item=>item.id==="nfs3727").originalReviewed,false);
assert.ok(search("NFS.d 3727",index).some(item=>item.href==="archive-access.html#A02"));
assert.match(d.timeline.find(item=>item.id==="T32").period,/٢٠ رجب.*١٢ شوال/);
assert.equal(d.timeline.find(item=>item.id==="T32").level,"indirect");
assert.match(d.comparisons.find(item=>item.id==="W74").direct.S446,/#page=345$/);
assert.match(event("T244").description,/٨ آب ٢٠١٧.*توصية بنقلها/);
assert.equal(d.sources.find(source=>source.id==="S319").workKey,"S314");
assert.equal(d.comparisons.find(item=>item.id==="W54").sides[1][0],"S319");
assert.match(event("T247").description,/٢٬٢٥٠.*اختلاف رسم الاسمين/);
assert.equal(d.archives.find(item=>item.id==="td125").originalReviewed,false);
assert.match(d.lateRecords.find(item=>item.id==="R50").locator,/١٨٠/);
assert.equal(d.lateRecords.find(item=>item.id==="R50").state,"text");
assert.equal(d.latePeople.find(item=>item.id==="P81").name,"موسى فهمي أفندي");
assert.match(d.lateStats.find(item=>item.record==="R51").value,/650.*4,670/);
assert.equal(d.evidence.find(item=>item.id==="D80").state,"catalog-only");

assert.match(event("T249").period,/١٣١٧هـ/);
assert.match(d.sources.find(source=>source.id==="S314").direct,/131700000027#page=245$/);
assert.match(d.evidence.find(item=>item.id==="D81").url,/131700000027#page=1$/);
assert.equal(d.sources.find(source=>source.id==="S320").workKey,"S314");
assert.match(event("T254").description,/عز الدين أفندي/);
assert.match(d.comparisons.find(item=>item.id==="W50").direct.S321,/#page=272$/);
assert.equal(event("T257").level,"indirect");
assert.match(event("T257").description,/١٠٤٠، ص٨٧٥.*٤٥٤ ص٤١١.*٤٩٣ ص٤٧٧/s);
assert.equal(event("T258").level,"indirect");
assert.match(event("T259").description,/تسعى إلى إنشاء محطة أرشفة في دائرة أريحا/);

assert.match(d.evidence.find(item=>item.id==="D84").detail,/BZ\.1955\.18.*BZ\.1924\.5/);
assert.match(d.evidence.find(item=>item.id==="D85").detail,/Aïn el Aarouss/);
assert.match(event("T261").description,/تحرير حلب ٩٣، ص٥٧٨/);
const [incoming,outgoing]=["P88","P89"].map(id=>d.latePeople.find(item=>item.id===id));
assert.equal(incoming.name,outgoing.name);
assert.notEqual(incoming.role,outgoing.role);
assert.equal(incoming.record,"R55");
assert.match(d.archives.find(item=>item.id==="i-duit-45-108").number,/45\/108/);
assert.match(event("T266").description,/مركز أريحا يضم عشرة أجهزة/);

const ainLaruz = geo.features.find(feature=>feature.properties.id==="L42");
assert.deepEqual(ainLaruz.geometry.coordinates,[36.445633517,35.688444674]);
assert.equal(ainLaruz.properties.coordSource,"S342");
assert.ok(!geo.features.some(feature=>feature.properties.id==="L25"));
assert.match(event("T268").description,/سبع محلات و٧١٥ خانة.*البازار، والبيانية، والجامع الكبير، والشيخ دويك، والشيخ عبس، والشيباني/);
assert.match(d.evidence.find(item=>item.id==="D87").url,/132100000031#page=311$/);
assert.match(d.comparisons.find(item=>item.id==="W50").direct.S339,/#page=308$/);
assert.match(event("T272").description,/٢٬٦٨٧ نسمة في ٤١٦ أسرة/);
assert.equal(event("T273").level,"indirect");

const yearbookRoles=d.latePeople.filter(item=>["R59","R60","R61"].includes(item.record));
assert.deepEqual(Array.from(yearbookRoles.filter(item=>item.name==="محمد نوري أفندي"),item=>item.role),[
 "نائب القضاء","نائب القضاء","مفتي القضاء"
]);
assert.match(d.comparisons.find(item=>item.id==="W58").direct.S349,/132400000034#page=288$/);
assert.match(d.comparisons.find(item=>item.id==="W05").direct.S348,/132300000033#page=321$/);
assert.match(event("T278").description,/الجنوب الشرقي/);
assert.match(event("T279").description,/الجنوب الغربي/);
assert.equal(event("T282").places,"L14");
assert.equal(event("T283").level,"indirect");

assert.match(event("T284").description,/٦٧٣.*الباب الغربي.*٦٧٤.*المدفن/);
assert.match(event("T285").description,/٤٤٤.*٣٩٦م/);
assert.match(d.comparisons.find(item=>item.id==="W60").direct.S359,/#page=131$/);
assert.match(d.comparisons.find(item=>item.id==="W60").direct.S360,/#page=130$/);
assert.equal(event("T288").places,"L03 L04");
assert.equal(d.sources.find(item=>item.id==="S361").accessCode,"partial");
assert.equal(event("T293").places,"L26");

assert.match(d.claims.find(item=>item[0]==="C16")[4],/باشخانة.*بيع رؤوس الذبائح/);
assert.match(d.sources.find(item=>item.id==="S368").direct,/#page=367$/);
assert.match(d.evidence.find(item=>item.id==="D97").url,/i-37-001[.]jpg$/);
assert.match(d.evidence.find(item=>item.id==="D98").url,/i-37-002[.]jpg$/);
assert.match(event("T303").description,/١٩٨٤.*١٩٨١/);
assert.equal(event("T301").places,"L26");

assert.match(d.sources.find(item=>item.id==="S09").direct,/p-389$/);
assert.equal(d.sources.find(item=>item.id==="S499").accessCode,"partial");
assert.equal(event("T424").level,"indirect");
assert.equal(d.archives.find(item=>item.id==="halep-timar-616").originalReviewed,false);
assert.match(d.evidence.find(item=>item.id==="D98").detail,/Нахли.*Нахлая/);
assert.match(d.evidence.find(item=>item.id==="D108").url,/#page=6$/);

const directoryRows = index.filter(row=>row.id.startsWith("AD1952-"));
assert.equal(directoryRows.length,50);
assert.ok(directoryRows.every(row=>row.eras.length===1 && row.eras[0]==="modern"));
assert.equal(directoryRows.find(row=>row.id==="AD1952-49").title,"نحلة");
assert.equal(directoryRows.find(row=>row.id==="AD1952-50").title,"نحليا");
assert.ok(directoryRows.every(row=>row.href==="map.html#"+row.id));
assert.match(d.evidence.find(item=>item.id==="D110").url,/#page=161$/);
assert.equal(d.archives.find(item=>item.id==="halep-ahkam-5").originalReviewed,false);
assert.equal(d.sources.find(item=>item.id==="S506").accessCode,"indirect");

const administrativeComparison = index.filter(row=>row.id.startsWith("AC1952-"));
assert.equal(administrativeComparison.length,94);
assert.ok(administrativeComparison.every(row=>row.href==="map.html#"+row.id && row.eras.includes("modern")));
assert.ok(ids("حيلا").includes("AC1952-01-1"));
assert.ok(ids("المسطومة").includes("AC1952-39-0"));
assert.match(event("T441").description,/المسطومة وفيلون وعين شيب ومرتين في ناحية مركز إدلب/);
assert.match(event("T443").description,/دير سنبل في إحسم وشنان في مركز أريحا/);
assert.match(event("T450").description,/٥٥٬٨٣٧.*٢٨٬٤٨١.*٢٧٬٣٥٦/);
assert.match(event("T451").description,/١٢٬٩٤٤.*٦٬٦٥٤.*٦٬٢٩٠.*٢٬١٧٩/);
assert.equal(d.sources.find(source=>source.id==="S527").accessCode,"indirect");
assert.ok(index.some(row=>row.id==="A43" && row.href==="archive-access.html#A43"));
assert.match(d.evidence.find(item=>item.id==="D113").url,/page\/n498\//);
assert.match(event("T449").description,/زاوية البارة.*زاوية الباب/);
assert.match(event("T457").description,/بديتا.*١٠٧أ/);
assert.match(d.sources.find(source=>source.id==="S529").direct,/pageId=T1_129$/);
assert.match(d.sources.find(source=>source.id==="S530").direct,/pageId=T1_146$/);
const referenceBoundaries=JSON.parse(fs.readFileSync("ariha-subdistrict-boundaries.geojson","utf8"));
assert.deepEqual(referenceBoundaries.features.map(item=>item.properties.adm3_srcid),
 ["SY070500","SY070501","SY070502","SY070000"]);
assert.ok(referenceBoundaries.features.every(item=>item.geometry.type==="MultiPolygon"&&item.geometry.coordinates.length));
const atlasHtml=fs.readFileSync("map.html","utf8");
const embeddedBoundaries=JSON.parse(atlasHtml.match(/id="mapBoundaryData" type="application\/json">([^<]+)/)[1]);
assert.deepEqual(embeddedBoundaries.map(item=>item.polygons),
 referenceBoundaries.features.map(item=>item.geometry.coordinates));
const communityIndex=index.filter(row=>row.id.startsWith("OC2004-")||row.id.startsWith("OC2018-"));
assert.equal(communityIndex.length,84);
assert.equal(communityIndex.filter(row=>row.id.startsWith("OC2018-")).length,7);
assert.ok(ids("C6715").includes("OC2018-C6715"));
assert.match(event("T464").description,/٢٣٤–٤٢٥.*٨٧٧/);
assert.match(event("T466").description,/العمران.*العنوان/);
const communityCsv=fs.readFileSync("ariha-community-code-comparison.csv","utf8").trim().split("\n");
assert.equal(communityCsv.length,86);
assert.ok(communityCsv.some(row=>row.includes("السد")&&row.includes("بلا مقابل معيّن")));
