"""Static publishing. Run from the repository root with python3 build.py."""
from model import *
from ariha_articles import render_articles
from record_relationships import render_relationships
from search_facets import search_metadata
from witness_comparison import render_witnesses
from local_memory import render_memory
from register_positions import render_register_positions
from access_guide import records as access_records
from park_and_landscape import PARK_SECTION, render_park_summary
from bauda_register_and_road import render_bauda_park
from ariha_admin_1952 import DIRECTORY_SECTION, directory_rows, export_directory, render_directory
from ariha_admin_boundaries import BOUNDARIES_SECTION, render_boundary_layer, render_boundary_section
from ariha_census_comparison import SECTION as CENSUS_SECTION, comparison_rows, export_comparison, render_comparison
from ariha_community_codes import community_records, export_community_codes, render_community_codes
from fiscal_subtotals_and_landscape import REVENUE_GROUPS, SUM_LIMIT
import html, re, urllib.parse
def e(s):return html.escape(str(s if s is not None else ''),quote=True)
def js(s):return json.dumps(s,ensure_ascii=False,separators=(',',':')).replace('</',r'<\/')
URL='https://dr1abooda-svg.github.io/ariha-history/'
GITHUB='https://github.com/dr1abooda-svg/ariha-history'
nav=[('index.html','الرئيسية'),('history.html','تاريخ أريحا'),('memory.html','الذاكرة المصوّرة'),('sources.html','المصادر'),('archive-access.html','دليل الوصول'),('evidence.html','الوثائق والخرائط'),('witnesses.html','مقارنة الشواهد'),('archives.html','الدفاتر'),('late-ottoman.html','السجلات المتأخرة'),('names.html','الأسماء'),('families.html','الأسر'),('relationships.html','العلاقات'),('claims.html','المعلومات'),('map.html','الخريطة'),('timeline.html','الخط الزمني'),('research.html','الفجوات'),('updates.html','التحديثات')]
paths=[]
def link(url,label,cls=''):
 return f'<a href="{e(url)}"'+(f' class="{e(cls)}"' if cls else '')+f'>{e(label)}</a>'
def ext(url,label):return f'<a href="{e(url)}" target="_blank" rel="noopener noreferrer" data-external="1">{e(label)} ↗</a>'
def refs(ids):
 return '<div class="refs">'+''.join(link(f'sources.html#{i}',i+' · '+sources[i]['title'].split(' — ')[0],'ref') for i in ids.split())+'</div>'
def gaplinks(ids):return '<div class="refs">'+''.join(link('research.html#'+i,i+' · '+gaps[i]['title'],'ref') for i in ids)+'</div>'
def claimlinks(ids):return '<div class="refs">'+''.join(link('claims.html#'+i,i+' · '+claims[i][3],'ref') for i in ids)+'</div>'
def badge(level):return f'<span class="badge {e(level)}">{e(d["levels"][level][0])}</span>'
def access(s):return '<span class="badge '+s['accessCode']+'">'+e(d['accessLabels'][s['accessCode']])+'</span>'
def copybtn(text):return f'<button type="button" data-copy="{e(text)}" class="quiet">نسخ الاستشهاد</button>'
def correction(id):return link('contribute.html#'+id,'اقتراح تصحيح','quiet')
def sourcecite(s):return f'{s["title"]}، {s["detail"]}، {s["direct"] if s.get("direct") else s["url"]} | {URL}sources.html#{s["id"]} | أرشيف أريحا v{version}، {date}'
def heading(title,desc='',kicker='أرشيف أريحا'):
 return f'<div class="page-intro"><div class="eyebrow">{e(kicker)}</div><h1>{e(title)}</h1><p>{e(desc)}</p></div>'
def section(title,body,id='',desc=''):
 return f'<section class="block"'+(f' id="{e(id)}"' if id else '')+f'><div class="section-head"><div><h2>{e(title)}</h2>'+ (f'<p>{e(desc)}</p>' if desc else '')+'</div></div>'+body+'</section>'
def notice(title,body,kind='note'):return f'<aside class="callout {kind}"><strong>{e(title)}</strong><p>{body}</p></aside>'
def card(title,body,id='',attrs='',eyebrow='',cls=''):
 return f'<article class="card {cls}"'+(f' id="{e(id)}"' if id else '')+f' {attrs}>'+ (f'<div class="eyebrow">{e(eyebrow)}</div>' if eyebrow else '')+f'<h3>{title}</h3>{body}</article>'
def grid(cards):return '<div class="grid">'+''.join(cards)+'</div>'
def options(items):return ''.join(f'<option value="{e(v)}">{e(label)}</option>' for v,label in items)
def select(id,label,items,empty=True):return f'<label>{e(label)}<select id="{id}">'+('<option value="">الكل</option>' if empty else '')+options(items)+'</select></label>'
def searchbox(id,label,ph='اسم أو رقم أو كلمة'):
 return f'<label class="search-field">{e(label)}<input id="{id}" type="search" autocomplete="off" placeholder="{e(ph)}"></label>'
def controls(scope,extra='',desc=''):
 return f'<form class="filters" id="filterForm" data-scope="{scope}">'+searchbox('filterQ','بحث في هذا القسم')+extra+'<div class="buttons"><button type="submit" class="primary">بحث</button><button type="button" id="resetFilters">مسح الفلاتر</button><button type="button" id="exportFiltered">CSV مطابق للتصفية</button></div></form><p id="filterCount" class="status" role="status"></p>'+ (f'<p class="muted">{e(desc)}</p>' if desc else '')
def period_controls():
 return ('<fieldset class="period-fields"><legend>التصفية بالسنوات الميلادية</legend>'
         '<label>من سنة<input id="periodFrom" inputmode="numeric" maxlength="4" size="6"></label>'
         '<label>إلى سنة<input id="periodTo" inputmode="numeric" maxlength="4" size="6"></label>'
         '<label class="check"><input type="checkbox" id="periodUndated">بلا مدى ميلادي محدد</label>'
         '<p id="periodError" class="muted" role="status"></p></fieldset>')

def attrs(kind,txt,values={}):
 return f'data-entry="{kind}" data-search="{e(txt)}" '+' '.join(f'data-{k}="{e(v)}"' for k,v in values.items())
def table(headers,rows,caption):
 return f'<div class="table-wrap" tabindex="0" role="region" aria-label="{e(caption)}"><table><caption>{e(caption)}</caption><thead><tr>'+''.join(f'<th scope="col">{e(h)}</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def page(path,title,desc,body,navkey=None,analytics=True,exclude=False):
 if not exclude:paths.append(path)
 if path in ('late-ottoman.html','evidence.html','archives.html'):
  marker='</div>'
  pos=body.find(marker,body.find('<h1>'))
  if pos>=0:body=body[:pos+len(marker)]+notice('دليل الوصول إلى الأصول',link('archive-access.html','أماكن حفظ الوثائق وأرقامها وروابطها')+' · '+link('archive-access.html#request-templates','نماذج الطلب'))+body[pos+len(marker):]
 csp = '<meta http-equiv="Content-Security-Policy" content="default-src &apos;self&apos;; connect-src &apos;none&apos;; object-src &apos;none&apos;; base-uri &apos;none&apos;; form-action &apos;none&apos;">' if not analytics else ''
 canonical=URL+('' if path=='index.html' else path)
 menu=''.join(f'<a href="{p}"'+(' aria-current="page"' if p==(navkey or path) else '')+f'>{label}</a>' for p,label in nav)
 verification='<meta name="google-site-verification" content="D7kgadDrrdnB3zpKI3mFbXgS_pk0qoxIMCq4gVQQ17U">' if path=='index.html' else ''
 data=('<script defer src="catalog-data.js?v={version}"></script>'+('<script defer src="catalog-index.js?v={version}"></script>' if path=='index.html' else '')+'<script defer src="search-core.js?v={version}"></script><script defer src="site.js?v={version}"></script>') if not exclude else '<script defer src="report.js?v={version}"></script>'
 data+=('<script defer src="period-filter.js?v={version}"></script><script defer src="atlas.js?v={version}"></script>' if path in ['map.html','timeline.html'] else '')
 metrics='<script defer src="metrics.js?v={version}"></script>' if analytics else ''
 # Cloudflare is independent of the Google consent setting.
 cf="""<script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token":"0b0995cf94fd4c479b79a5e76665ea95"}'></script>""" if analytics else ''
 consentbar='<div id="consentMount"></div>' if analytics else ''
 pageSearch='<a href="index.html#search" class="top-search">بحث شامل</a>' if not exclude else ''
 Path(path).write_text(f'''<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)} | أرشيف أريحا</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{canonical}"><meta property="og:title" content="{e(title)} | أرشيف أريحا"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{canonical}">{verification}{csp}{'<meta name="robots" content="noindex, nofollow">' if exclude else ''}<link rel="stylesheet" href="platform.css?v={version}"><script type="application/ld+json">{js({'@context':'https://schema.org','@type':'WebPage','name':title,'description':desc,'url':canonical,'inLanguage':'ar','dateModified':date,'isPartOf':{'@type':'WebSite','name':'أرشيف أريحا','url':URL}})}</script>{data.format(version=version)}{metrics.format(version=version)}</head><body data-page="{e(path)}"><a class="skip" href="#main">انتقل للمحتوى</a><header><div class="shell top"><a class="brand" href="index.html"><span class="seal">أ</span><span>أرشيف أريحا<small>الذاكرة التاريخية · إدلب، سوريا</small></span></a>{pageSearch}<nav aria-label="التنقل الرئيسي">{menu}</nav></div></header>{consentbar}<main id="main" class="shell">{body}<p id="actionStatus" role="status" class="sr"></p></main><footer><div class="shell foot"><div><strong>أرشيف أريحا</strong><p>منصة بحثية منشأة بالذكاء الاصطناعي. لا تمثل جهة أرشيفية رسمية، ولا تثبت الأنساب المعاصرة.</p><small>الإصدار {version} · {date}</small></div><div class="footlinks">{link('method.html','المنهج والخصوصية')} {link('contribute.html','المساهمة والتصحيح')} {link('updates.html','سجل التغييرات')} {link(GITHUB,'GitHub')} {'<button type="button" class="quiet" id="privacySettings">خيارات التحليلات</button>' if analytics else ''}</div></div></footer>{cf}</body></html>''',encoding='utf-8')
def search_filters():
 kinds=[
  ('articles','مقالات التاريخ'),('memory','الصور والشهادات'),('sources','المصادر'),('access','دليل الوصول'),
  ('archives','الدفاتر'),('names','قراءات الأسماء'),('people','أعلام في الإحالات'),
  ('latepeople','الأسماء المتأخرة'),('laterecords','السجلات المتأخرة'),('families','الأسر'),
  ('relationships','العلاقات'),('witnesses','مقارنة الشواهد'),('claims','المعلومات'),('gaps','أسئلة البحث'),
  ('places','المواضع'),('timeline','الخط الزمني'),('evidence','الوثائق والخرائط'),
  ('settlements','القرى والمزارع'),
 ]
 return ('<details id="searchOptions" class="search-options"><summary>مرشّحات البحث</summary><div class="filters">'
  + select('searchKind','نوع المادة',kinds)
  + select('searchEra','الحقبة',list(d['eras'].items()))
  + select('searchPlace','الموضع',[(p['id'],p['name']) for p in d['places']])
  + select('searchLevel','درجة الاستناد',[(key,value[0]) for key,value in d['levels'].items()])
  + '<button type="button" id="clearSearchFilters">مسح المرشّحات</button></div>'
  + '<p class="muted">تستخدم المرشّحات المواضع والحقب المثبتة في السجلات. تظل السجلات التي لا تحمل هذه البيانات متاحة في البحث العام.</p></details>')

# Home
cats=[]
for t in d['sourceTypes']:
 count=sum(s['type']==t['id'] for s in sources.values())
 cats.append(f'<a class="category" href="sources.html#type-{t["id"]}"><span class="category-icon" aria-hidden="true">{e(t["icon"])}</span><span><strong>{e(t["label"])}</strong><small>{e(t["desc"])}</small></span><b>{count}</b></a>')
home=f'''<section class="hero" id="search"><div class="hero-copy"><p class="eyebrow">المكتبة التاريخية لأريحا السورية</p><h1>ذاكرة أريحا<br><em>من الوثيقة إلى المعرفة</em></h1><p>اقرأ تاريخ أريحا من أقدم الشواهد إلى الحياة المعاصرة، وتتبّع كل معلومة إلى مصدرها.</p><form id="globalForm" class="global-form" role="search"><label class="sr" for="globalQ">البحث الشامل</label><input type="search" id="globalQ" autocomplete="off" placeholder="ابحث عن اسم أو رقم دفتر أو مصدر…"><button class="primary" type="submit">بحث</button>{search_filters()}</form><p><a class="button" href="history.html">تصفّح تاريخ أريحا عبر العصور</a></p><div class="examples"><span>جرّب</span><button data-query="1040">دفتر 1040</button><button data-query="عبد الرحيم">عبد الرحيم</button><button data-query="آل المفتي">آل المفتي</button></div><div class="hero-disclosure">منشأة بالذكاء الاصطناعي · <a href="method.html">منهج التحقق وحدود الدلالة</a></div></div><div class="hero-side"><p class="eyebrow">حالة الأرشيف اليوم</p><div class="kpis"><a href="sources.html"><strong>{len(sources)}</strong><span>بطاقة مرجع ووصول</span></a><a href="archives.html"><strong>{len(d['archives'])}</strong><span>دفترًا وسجلًا</span></a><a href="names.html"><strong>{len(d['candidates'])}</strong><span>بندًا ترجيحيًا</span></a><a href="research.html"><strong>{sum(g['status'] != 'resolved' for g in gaps.values())}</strong><span>سؤالًا مفتوحًا</span></a></div><p class="hero-limit"><b>{d['releases'][-1]['verifiedNames']} أسماء محققة من الأصل في قائمة 1536.</b><br>وجود اسم في الفهرس لا يثبت نسبًا.</p></div></section><section class="block" id="searchResults" hidden><div class="section-head"><h2>نتائج البحث</h2><button id="closeSearch">إغلاق</button></div><p role="status" id="searchCount"></p><div id="searchGroups"></div><p>تبحث عن صورة وثيقة أو رقم حفظ؟ <a href="archive-access.html">دليل الحصول على الوثائق</a>.</p></section>'''
home+=section('مكتبة المصادر','<div class="categories">'+''.join(cats)+'</div><p class="muted">الأعداد لبطاقات المراجع وقنوات الوصول. قد يرد العمل الواحد في أكثر من بطاقة.</p>', 'library','تصفّح حسب نوع المادة وحالة وصولها.')
home+=section('أين نجد الوثائق الأصلية؟',grid([card(link('archive-access.html','دليل الوصول إلى الوثائق والأرشيفات'),f'<p>{len(access_records)} بطاقة بأرقام الحفظ، وروابط الفهارس والنسخ، والصفحات المطلوبة، وشروط الوصول ونماذج المراسلة.</p>'+link('archive-access.html','افتح دليل الوصول','primary')),card(link('archive-access.html#priority','الوثائق ذات الأولوية'),'<p>نفوس أريحا 1849، تحرير 1040، الجزء المصور من 397، وسجلات المحاكم الشرعية. لكل وثيقة قيد واضح وخطوة للحصول عليها.</p>'+link('archive-access.html#repositories','أماكن الحفظ والتواصل','button'))]),'archive-guide')
home+=section('استكشف التاريخ عبر المكان والزمن','<div class="explore-grid">'+
 f'<a href="map.html" class="explore-card explore-map"><div><span>الأطلس الجغرافي</span><h3>الخريطة التاريخية</h3><p>{sum(p["lat"] is not None for p in d["places"])} نقطة جغرافية و{sum(p["lat"] is None for p in d["places"])} موضعًا في دليل الشواهد.</p><strong>استكشف الخريطة ←</strong></div><div class="explore-motif" aria-hidden="true">⌖</div></a>'+
 f'<a href="timeline.html" class="explore-card explore-time"><div><span>الشواهد عبر العصور</span><h3>الخط الزمني</h3><p>{len(d["timeline"])} سجلًا تاريخيًا من الشواهد الأثرية إلى أخبار المدينة المعاصرة.</p><strong>تصفح الخط الزمني ←</strong></div><div class="explore-motif" aria-hidden="true">↕</div></a></div>','explore')
home+=section('وثائق وخرائط من الأرشيف',grid([card(link('evidence.html#items','الخرائط والوثائق الأصلية'),'<p>4 خرائط تاريخية مرتبطة بفهرس الحافظ، ونسخ سالنامات، ونقل رسمي للدفاتر.</p>'+link('evidence.html','فتح المكتبة','primary')),card(link('evidence.html#villages','جبل بني عليم في 1536'),'<p>11 قرية و14 مزرعة؛ 397 خانة، مع صفحات القيود ودليل المقارنة.</p>'+link('evidence.html#farms','تصفح الاستخراج','button')+' '+link('evidence.html#toponyms','قارن أسماء المواضع عبر السنين','button'))]),'evidence-library')
home+=section('السجلات المتأخرة والأسماء',grid([card(link('late-ottoman.html#late-names',f'{len(d["latePeople"])} موضع ذكر اسم في السجلات'),'<p>ثلاثة أجيال في أمر سلطاني، أسماء أختام 1867، وكلاء 1877، وأسماء موظفين وأصحاب رتب في السالنامات.</p>'+link('late-ottoman.html','افتح سجل الأسماء والمصادر','primary')),card(link('late-ottoman.html#R02','دفتر النفوس NFS.d 3724 — 1849'),'<p>رقم حفظ محدد بإحالة أكاديمية؛ صورة القسم الاسمي غير متاحة بعد.</p>'+link('late-ottoman.html#late-requests','طلبات المقابلة والاستكمال','button'))]),'late-ottoman')
home+=section('مسارات البحث' ,grid([
 card(link('td1040.html','دفتر 1040 · 1526م'),'<p>عليم بن صباح وعبد الرحيم: إحالة المحققين والصفحات المطلوبة.</p>'+link('research.html#G01','ما الدليل الناقص؟','ref'),eyebrow='التحرير المبكر'),
 card(link('td397.html','دفتر 397 · 1536م'),'<p>المحلتان والفئات المسجلة والاقتصاد، مع فهرس القراءات وقيود التحقق.</p>'+link('names.html','فهرس الأسماء','ref'),eyebrow='التحرير المفصّل'),
 card(link('family-mufti.html','الأسر في المصادر'),'<p>آل المفتي وست أسر أخرى وردت في الغزي، مع روابط الأدلة والفجوات.</p>'+link('families.html','جميع الأسر','ref'),eyebrow='تاريخ الأسر'),
 card(link('compare.html','المقارنة عبر السنوات'),'<p>قارن نطاقات الدفاتر والمواضع قبل أي استنتاج عن السكان أو الأنساب.</p>'+link('archives.html','سجل الدفاتر','ref'),eyebrow='أدوات الباحث')
]),'overview')
home+=section('ما الجديد؟',notice(f'الإصدار {version} · {date}',e(d['releases'][-1]['changes'][0])+' '+link('updates.html','عرض تفاصيل التغيير'))+'<div class="action-row">'+link('research.html','عرض الفجوات وطرق الوصول','primary')+link('contribute.html','أعدّ مسودة تصحيح','button')+'</div>','progress')
page('index.html','ذاكرة أريحا','أرشيف تاريخي لأريحا في إدلب، الدفاتر العثمانية والأسماء والأسر والمصادر والفجوات مع بيان درجات التحقق.',home)
page('history.html','تاريخ أريحا عبر العصور','مدخل إلى تاريخ أريحا السورية، مع مواضع الشواهد وأسئلة التحقيق لكل فترة.',render_articles(heading, section, refs, link, e))
page('memory.html','ذاكرة أريحا المصوّرة والشفوية','صور مؤرخة وإحالات موثقة إلى شهادات عن مدينة أريحا السورية ومحيطها.',render_memory(heading,section,link,ext,e))
page('relationships.html','العلاقات بين السجلات','الأشخاص والأسر والأماكن والوثائق، مع دليل الصلة ودرجة تحققها.',render_relationships(d,heading,section,card,refs,badge,link,e))
# Sources
body=heading('مكتبة المصادر','تصنيف المادة والإتاحة وموضع الاستناد، مع ربط كل مرجع بما يستند إليه وما ينقصه.')
body+=notice('دليل الحصول على الوثائق',link('archive-access.html','دليل الوصول: الأرقام والمؤسسات والروابط والقيود ونماذج الطلب')+' · '+link('archive-access.html#repositories','جهات الحفظ')+' · '+link('archive-access.html#yearbooks','أعداد السالنامات'))
body+=notice('كيف تُقرأ حالة الوصول؟','الحالة تصف آخر فحص مسجل، وليست فحصًا حيًا للرابط. المصادر S43–S48 مضافة في 3.4. المصادر S37–S42 فُحصت في 3.3، والمصادر S27–S36 فُحصت في 3.2 بحسب نوع الإتاحة، وS25–S26 في 3.1؛ بقية الحالات من البحث السابق. تاريخ السجل '+date+'؛ لم تُراجع جميع الأصول. تكرار الرابط أو العمل لا يُعد شاهدًا مستقلًا.')
body+=controls('sources',select('filterType','نوع المادة',[(t['id'],t['label']) for t in d['sourceTypes']])+select('filterAccess','حالة الإتاحة',list(d['accessLabels'].items())))
for t in d['sourceTypes']:
 cards=[]
 for s in sources.values():
  if s['type']!=t['id']:continue
  shared=f'<p class="muted">صلة ببطاقة أخرى / مسار الوصول نفسه: {link("sources.html#"+s["sharedAccess"],s["sharedAccess"])}. لا يُعامل كشاهد مستقل تلقائيًا.</p>' if s['sharedAccess'] else ''
  meta=f'<p>{access(s)}</p><p>{e(s["detail"])}</p><dl><dt>المتاح في السجل</dt><dd>{e(s["available"])}</dd><dt>حالة الوصول المسجلة</dt><dd>{e(s["access"])} · {e(s["statusDate"])} — {e(s["checkScope"])}</dd><dt>إعادة عرض الصور</dt><dd>{e("بطاقة Commons تشير إلى الملكية العامة؛ رابط خارجي فقط." if s["id"]=="S34" else "لم يوثق الإذن؛ الروابط فقط.")}</dd></dl>'
  meta+=shared+'<div class="action-row">'+ext(s['url'],'فتح الرابط المسجل')+(ext(s['direct'],'موضع / رابط إضافي') if s.get('direct') else '')+'</div>'
  meta+=('<details><summary>العبارات المرتبطة ('+str(len(s['relatedClaims']))+')</summary>'+claimlinks(s['relatedClaims'])+'</details>' if s['relatedClaims'] else '')
  meta+=('<details><summary>الأسئلة التي تحتاج متابعة ('+str(len(s['relatedGaps']))+')</summary>'+gaplinks(s['relatedGaps'])+'</details>' if s['relatedGaps'] else '')
  if s.get('relatedPlaces'):meta+='<details><summary>المواضع المرتبطة ('+str(len(s['relatedPlaces']))+')</summary><div class="refs">'+''.join(link('map.html#'+p['id'],p['name'],'ref') for p in d['places'] if p['id'] in s['relatedPlaces'])+'</div></details>'
  if s.get('relatedEvents'):meta+='<details><summary>الخط الزمني ('+str(len(s['relatedEvents']))+')</summary><div class="refs">'+''.join(link('timeline.html#'+t['id'],t['period']+' · '+t['title'],'ref') for t in d['timeline'] if t['id'] in s['relatedEvents'])+'</div></details>'
  related_access=[r for r in access_records if s['id'] in r['refs'].split()]
  if related_access:meta+='<details><summary>طرق الحصول على الوثائق المرتبطة</summary><div class="refs">'+''.join(link('archive-access.html#'+r['id'],r['title'],'ref') for r in related_access)+'</div></details>'
  meta+='<div class="action-row">' +copybtn(sourcecite(s))+correction(s['id'])+'</div>'
  cards.append(card(e(s['title']),meta,s['id'],attrs('sources',' '.join(str(v) for v in s.values()),{'type':s['type'],'access':s['accessCode']}),s['id']+' · '+s['kind']))
 body+=section(t['label'],grid(cards),'type-'+t['id'],t['desc'])
page('sources.html','مكتبة المصادر','أنواع المراجع التاريخية للأريحا وحالة الوصول إلى كل مرجع ومواضع البحث.',body)
# Archives
body=heading('الدفاتر والسجلات','تسلسل تاريخي لقيود أريحا والمواضع المطلوبة. الفهرسة لا تعني أن الصفحات عوينت.')
body+=f'<div class="action-row">{link("compare.html","مقارنة دفترين","primary")} {link("research.html#requests","خطة طلب الوثائق","button")}</div>'+controls('archives',select('filterLevel','درجة الاستناد',[(k,v[0]) for k,v in d['levels'].items() if k in ['missing','indirect','verified','pending']]))
cards=[]
for a in d['archives']:
 target=a['id']+'.html' if a['id'] in ['td1040','td397'] else '#'+a['id']
 cards.append(card(link(target,a['number']+' · '+a['year']),badge(a['level'])+f'<p>{e(a["description"])}</p><dl><dt>السنة الهجرية</dt><dd>{e(a["hijri"])}</dd><dt>الموضع المسجل</dt><dd>{e(a["page"])}</dd><dt>الأصل</dt><dd>لم يعاين ضمن هذا الفهرس</dd></dl>'+refs(a['refs'])+gaplinks([a['gap']])+link('archive-access.html','دليل الوصول','ref'),a['id'],attrs('archives',' '.join(map(str,a.values())),{'level':a['level']}),a['id'].upper()))
body+=grid(cards)
page('archives.html','الدفاتر والسجلات العثمانية','فهرس الدفاتر والسجلات ومواضعها وحالات التحقق عبر السنوات.',body)
# Claims
body=heading('سجل المعلومات','معلومات مسندة إلى مصادرها، مع فصل نص المؤلف عن الاستنتاج أو التقدير أو الإحالة.')
body+=notice('معنى مثبت في نص متاح','يعني أن العبارة مسندة إلى نص أو فهرس متاح بحسب البحث السابق. لا يعني أن كل أصل مصور قوبل أو أن استنتاج النسب ثبت.')
body+=controls('claims',select('filterLevel','درجة التوثيق',[(k,v[0]) for k,v in d['levels'].items()])+select('filterTopic','الموضوع',[(t,t) for t in dict.fromkeys(c[1] for c in d['claims'])]))
cards=[]
for c in d['claims']:
 gg=[g['id'] for g in d['gaps'] if c[0] in g['claims'].split()]
 support=''.join(f'<li>{link("sources.html#"+i,i)} — {e(sources[i]["detail"])}</li>' for i in c[6].split())
 cards.append(card(e(c[3]),badge(c[5])+f'<p>{e(c[4])}</p>'+refs(c[6])+f'<details><summary>مواضع الإحالات وحدودها</summary><ul>{support}</ul><p>هذه مواضع المرجع المسجلة؛ يلزم مقابلة الشاهد عند غياب الصفحة أو السطر.</p></details>'+gaplinks(gg)+'<div class="action-row">'+copybtn(c[3]+' | '+c[4]+' | '+c[6]+' | '+URL+'claims.html#'+c[0]+' | v'+version)+correction(c[0])+'</div>',c[0],attrs('claims',' '.join(c),{'level':c[5],'topic':c[1]}),f'{c[0]} · {c[1]} · {c[2]}'))
body+=grid(cards)
page('claims.html','سجل المعلومات ودرجات التوثيق','العبارات التاريخية ودرجات الإثبات وروابط المصادر والأسئلة البحثية.',body)
# families
def familycard(f):
 return card(e(f['title']),badge('indirect')+f'<p>{e(f["description"])}</p><dl><dt>تسميات أخرى في المصدر</dt><dd>{e(f["aliases"])}</dd><dt>أعلام مذكورون</dt><dd>{e(f["people"])}</dd><dt>الموضع</dt><dd>الغزي، ج1 ص {e(f["page"])}</dd></dl>'+refs(f['refs'])+gaplinks([f['gap']])+'<div class="action-row">'+(link('family-mufti.html','ملف آل المفتي','button') if f['id']=='family0' else '')+copybtn(f['title']+' | نهر الذهب ج1 ص '+f['page']+' | '+URL+'families.html#'+f['id'])+correction(f['id'])+'</div>',f['id'],attrs('families',' '.join(f.values())),f['id'])
body=heading('الأسر التاريخية','أسماء الأسر كما وردت في نهر الذهب، دون ربط تلقائي بأشخاص معاصرين.')+notice('حدود هذه القائمة','الأسر السبع تعود إلى فصل واحد لكامل الغزي، ج1 ص409–410. الألقاب والروايات المذكورة فيه تحتاج سلاسل مستقلة لإثبات القرابة.')+controls('families')+grid([familycard(f) for f in d['families']])
body+=section('قرائن نسب جديدة في النصوص المتأخرة',notice('قرينة لا مطابقة',link('late-ottoman.html#relations','أسرة الحاج حسن باشه بن أبي بكر (1724)')+' · '+link('late-ottoman.html#P21','محمد نوري أفندي مفتي زاده (١٣١٣ و١٣١٥هـ)')+'؛ لا تُربط هذه الأسماء آليًا بالأسر السبع أو المعاصرة.'))
page('families.html','الأسر التاريخية','سبع أسر في نهر الذهب وأسماؤها البديلة والأعلام والإحالات.',body)
body=heading('آل المفتي في أريحا','دراسة في أسماء الأسرة والإفتاء والقضاء والمدرسة والمكتبة والزاوية، من الرواية المبكرة إلى الشواهد المتاحة اليوم.')+familycard(d['families'][0])
body+=notice(
 'أحمد مظهر أفندي في سالنامة المشيخة',
 'تذكر نشرة ١٩١٦ أحمد مظهر قاضيًا لجسر الشغور. يقابل هذا القيد رواية الغزي وشهادة محمد أديب الأهدلي. '
 +link('#mufti-jisr-1916','اقرأ صورة القيد ومقابلة الأسماء')
)
body+='<nav class="action-row" aria-label="أقسام دراسة آل المفتي">'+''.join(
 link('#'+key,title,'ref') for key,title,*_ in d['muftiResearch']
)+'</nav>'
for key,title,paragraphs,source_ids,links in d['muftiResearch']:
 detail=''.join(f'<p>{e(paragraph)}</p>' for paragraph in paragraphs)
 if key=='mufti-school':
  school_rows=[[e(year),e(location),e(locator),link(place,'عمود الموقع','ref')+' '+link(staff,'عمود الباني والمدرس','ref')]
               for year,location,locator,place,staff in d['muftiSchoolRows']]
  detail+=table(['سنة النشرة','خانة الموقع','الصفحات','صور الأصل'],school_rows,'مدرسة الشيخ ديب في سالنامات المعارف')
 if key=='mufti-books':
  detail+=table(['العنوان','موضع التعيين وحالة المقابلة'],
                [[e(work),e(note)] for work,note in d['muftiWorks']],'المؤلفات والشواهد الببليوغرافية')
 detail+=refs(source_ids)+'<div class="refs">'+''.join(link(url,label,'ref') for url,label in links)+'</div>'
 body+=section(title,detail,key)
body+=section('محمد نوري أفندي في السالنامة والتقريظ',f'<p>{e(claims["C120"][4])}</p>'+refs('S459 S130 S62 S66 S63')+claimlinks(['C56','C120']),'mufti-nuri')
body+=section('محمد نوري أفندي في مجلس قضاء إدلب',
 '<p>تذكر سالنامتا ١٣٢٢ و١٣٢٣هـ محمد نوري أفندي نائبًا للقضاء، ثم يرد الاسم بصفة مفتي القضاء في سالنامة ١٣٢٤هـ. يُبحث تاريخ المباشرة في ملفات التعيين.</p>'
 +refs('S347 S348 S349')+link('witnesses.html#W58','قارن صفحات مجلس القضاء','button'),'mufti-idlib-council')
appointment_rows=[[link('late-ottoman.html#'+row['person'],row['name']),e(row['date']),e(row['note'])] for row in d['muftiAppointments']]
body+=section('تعيينات الإفتاء في أريحا',
 table(['المفتي','تاريخ التعيين في الجدول','سبب انتهاء الولاية أو ملاحظة'],appointment_rows,'خمسة تعيينات في جدول المشيخة المنشور')+
 refs('S189 S191')+'<div class="action-row">'+link('witnesses.html#W29','مقارنة تعيينات أريحا وإدلب','button')+
 link('archive-access.html#A20','مواضع الصور المطلوبة','button')+'</div>','mufti-appointments')
body+=section('ملف محمد نوري ورتبته وتعيينه في إدلب',
 f'<p>{e(claims["C186"][4])}</p>'+refs('S189 S190 S192')+claimlinks(['C187','C188','C189'])+
 '<div class="action-row">'+link('witnesses.html#W30','قارن صفة الإفتاء والرتبة','button')+
 link('relationships.html#K08','مصطفى وأحمد ومحمد نوري','button')+'</div>','mufti-career')
body+=section('شواهد على الإفتاء في أريحا',
 f'<p>{e(claims["C167"][4])}</p><p>{e(claims["C171"][4])}</p><p>{e(claims["C176"][4])}</p>'+refs('S172 S174 S175 S180')+
 '<div class="action-row">'+link('witnesses.html#W25','قارن الأمر السلطاني والترجمة ورواية الأسرة','button')+'</div>','mufti-witnesses')
body+=section('السؤال البحثي',gaplinks(['G05','G04'])+notice('الخطوة التالية',e(gaps['G05']['next'])))
page('family-mufti.html','آل المفتي عبر المصادر','ملف الأسرة: الأسماء والأعلام وشواهد محمد نوري أفندي وتاريخ الإفتاء في أريحا.',body,'families.html')
# Names: static referral people + browser pagination for 500
body=heading('فهرس الأسماء','قراءات منقولة من المدونة وليست تفريغًا محققًا من الأصل. كل بند له معرّف ثابت مستقل عن تشابه الأسماء.')
body+=notice('حالة القائمة','أُتيح أصل دفتر ١٥٣٦. تنتظر الأسماء مقابلة السطر بقراءتين مستقلتين. توجد سبعة حقول للأب تختلف بين مقتطف المالك وبيانات النسخة السابقة. رقم الصفحة لكل بند تقديري بحسب ترتيب القائمة. '+link('td397.html#register-rows','دليل الأسطر والقراءات الأولية')+' · '+link('updates.html#reading-changes','عرض الاختلافات'),'warning')
rows=[[e(p[0]),e(p[1]),e(p[2]),e(p[3]),badge(p[4])+refs(p[5])] for p in d['people']]
body+=notice('الأسماء في المصادر العثمانية',link('late-ottoman.html#late-names',f'{len(d["latePeople"])} موضع ذكر اسم')+' · '+link('late-ottoman.html#R20','أمر ١٥٩٤–١٥٩٥')+' · '+link('late-ottoman.html#relations','ثلاثة أجيال في الحكم ١٩١'))
body+=section('أسماء وردت بإحالات تاريخية',table(['الاسم','الفترة','المكان','الصفة / حدود الدلالة','الإسناد'],rows,'أسماء وردت بإحالات؛ مستقلة عن قائمة 1536'),'people')
body+=section('القراءات الاسمية لسنة 1536',controls('names',select('filterQuarter','المحلة',[(x,x) for x in dict.fromkeys(n['quarter'] for n in d['candidates'])])+select('filterFather','حالة الأب',[('disputed','مختلف عليه'),('unknown','غير مقروء'),('tentative','ترجيحي')]))+f'<div id="namesResults" role="region" aria-label="نتائج الأسماء"></div><div id="pager" class="action-row"><button id="prevNames">السابق</button><span id="pageInfo" role="status"></span><button id="nextNames">التالي</button><button id="printNames">طباعة كل المطابقات</button></div><noscript><p>يتطلب البحث تشغيل JavaScript. {link("readings.csv","تنزيل قائمة القراءات كاملة")}</p></noscript>', 'readings')
page('names.html','فهرس الأسماء','بحث في 500 بند ترجيحي من قائمة 1536 وبيان حالة الاسم والأب والموضع.',body)
# Research
body=heading('الفجوات والتساؤلات البحثية','تابع ما لم يُحسم بعد، وما هو معروف، وأسباب تعذر الوصول وخطوات إغلاق كل سؤال.')
body+=notice('من السؤال إلى الوثيقة',link('archive-access.html','دليل الوصول التفصيلي للوثائق المطلوبة')+' · '+link('archive-access.html#request-templates','نماذج مراسلة جهات الحفظ'))
body+='<div class="metrics">'+''.join(f'<a href="#filterForm" data-gap-status="{k}"><strong>{sum(g["status"]==k for g in gaps.values())}</strong><span>{e(v[0])}</span></a>' for k,v in d['gapStatuses'].items())+'</div>'
body+=controls('gaps',select('filterStatus','الحالة',[(k,v[0]) for k,v in d['gapStatuses'].items()])+select('filterPriority','الأولوية',list(d['gapPriorities'].items()))+select('filterTopic','الموضوع',[(t,t) for t in dict.fromkeys(g['topic'] for g in gaps.values())]))
cards=[]
for g in d['gaps']:
 review_log = ''.join(
  f'<li><time datetime="{e(review["date"])}">{e(review["date"])}</time> {e(review["finding"])}{refs(review["sources"])}</li>'
  for review in g.get('reviewLog', [])
 )
 review_details = '<details><summary>سجلّ المراجعة</summary><ol>'+review_log+'</ol></details>' if review_log else ''
 if g['closureEvidence']:
  review_details += notice('دليل حسم السؤال', e(g['closureEvidence']))
 related_access=[r for r in access_records if g['id'] in r['gaps']]
 access_links=('<details><summary>وثائق مطلوبة وكيفية الحصول عليها</summary><div class="refs">'+''.join(link('archive-access.html#'+r['id'],r['title'],'ref') for r in related_access)+'</div></details>') if related_access else ''
 cards.append(card(e(g['title']),f'<span class="badge {e(g["status"])}">{e(d["gapStatuses"][g["status"]][0])}</span> <span class="badge priority">{e(d["gapPriorities"][g["priority"]])}</span><p><b>المعروف</b> — {e(g["known"])}</p><dl><dt>المطلوب</dt><dd>{e(g["missing"])}</dd><dt>سبب القيد</dt><dd>{e(g["reason"])}</dd><dt>الخطوة التالية</dt><dd>{e(g["next"])}</dd><dt>مسؤول المتابعة</dt><dd>{e(g["owner"])}</dd><dt>متابعة المراجعة</dt><dd>{e(g["followUp"])}</dd></dl><details data-gap="{g["id"]}"><summary>شرط الإغلاق والعبارات المرتبطة</summary><p>{e(g["close"])}</p>{claimlinks(g["claims"].split())}</details>'+refs(g['refs'])+access_links+review_details+'<div class="action-row">'+correction(g['id'])+'</div>',g['id'],attrs('gaps',' '.join(str(v) for v in g.values()),{'status':g['status'],'priority':g['priority'],'topic':g['topic']}),g['id']+' · '+g['period']))
body+=grid(cards)
body+=notice('مواد جديدة لإغلاق الفجوات',link('late-ottoman.html','السجلات المتأخرة والأسماء')+' · '+link('evidence.html','مكتبة الوثائق والخرائط')+' · '+link('evidence.html#villages','قيود قرى جبل بني عليم')+' · '+link('evidence.html#yearbooks','السالنامات'))
body+=section('خطة طلب الوثائق',table(['الدفتر','الموضع المطلوب','عدد الصفحات الأولي'],[[a,b,str(c)] for a,b,c in [('1040','887–892',6),('454','381–384',4),('493','442–446',5),('610','440–444',5)]],'٢٠ صفحة أولية؛ راجع الترقيم والامتداد قبل الطلب')+refs('S02 S04 S08 S19')+notice('دفتر ٣٩٧ متاح',link('td397.html','افتح صفحات أريحا من المصور الرسمي'))+'<details><summary>نموذج طلب باللغة التركية</summary><pre id="requestText" dir="ltr">Sayın Yetkili,\nEriha (Riha), Halep Sancağı, tarihî nüfus ve aile araştırması için aşağıdaki sayfaların dijital suretlerini ve yayın/alıntı koşullarını rica ederim:\nTT.d. 1040, s. 887–892\nTT.d. 454, s. 381–384\nTT.d. 493, s. 442–446\nTT.d. 610, s. 440–444\nSaygılarımla.</pre><button type="button" data-copy-target="requestText">نسخ الطلب</button></details>','requests')
body+='<div class="action-row">'+link('map.html','الخريطة التاريخية','button')+link('timeline.html','الخط الزمني','button')+'</div>'
body+=section('التغطية التاريخية',table(['الفترة','المجال','حدود البيانات','السؤال'],[[e(r[0]),e(r[1]),e(r[2]),gaplinks(r[3].split())] for r in d['historicalCoverage']],'تغطية أنواع الشواهد لا منحنى سكان أو نسبًا'),'coverage')
body+=section('اهتمامات القراء','<p>يمكنك تحديد موضوع تاريخي عام لتحسين أولويات التطوير. يُسجّل في القياس الاختياري فقط إذا سمحت به. ليس طلبًا بحثيًا شخصيًا.</p><form id="topicForm" class="filters">'+select('interestTopic','موضوع اهتمامك',[(g['id'],g['title']) for g in gaps.values()]+[('unmapped','موضوع آخر')],True)+'<button class="primary" type="submit">تسجيل الاهتمام</button></form><p id="topicStatus" role="status"></p><p>للتصحيح أو تقديم مصدر استخدم '+link('contribute.html','مسار المساهمة')+'.</p>','interests')
body+=section('سجل الإصدارات','<p>أُفردت للتغيرات ومؤشرات كل نسخة صفحة مستقلة.</p>'+link('updates.html','انتقل إلى سجل التغييرات','button'),'releases')
page('research.html','الفجوات والتساؤلات البحثية','تساؤلات مفتوحة، الأولويات، قيود الوصول وخطة طلب الوثائق.',body)
# detail pages static
a=d['archives'][1]
body=heading('دفتر 1040 · 933هـ / 1526م','رئيسا المحلة في نقل محققي دفتر 397؛ لم تُقابل الصورة الأصلية للدفتر.')
body+=notice('عليم بن صباح وعبد الرحيم',e(claims['C01'][4])+' '+e(claims['C02'][4])+' '+link('claims.html#C04','ما الذي تغيّر في عنوان المحلة؟'))
body+=grid([card('وصف الدفتر',f'<dl><dt>رقم الحفظ</dt><dd>BOA TD 1040 (قديم 264)</dd><dt>الموضع</dt><dd>{e(a["page"])}</dd><dt>الفهرس</dt><dd>{e(claims["C03"][4])}</dd></dl>'+refs('S01 S02 S04')),card('عارض الوثيقة','<div class="unavailable"><strong>صورة الأصل غير متاحة هنا</strong><p>لم تُعاين الصفحة 888. لا توجد صورة قصاصة يمكن عرضها بإذن موثق.</p>'+ext(sources['S02']['url'],'بوابة الأرشيف')+'</div><p>النقل النصي: '+e(claims['C01'][3])+'</p>'+refs('S01')+gaplinks(['G01','G03']))])
body+='<div class="action-row">'+link('map.html#L17','موضع المحلة: غير محدد','button')+link('timeline.html#T07','الخط الزمني','button')+'</div>'
body+=section('الحدود التاريخية',claimlinks(['C01','C02','C03','C04','C05'])+link('research.html#requests','نطاق طلب النسخة','button'))
body+=notice('الحصول على صور الأصل',link('archive-access.html#A03','رقم الحفظ والصفحات وطريقة الطلب'))
page('td1040.html','دفتر 1040 · 1526م','عليم بن صباح وعبد الرحيم، الإحالة إلى الصفحة 888 وحدود الإثبات.',body,'archives.html')
body=heading('دفتر 397 · 943هـ / 1536م','نص الطبعة الرسمية وصور صفحات أريحا ٥٣٥–٥٣٧. تحتاج الأسماء الفردية مقابلة مستقلة على الصورة.')
body+=grid([
 card('الطبعة المنشورة',e(sources['S01']['detail'])+'<p>'+ext(sources['S01']['direct'],'فتح موضع النص المطبوع')+'</p>'+refs('S01 S04')),
 card('الجزء المصور',f'<p>{e(sources["S03"]["detail"])}</p>'
      +'<div class="action-row">'+ext(sources['S03']['direct'],'فتح ص٥٣٥ · عنوان ريحا والوقف')
      +ext(sources['S03']['url']+'#page=150','فتح ص٥٣٦–٥٣٧ · المحلة الثانية وسطر الزيت')+'</div>'
      +refs('S03 S08')+gaplinks(['G02','G03'])),
])
body+=section('الفئات المسجلة',table(['المحلة','خانات','مجردون','أئمة'],[['عليم','168','40','3'],['الثانية','225','59','5'],['الإجمالي','393','99','8']],'نقل من النص المنشور؛ مجموع الفئات لا يعني عدد الأشخاص المختلفين')+refs('S01')+'<p>التقدير الشرطي 2,072 نسمة إذا افترضنا خمسة أفراد لكل خانة واستقلال الفئتين الأخريين. '+link('claims.html#C10','الافتراض والحدود')+'</p>'+link('names.html','فهرس 500 بند ترجيحي','primary'))
body+=render_register_positions(globals())
revenue_tables=[]
for group_name, entries, written_total in REVENUE_GROUPS:
 rows=[[e(label),f'{amount:,}'] for label,amount in entries]
 if written_total is not None:
  rows.append(['<strong>المجموع المكتوب في الدفتر</strong>',f'<strong>{written_total:,}</strong>'])
 revenue_tables.append(table(['البند','القيمة (آقجة)'],rows,group_name))
body+=section('مجموعا الجباية وقيد البادهوا',
              '<p>دفتر ٣٩٧، ص٥٣٧ من الجزء المصوّر وص٣٣٤ من النقل الرسمي.</p>'
              +''.join(revenue_tables)
              +'<p>'+e(SUM_LIMIT)+'</p>'
              +link('witnesses.html#W41','مقابلة الصورة بالنقل الرسمي','button')
              +refs('S01 S03')+gaplinks(['G08','G07'])
              +notice('قيد الزيت وتحويل العملة',link('witnesses.html#W13','مقارنة البارة والآقجة والسلطاني')+' · '+link('claims.html#C119','قيود الزيت المقارنة')+' · '+link('claims.html#C15','طريقة حساب وزن القطع')),
              'economy')
body+=section('أعداد السكان في الشواهد',table(['السنة','العدد المذكور','الدلالة'],[['1536','2,072',link('claims.html#C10','تقدير مشروط')],['1876 (سنة النشر)','3,000 تقريبًا',link('claims.html#C25','تقدير في دليل بيدكر')],['أواخر العهد العثماني','4,106',link('claims.html#C26','ورد في الغزي')],['2004','39,501',link('claims.html#C27','تعداد المدينة')]],'تختلف القيم في منهج العد وتحتاج مقارنة النمو إلى بيانات متجانسة'))
body+=notice('الزيت في صور دفتر ٣٩٧',link('witnesses.html#W08','قابل قيد ريحا مع معر بونية ومعر دبسة','button'))
body+=notice('ناحية جبل بني عليم في الدفتر نفسه',ext(sources['S03']['url']+'#page=133','فتح ص٥٧٣ · بداية الناحية')+' · '+link('evidence.html#villages','جدول القرى الإحدى عشرة')+' · '+link('evidence.html#farms','جدول المزارع الأربع عشرة')+' · '+refs('S03 S27'))
body+=notice('مسار الوصول والتحقق',link('archive-access.html#A04','رابط الحافظ والمقابلة')+' · '+link('archive-access.html#A05','النقل الرسمي المتاح'))
page('td397.html','دفتر 397 · 1536م','الطبعة المنشورة والنسخة المصورة وملخص الفئات والاقتصاد وحدود الأسماء.',body,'archives.html')
body=heading('مقارنة الدفاتر','قارن موضعين وزمنين ونوع المصدر. لا يُحسب تغير عدد السكان أو تُدمج هويات من بيانات ناقصة.')+f'<form class="filters" id="compareForm">{select("compareA","الدفتر الأول",[(a["id"],a["number"]+" · "+a["year"]) for a in d["archives"]],False)}{select("compareB","الدفتر الثاني",[(a["id"],a["number"]+" · "+a["year"]) for a in d["archives"]],False)}<button class="primary" type="submit">مقارنة</button></form><div id="comparison"></div>'+notice('حد المقارنة','لا تتوفر قوائم اسمية مقابلة من الأصول لسنوات متعددة. توجد أسماء في النصوص المتأخرة منفصلة عن قائمة 1536. عند توفرها يجب التحقق من الرسم والأب والمحلة والصفة والسياق؛ لا يثبت التشابه القرابة.')
body+='<div class="action-row">'+link('witnesses.html','قارن الشواهد على المعلومة نفسها','button')+'</div>'
page('compare.html','مقارنة الدفاتر','مقارنة سنوات التحرير والمواضع ودرجة الوصول دون دمج هويات أو استنتاج أنساب.',body,'archives.html')
# Updates
body=heading('ما الجديد في المنصة؟','سجل إصدارات يميز التغيير التقني عن تغيير الأدلة أو الوصول.')
body+=notice('ملحق الوصول · 23 ديسمبر 2026','أضيف '+link('archive-access.html','دليل مستقل من 14 بطاقة وصول')+'، وجهات الحفظ، فهارس السالنامات ونماذج الطلب. هذه إضافة تنظيمية ومعلومات إتاحة، لا أسماء جديدة محققة؛ ظل إصدار الفهرس التاريخي والتحليلات 3.3 دون تغيير.')
body+=section('المؤشرات بين إصدارين',f'<div class="filters">{select("releaseA","قبل",[(r["version"],r["version"]+" · "+r["date"]) for r in d["releases"]],False)}{select("releaseB","بعد",[(r["version"],r["version"]+" · "+r["date"]) for r in d["releases"]],False)}</div><div id="releaseComparison"></div>'+notice('المؤشرات',f'{d["releases"][-1]["verifiedNames"]} قراءة محققة من صورة الأصل في القائمة الحالية. 7 حقول مختلف عليها ظهرت في المراجعة الحالية؛ لا تتوفر قياسات سابقة مماثلة. لا نحسب الإصلاح التقني دليلًا تاريخيًا.'))
body+=section('اختلافات تحتاج مراجعة',table(['البند','الاسم','الأب في إصدار 2.2','الأب في المقتطف','الحالة'],[[link('names.html#'+n['key'],n['key']),e(n['name']),e(n['father']),e(n['alternativeFather']),e(n['fatherState'])] for n in d['candidates'] if 'alternativeFather' in n],'حارة عليم، مقتطف أول 25 بندًا مقابل بيانات الموقع؛ لا ترجيح لأحدهما دون الأصل')+refs('S05')+'<p>تاريخ تسجيل الاختلاف: '+date+'. قد تكون هناك نسخ متعددة من التفريغ؛ لم تُثبت القراءة من صورة الدفتر.</p>','reading-changes')
body+=section('تاريخ الإصدارات',''.join(card('v'+r['version'],f'<p class="muted">{e(r["date"])}</p><ul>'+''.join('<li>'+e(c)+'</li>' for c in r['changes'])+'</ul>') for r in reversed(d['releases'])),'history')
page('updates.html','التحديثات ومؤشرات التغيّر','سجل نسخ المنصة، المقارنة بين الإصدارات، اختلافات القراءات وحدود التقدم.',body)
# Method and contribution
body=heading('المنهج والخصوصية','كيف نصنف المصادر ونقرأ الأسماء ونحمي بيانات المستخدم.')
body+=section('ثلاثة أبعاد مستقلة',grid([card('نوع المادة','<p>وثيقة أصلية، مخطوطة، طبعة، فهرس، كتاب، دراسة، إحصاء أو مدونة. النوع يصف طبيعة المصدر.</p>'),card('الوصول','<p>ما يمكن فتحه من المصدر وما تعذر ولماذا، مع توثيق آخر حالة معروفة.</p>'),card('قوة الاستناد','<p>ما الذي تؤيده العبارة تحديدًا، وهل تعتمد على نص أصلي أم نقل أم استنتاج. لا إثبات قرابة من اسم متشابه.</p>')]))
body+=section('دورة مراجعة القراءة','<ol><li>تعريف رقم حفظ الصفحة والسطر والإذن.</li><li>تفريغ مستقل بواسطة قارئين من الأصل.</li><li>تسجيل الاختلافات والتحكيم مع حفظ النسختين.</li><li>مراجعة الصفة والمحلة والتاريخ قبل مقارنة الهوية.</li><li>نشر القراءة وحالتها بعد مراجعة بشرية وإذن مناسب.</li></ol>'+notice('حالة المراجعة الحالية','توجد مواد منظمة ومراجعة آليًا، لم تُعتمد القائمة الاسمية بتحقيق بشري مستقل. لا نملأ حقولًا غائبة أو نرفع درجة أي قراءة تلقائيًا.'))
body+=section('الخصوصية','<p>تُستخدم Cloudflare Web Analytics للإحصاءات العامة بصورة مستقلة عن خيار Google. قياس Google Analytics اختياري، يبدأ عند السماح به. ترسل الشفرة المخصصة معرّفات موضوعات عامة وحالات نتائج مجمعة فقط؛ لا ترسل نص بحث حر. لا تضع الواجهة عبارة البحث في رابط الصفحة. في إعدادات حساب Google يجب إيقاف القياسات التلقائية للبحث والنماذج والروابط الخارجية والإعلانات. حالة إعدادات الحساب لم تُتحقق بعد.</p><p>يمكن تعديل الاختيار من تذييل الصفحات التي تعرض خيارات التحليلات. تعمل أداة التقرير وصفحة مسودة التصحيح محليًا دون متتبعات.</p><p>'+ext('https://www.cloudflare.com/privacypolicy/','خصوصية Cloudflare')+' · '+ext('https://support.google.com/analytics/answer/9216061','إعدادات قياس Google')+'</p>','privacy')
page('method.html','المنهج والخصوصية','منهج تصنيف الأدلة ومراجعة القراءات وبيان خصوصية التحليلات.',body)
body=heading('أعدّ مسودة تصحيح','اربط التصحيح برقم المادة، وأضف موضع الدليل أو إحالة إلى مصدر.')
body+=notice('مسودة على جهازك','اكتب التصحيح وانسخه من المتصفح. تبقى المسودة على جهازك، ولا يحتاج إعدادها إلى حساب.')
body+='<form class="panel contribution" id="contribution"><label>معرّف المادة<input id="contributionId" maxlength="70" placeholder="مثال G01 أو N017 أو S01"></label><label>نوع المساهمة<select id="contributionType"><option>تصحيح قراءة</option><option>إحالة أو مصدر جديد</option><option>رابط أو مشكلة استخدام</option></select></label><label>التصحيح وموضع الدليل<textarea id="contributionText" rows="5" maxlength="2000" placeholder="الصفحة، السطر إن أمكن، وسبب التصحيح."></textarea></label><label>الرابط العام / شروط الاستخدام<input id="contributionSource" maxlength="300" placeholder="رابط عام أو بيان مصدر وإذن"></label><button type="submit" class="primary">إنشاء مسودة محلية</button></form><div id="draft" hidden><pre id="draftText"></pre><div class="action-row"><button data-copy-target="draftText">نسخ المسودة</button></div></div>'
page('contribute.html','مسودة التصحيح','إعداد مسودة تصحيح مرتبطة بمعرّف المادة ونسخها محليًا.',body,analytics=False)
# operator report static no network
body=heading('تقرير الاهتمامات المحلي','أداة للمشغل. اقرأ تقارير CSV المجمعة لفترات متساوية في متصفحك. لا تُرسل الملفات ولا تخزنها الأداة.')
body+=notice('صيغة التقرير','استخدم تقرير GA4 بعد اختيار الحدث ariha_search وتحديد إصدار القياس المطابق لتاريخ التقرير. اختر الإصدار نفسه للفترتين. الأعمدة المطلوبة: Gap ID, Result state, Event count, Event name, Index version. يمكن استيراد CSV مُصفّى دون العمودين الأخيرين فقط مع الإقرار اليدوي. لا يُحتسب غياب صف كصفر.')
body+='<div class="filters">'+select('reportVersion','إصدار القياس',[(r['version'],r['version']) for r in reversed(d['releases'])],False)+'<label>الفترة الحالية<input type="file" id="currentFile" accept=".csv,text/csv"></label><label>الفترة السابقة<input type="file" id="previousFile" accept=".csv,text/csv"></label><label class="check"><input type="checkbox" id="ack">أؤكد تصفية الملفين إلى ariha_search وإصدار القياس المحدد وأن الفترتين متساويتان إن وُجدتا</label><button type="button" id="runReport" class="primary">تحليل محلي</button></div><p id="reportStatus" role="status"></p><div id="reportResult"></div>'
page('operator.html','تقرير الاهتمامات المحلي','أداة محلية لتحليل تقارير البحث المجمعة، دون متتبعات أو إرسال ملفات.',body,analytics=False,exclude=True)
# static search records and data for on-page actions. No raw input retained.
# Historical atlas. A coordinate grid (not a historical basemap); labels are local and no tiles are loaded.
kinds=d['placeKinds']; places=d['places']; chronology=d['timeline']
mapbody=heading('الخريطة التاريخية','استكشف أريحا وجبل الزاوية والقرى المحيطة، وتتبّع الشواهد من كل موضع إلى دفتره ومصدره.')
mapbody+=notice('حدود الخريطة','يعرض الأطلس نقاطًا حديثة من المعاجم ومركز التراث العالمي، ومواضع تقريبية لبعض المعالم التاريخية مع مصدر كل تعيين. يشمل دليل المواضع مواقع لم تُحدّد إحداثياتها بعد. '+link('witnesses.html#W65','مطابقة ١٥ علامة من مسح البلدة القديمة'))
mapbody+=notice('خرائط تاريخية مرتبطة','اطلع على الخرائط الأصلية لدى الحافظ وإعادة البناء الإدارية من طبعة 2010. وتُتاح في الأطلس طبقة مستقلة لحدود أربع نواحٍ من مجموعة أوتشا المرجعية. '+link('evidence.html','مكتبة الوثائق والخرائط','button'))
mapbody+='<div class="action-row">'+link('timeline.html','الخط الزمني','button atlas-switch')+link('#'+DIRECTORY_SECTION,'قرى ناحية أريحا سنة ١٩٥٢','button')+link('#'+CENSUS_SECTION,'مقابلة دليل ١٩٥٢ وتعداد ٢٠٠٤','button')+link('#'+BOUNDARIES_SECTION,'حدود النواحي المرجعية','button')+link('#'+PARK_SECTION,'متنزّه الرويحة وجرادة','button')+link('places.geojson','تنزيل نقاط المواضع','button')+link('research.html#G15','فجوة تحديد المواضع','button')+'</div>'
mapbody+=f'<div class="filters atlas-controls">{searchbox("placeQuery","ابحث عن موضع","أريحا، كفرلاتا، بسرفوث…")}{select("placeKind","طبقة الخريطة",list(kinds.items()))}{period_controls()}<button id="placeReset" type="button">مسح التصفية</button></div><p id="placeCount" role="status" class="status"></p>'
mapbody+='<div class="atlas-layout"><div class="map-panel"><div class="map-toolbar"><div class="map-tools"><button id="mapZoomIn" aria-label="تكبير الخريطة">+</button><button id="mapZoomOut" aria-label="تصغير الخريطة">−</button><button id="mapReset">عرض كامل</button></div><span id="mapZoom" class="muted"></span></div>'+render_boundary_layer(e)+'<div id="mapViewport" class="map-viewport" role="region" aria-label="خريطة المواضع على شبكة الإحداثيات"><canvas id="mapBoundaries" aria-hidden="true" hidden></canvas><div id="mapGrid" aria-hidden="true"></div><div id="mapMarkers"></div><div class="north" aria-hidden="true">↑ N</div><div class="map-scale" id="mapScale" aria-hidden="true"></div></div><div class="map-pan" aria-label="تحريك الخريطة"><button id="mapNorth" aria-label="الشمال">↑</button><button id="mapWest" aria-label="الغرب">←</button><button id="mapSouth" aria-label="الجنوب">↓</button><button id="mapEast" aria-label="الشرق">→</button><button id="mapCenter">ركّز على المحدد</button></div><div class="legend">'+''.join(f'<span><i class="map-dot {k}"></i>{e(v)}</span>' for k,v in kinds.items() if k!='unknown')+'</div><p class="muted">شبكة إحداثيات WGS84 تقريبية؛ الشمال أعلى الخريطة. تعرض طبقة أوتشا حدودًا مرجعية حديثة. اختر نقطة أو اسمًا لعرض الدليل.</p></div><aside class="map-side card"><h2>الموضع المحدد</h2><div id="mapSelected" aria-live="polite"></div><h3>المواضع المطابقة</h3><div id="mapList" class="map-list"></div></aside></div>'
mapbody+=section('دليل المواضع', '<p class="muted">الإسناد التاريخي منفصل عن مصدر الإحداثيات. النقر على رابط موضع يفتح سجلًا قابلًا للمشاركة.</p>'+grid([
 card(e(p['name']),f'<p><span class="badge {e(p["state"])}">{e(kinds[p["kind"]])}</span> {badge(p["state"]) if p["kind"]!="context" or p["claims"] else ""}</p><p>{e(p["description"])}</p><dl><dt>الفترة</dt><dd>{e(p["period"])}</dd><dt>الإحداثيات</dt><dd>{e(p["coordState"])}'+(f' <bdi dir="ltr">{p["lat"]:.{p.get("coordPrecision", 5)}f}, {p["lon"]:.{p.get("coordPrecision", 5)}f}</bdi>' if p['lat'] is not None else '')+'</dd></dl>'+
 (f'<div class="action-row"><button type="button" data-map-select="{p["id"]}">تحديد على الخريطة</button>{ext(p["coordURL"],"مصدر الإحداثيات")}</div>' if p['coordURL'] else '')+
 refs(p['refs'])+claimlinks(p['claims'].split())+gaplinks(p['gaps'].split())+
 '<div class="refs">'+''.join(link('timeline.html#'+t['id'],t['period']+' · '+t['title'],'ref') for t in chronology if p['id'] in t['places'].split())+'</div>'+
 '<div class="action-row">'+copybtn(p['name']+' | '+p['period']+' | '+p['coordState']+' | '+p['refs']+' | '+URL+'map.html#'+p['id']+' | v'+version)+correction(p['id'])+'</div>',p['id'],f'data-place-card="{p["id"]}"',p['id']) for p in places]),'place-directory')
mapbody+=render_directory(e,ext,link,refs,section,table)
mapbody+=render_comparison(e,ext,link,refs,section,table,sources)
mapbody+=render_boundary_section(e,ext,link,refs,section,table)
mapbody+=render_park_summary(e,ext,link,refs,section)
mapbody+=render_bauda_park(e,ext,link,refs,section)
mapbody+=render_community_codes(e,ext,link,refs,section,table,sources)
page('map.html','الخريطة التاريخية','أطلس تفاعلي لنقاط جغرافية ومواضع تاريخية، مع مراجع كل تعيين.',mapbody)
export_directory()
export_comparison(sources)
export_community_codes(sources)
# Timeline: categorical eras; exact dates and ranges stay as recorded, no fabricated date axis.
timelinebody=heading('الخط الزمني التاريخي','رحلة عبر الشواهد المؤرخة ومواضع الدفاتر، من التراث القديم إلى الحياة المعاصرة.')
timelinebody+=notice('كيف تقرأ التسلسل؟','ترتيب موضوعي تقريبي داخل العصور، وليس مقياسًا زمنيًا تناسبيًا. بعض التواريخ تخص تحرير سجل أو نشر كتاب أو إدراج موقع، لا وقوع حادثة في أريحا. تُظهر تصفية السنوات كل سجل يتداخل مداه مع الفترة المختارة. لعرض التواريخ الهجرية التي لم تُحوّل والعبارات التقريبية بلا مدى ميلادي، اختر «بلا مدى ميلادي محدد».')
timelinebody+='<div class="action-row">'+link('evidence.html','الوثائق والخرائط','button')+link('map.html','استكشف الخريطة','button atlas-switch')+link('timeline.csv','تنزيل الخط الزمني CSV','button')+link('compare.html','مقارنة الدفاتر','button')+'</div>'
timelinebody+='<div class="era-links">'+''.join(f'<button data-era="{k}"><strong>{e(v)}</strong><small>{sum(t["era"]==k for t in chronology)} سجل</small></button>' for k,v in d['eras'].items())+'</div>'
timelinebody+=f'<div class="filters atlas-controls">{searchbox("timeQuery","بحث في الخط الزمني","1040، الوقف، الأسر…")}{select("timeEra","الفترة",list(d["eras"].items()))}{select("timeTopic","الموضوع",[(t,t) for t in dict.fromkeys(x["topic"] for x in chronology)])}{select("timeLevel","درجة الاستناد",[(k,v[0]) for k,v in d["levels"].items()])}{select("timePlace","الموضع",[(p["id"],p["name"]) for p in places]+[("unlocated","بلا موضع محدد")])}{period_controls()}<button id="timeReset" type="button">مسح التصفية</button></div><p id="timeCount" class="status" role="status"></p>'
for era,label in d['eras'].items():
 cards=[]
 for t in (v for v in chronology if v['era']==era):
  loc='<div class="refs">'+''.join(link('map.html#'+p['id'],p['name'],'ref timeline-place') for p in places if p['id'] in t['places'].split())+'</div>'
  if not t['places']:loc='<p class="muted">لم يُعيّن موضع لهذا السجل على الخريطة.</p>'
  arch=(link(t['archive']+'.html' if t['archive'] in ['td1040','td397'] else 'archives.html#'+t['archive'],'فتح سجل الدفتر','button') if t['archive'] else '')
  cards.append(f'<article id="{t["id"]}" data-time-card="{t["id"]}" class="time-item"><div class="time-date"><strong>{e(t["period"])}</strong><small>{e(t["dateKind"])}</small></div><div class="card time-content"><div class="eyebrow">{e(t["topic"])} · {t["id"]}</div><h3>{e(t["title"])}</h3>{badge(t["level"])}<p>{e(t["description"])}</p>{refs(t["refs"])}{claimlinks(t["claims"].split())}{gaplinks(t["gaps"].split())}{loc}<div class="action-row">{arch}{copybtn(t["period"]+" | "+t["title"]+" | "+t["refs"]+" | "+URL+"timeline.html#"+t["id"]+" | v"+version)}{correction(t["id"])}</div></div></article>')
 timelinebody+=section(label,'<div class="timeline-items">'+''.join(cards)+'</div>','era-'+era)
page('timeline.html','الخط الزمني التاريخي','تسلسل الشواهد والدفاتر والمصادر مع الفترات ودرجات التحقق والمواقع.',timelinebody)

from evidence_page import render_evidence
render_evidence(globals())
page('witnesses.html','مقارنة الشواهد','قارن الدليل وموضعه وحدود استنتاجه في مسائل عن أريحا السورية.',
     render_witnesses(heading,section,sources,refs,link,ext,copybtn,e,d['candidates'],URL))
from late_ottoman_page import render_late
render_late(globals())
from access_guide import render as render_access, export as export_access
page('archive-access.html','دليل الوصول إلى الوثائق والأرشيفات','أرقام حفظ وثائق أريحا وأماكنها وروابطها وحالة الإتاحة وخطوات الطلب.',render_access(globals()))
export_access()
index=[]
def rec(kind,id,title,desc,href,terms,extra=None):
 index.append(dict(kind=kind,id=id,title=title,desc=desc,href=href,terms=terms,**(extra or {})))
for s in sources.values():rec('sources',s['id'],s['title'],s['available'],'sources.html#'+s['id'],str(s))
for a in d['archives']:rec('archives',a['id'],a['number']+' · '+a['year'],a['description'],a['id']+'.html' if a['id'] in ['td1040','td397'] else 'archives.html#'+a['id'],' '.join(map(str,a.values())))
for f in d['families']:rec('families',f['id'],f['title'],f['aliases']+' | رواية مصدر واحد','families.html#'+f['id'],' '.join(f.values())+' '+f['gap'])
for key,title,paragraphs,source_ids,_ in d['muftiResearch']:
 rec('families',key,title+' · آل المفتي','ملف الأسرة في أريحا','family-mufti.html#'+key,
     ' '.join([title,'آل المفتي أريحا آل زيادة بني الشيخ ديب',*paragraphs,source_ids]))
for c in d['claims']:rec('claims',c[0],c[3],d['levels'][c[5]][0]+' · '+c[2],'claims.html#'+c[0],' '.join(c))
for g in gaps.values():rec('gaps',g['id'],g['title'],g['missing'],'research.html#'+g['id'],' '.join(str(v) for v in g.values()))
for p in d['places']:rec('places',p['id'],p['name'],p['period']+' · '+p['coordState'],'map.html#'+p['id'],' '.join(str(v) for v in p.values()))
for t in d['timeline']:rec('timeline',t['id'],t['title'],t['period']+' · '+d['levels'][t['level']][0],'timeline.html#'+t['id'],' '.join(str(v) for v in t.values()))
for p in d['latePeople']:rec('latepeople',p['id'],p['name'],p['period']+' · '+p['role']+' · '+p['scope'],'late-ottoman.html#'+p['id'],' '.join(p.values()))
for r in d['lateRecords']:rec('laterecords',r['id'],r['title'],r['period']+' · '+d['lateStates'][r['state']],'late-ottoman.html#'+r['id'],' '.join(r.values()))
for r in d['evidence']:rec('evidence',r['id'],r['title'],r['period']+' · '+d['evidenceStates'][r['state']],'evidence.html#'+r['id'],' '.join(r.values()))
register_row_index={row['id']:row for row in d['registerRows']}
for sample in d['registerSamples']:
 row=register_row_index[sample['row']]
 rec('evidence',sample['id'],sample['reading'],'قراءة أولية · '+row['quarter']+' · '+sample['row'],
     'td397.html#'+sample['id'],' '.join([*sample.values(),row['quarter'],'تحرير ١٥٣٦']))
for r in d['urbanSurvey']:
 rec('evidence',r['id'],r['name'],'معالم البلدة القديمة · مسح ٢٠٢٢','evidence.html#'+r['id'],
     ' '.join((r['name'],r['kind'],r['note'],'أريحا S142')))
for r in d['villages']+d['farms']:rec('settlements',r['id'],r['name'],r['latin']+' · TD 397 ص'+r['originalPage'],'evidence.html#'+r['id'],' '.join(str(v) for v in r.values()))
for row in directory_rows():
 rec('settlements',row['id'],row['name'],'دليل ناحية أريحا ١٩٥٢ · ص'+str(row['printedPage']),
     'map.html#'+row['id'],' '.join((row['name'],row['dependencies'],'ناحية أريحا ١٩٥٢ 1952')),
     {'eras':['modern']})
for row in comparison_rows():
 rec('settlements',row['id'],row['old'],'مقابلة ١٩٥٢ و٢٠٠٤'+(' · '+row['subdistrict'] if row['subdistrict'] else ''),
     'map.html#'+row['id'],' '.join((row['old'],row['modern'],row['parent'],row['subdistrict'],'١٩٥٢ ٢٠٠٤ 1952 2004')),
     {'eras':['modern']})
for row in community_records():
 if row['pcode']:
  rec('settlements',row['id'],row['old'],row['pcode']+' · سجل أوتشا ٢٠١٨',
      'map.html#'+row['id'],' '.join((row['pcode'],row['old'],row['name'],row['district'],'2018 ٢٠١٨')),
      {'eras':['modern']})
for r in d['placeCollations']:
 rec('settlements',r['id'],r['name'],'مقابلة الشواهد · ١٥٣٦م، ١٦١٦م، ١٣٢٦هـ','evidence.html#'+r['id'],
     ' '.join([r['name'],r['note'],*(witness[0] for witness in r['witnesses'] if witness)]))
for a in access_records:
 rec('access',a['id'],a['title'],a['code']+' · '+a['holder'],'archive-access.html#'+a['id'],
     ' '.join(a[field] for field in ('title','code','holder','period','known','limit')))
for article in d['articles']:
 rec('articles',article['id'],article['title'],article['period'],'history.html#'+article['id'],
     article['period']+' '+' '.join(text for text, _ in article['text']))
for relation in d['relationships']:
 rec('relationships',relation['id'],relation['title'],relation['kind']+' · '+d['levels'][relation['level']][0],
     'relationships.html#'+relation['id'],' '.join((relation.get('searchNames',''),relation['description'],relation['caveat'],relation['refs'])))
for i,p in enumerate(d['people']):rec('people',f'P{i+1}',p[0],p[3],'names.html#people',' '.join(p))
for n in d['candidates']:
 father=n['father'] or 'غير مقروء'
 rec('names',n['key'],n['name']+' · الأب: '+father,n['quarter']+' · '+n['fatherState'],'names.html#'+n['key'],f'{n["key"]} {n["name"]} {n["father"]} {n["name"]} بن {n["father"]} {n["quarter"]} {n.get("alternativeFather","")}', {"reviewed":n["originalReviewed"]})
for case in d['comparisons']:
 rec('witnesses',case['id'],case['title'],case['question'],'witnesses.html#'+case['id'],
     case['question']+' '+case['finding']+' '+' '.join(item[0] for item in case['sides']))
for item in d['memory']:
 rec('memory',item['id'],item['title'],item['period'],'memory.html#'+item['id'],
     item['title']+' '+item['period']+' '+item['refs']+' ذاكرة أريحا')
search_metadata(d,index)
# exports
import csv
with open('readings.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['المعرّف','رقم البند','رقم في المحلة','المحلة','الاسم','حالة الاسم','الأب (منقول)','حالة الأب','بديل الأب','الصفحة التقديرية','دقة الموضع','المصدر','إصدار'])
 for n in d['candidates']:w.writerow([n['key'],n['id'],n['n'],n['quarter'],n['name'],n['nameState'],n['father'],n['fatherState'],n.get('alternativeFather',''),n['page'],n['pageState'],n['source'],version])
with open('td397-rows.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['المعرّف','صفحة الأصل','صفحة الملف','نصف صفحة الملف','المحلة','السطر من أعلى','الارتفاع التقريبي ٪','رابط صورة الحافظ','الإصدار'])
 for row in d['registerRows']:
  w.writerow([row['id'],row['page'],row['pdfPage'],row['side'],row['quarter'],row['row'],row['height'],row['url'],version])
with open('td397-readings.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['المعرّف','القراءة الأولية','معرّف السطر','صفحة الأصل','السطر من أعلى','الموضع في السطر','بند القائمة','ملاحظة','رابط صورة الحافظ','الإصدار','رسم الأب أو الإحالة','حالة قراءة الحقل'])
 for sample in d['registerSamples']:
  row=register_row_index[sample['row']]
  w.writerow([sample['id'],sample['reading'],row['id'],row['page'],row['row'],sample['column'],sample['candidate'],sample['note'],row['url'],version,sample.get('fatherReading',''),sample.get('fatherKind','')])
# Public research export; null-geometry records remain only in the directory.
geo={'type':'FeatureCollection','features':[{'type':'Feature','geometry':{'type':'Point','coordinates':[p['lon'],p['lat']]},'properties':{k:v for k,v in p.items() if k not in ('lat','lon')}} for p in d['places'] if p['lat'] is not None]}
Path('places.geojson').write_text(json.dumps(geo,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
with open('timeline.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['المعرف','الفترة','العنوان','التفاصيل','نوع التاريخ','درجة الاستناد','المصادر','المعلومات','الفجوات','المواضع','الدفتر','الإصدار','أول سنة ميلادية','آخر سنة ميلادية'])
 for t in d['timeline']:w.writerow([t['id'],t['period'],t['title'],t['description'],t['dateKind'],d['levels'][t['level']][0],t['refs'],t['claims'],t['gaps'],t['places'],t['archive'],version,*(t['gregorianRange'] or ('',''))])
with open('late-people.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['المعرف','الاسم العربي','الرسم المنشور','الفترة','السجل','الصفة','النطاق','حد الإثبات','المصدر','الموضع','الحالة','النوع','الإصدار'])
 for p in d['latePeople']:w.writerow([p['id'],p['name'],p['latin'],p['period'],p['record'],p['role'],p['scope'],p['note'],p['refs'],p['locator'],d['lateStates'][p['state']],d['lateKinds'][p['kind']],version])
with open('late-records.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['المعرف','النوع','الفترة','العنوان','الموضع','المصدر','الحالة','التفاصيل','حدود الاستناد','الرابط','الإصدار'])
 for r in d['lateRecords']:w.writerow([r['id'],d['lateKinds'][r['kind']],r['period'],r['title'],r['locator'],r['refs'],d['lateStates'][r['state']],r['detail'],r['limit'],r['url'],version])
with open('evidence.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['المعرف','النوع','الفترة','العنوان','التفاصيل','المصادر','موضع الحفظ','الرابط','حالة الوصول','حدود الاستناد','الحقوق','الإصدار'])
 for r in d['evidence']:w.writerow([r['id'],d['evidenceCategories'][r['category']],r['period'],r['title'],r['detail'],r['refs'],r['locator'],r['url'],d['evidenceStates'][r['state']],r['limit'],r['rights'],version])
with open('bani-alim-1536.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['المعرف','نوع القيد','الاسم العربي التقريبي','الرسم المنشور','صفحة الأصل','الخانات','المجردون','الأئمة','الحاصل الأساسي آقجة','الملحوظة','المصدر','درجة الإثبات','الإصدار'])
 for r in d['villages']+d['farms']:w.writerow([r['id'],'قرية' if r['id'].startswith('V') else 'مزرعة',r['name'],r['latin'],r['originalPage'],r.get('households'),r.get('bachelors'),r.get('imams'),r['baseRevenue'],r['note'],r['refs'],'مثبت في النص الرسمي؛ لم يقابل صورة الأصل',version])
Path('catalog-data.js').write_text('window.ARIHA={data:'+js(d)+'};\n',encoding='utf-8')
Path('catalog-index.js').write_text('window.ARIHA.index='+js(index)+';\n',encoding='utf-8')
Path('sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>'+URL+('' if p=='index.html' else p)+'</loc><lastmod>'+date+'</lastmod></url>\n' for p in paths)+'</urlset>\n')
Path('.nojekyll').write_text('')
print('Built',len(paths),'indexable pages and local operator page;',len(index),'search records')
