"""Build normalized data from the preserved 2.2 snapshot. No new historical claims."""
import json
from pathlib import Path
d=json.loads(Path('baseline.json').read_text(encoding='utf-8'))
version='3.0'
date='2026-12-23'
sources={s['id']:s for s in d['sources']}
claims={c[0]:c for c in d['claims']}
gaps={g['id']:g for g in d['gaps']}
for s in sources.values():
 t,a,detail=d['sourceMetadata'][s['id']]
 s.update(type=t,accessCode=a,available=detail,statusDate=date,checkScope='حالة الوصول المسجلة في البحث السابق؛ لا تضمن الإتاحة اليوم')
 s['relatedClaims']=[c[0] for c in d['claims'] if s['id'] in c[6].split()]
 s['relatedGaps']=[g['id'] for g in d['gaps'] if s['id'] in g['refs'].split()]
 # Separate work relations and access portals; never count these as corroboration.
 s['workKey']={'S04':'S01','S20':'S17'}.get(s['id'],s['id'])
 s['sharedAccess']={'S04':'S01','S20':'S17','S10':'S05','S18':'S05','S19':'S02','S07':'S04'}.get(s['id'])
d['levels']['verified'][0]='مثبت في نص متاح'
d['levels']['indirect'][0]='نقل بإحالة'
d['levels']['missing'][0]='تعذر تحقق الأصل'
disputed={17:'علي',18:'محمد',19:'يوسف',21:'حسن',22:'عمر',24:'علي',25:'محمد'}
for n in d['candidates']:
 n['key']=f"N{n['id']:03}"
 n['nameState']='غير مقروء' if 'غير مقروء' in n['name'] or not n['name'] else 'ترجيحي؛ لم يقابل الأصل'
 n['fatherState']='غير مقروء' if not n['father'] or 'غير مقروء' in n['father'] else 'ترجيحي؛ لم يقابل الأصل'
 if n['id'] in disputed:
  assert n['father']==disputed[n['id']]
  n['fatherState']='مختلف عليه بين نسختين'
  n['alternativeFather']='غير مقروء'
  n['differenceEvidence']='مقتطف أول 25 بندًا من حارة عليم أرسله مالك المنصة مقابل بيانات الإصدار 2.2. لم تُقابل صورة الأصل أو نسخة المدونة الكاملة.'
 n['pageState']='موضع تقديري بحسب ترتيب القائمة؛ لم يثبت بالسطر'
 n['line']=None
 n['originalReviewed']=False
for i,a in enumerate(d['archives']):
 key=['td93','td1040','td397','tk-kka3','td454','tk-kka556','td280','td493','td610','mad3400','mad678','td963','population-records'][i]
 d['archives'][i]=dict(id=key,year=a[0],hijri=a[1],number=a[2],page=a[3],description=a[4],level=a[5],refs=a[6],gap=['G03','G01','G02','G02','G03','G07','G08','G03','G03','G14','G14','G07','G04'][i],originalReviewed=False)
for i,f in enumerate(d['families']):
 d['families'][i]=dict(id=f'family{i}',title=f[0],aliases=f[1],people=f[2],description=f[3],page=f[4],refs='S20',gap='G05' if i==0 else 'G04')
for g in d['gaps']:
 g.update(owner='باحث / محرر — التعيين الفعلي مطلوب',lastUpdate=date,followUp='غير مجدول؛ يحتاج تعيين مسؤول',closureEvidence=None)
d['releases'].append(dict(version=version,date=date,sources=len(sources),claims=len(claims),archives=len(d['archives']),names=len(d['candidates']),families=len(d['families']),gaps=len(gaps),verifiedNames=sum(n['originalReviewed'] for n in d['candidates']),disputedFields=len(disputed),changes=['إعادة تنظيم المنصة في صفحات مستقلة مع روابط ثابتة وبحث عربي موحد.','إظهار 7 اختلافات في حقول الأب بين المقتطف المشارك وبيانات الإصدار 2.2، ووسم مواضع الاسم بالتقديري.','ربط المصادر والعبارات والفجوات وتحسين المقارنة والتصدير وإدارة التحليلات.','لا إضافات اسمية محققة من الأصول، ولا تغيير في حجم مجموعات البيانات.']))
d['version']=version
d['date']=date
# Version 3.1: use the preserved 3.0 release, then enrich the index.
from history import add_history
add_history(d)
version=d['version']='3.1'
sources={s['id']:s for s in d['sources']}
claims={c[0]:c for c in d['claims']}
gaps={g['id']:g for g in d['gaps']}
# 3.2: archived maps, published transcription and late Ottoman yearbooks.
from evidence import add_evidence
add_evidence(d)
version=d['version']='3.2'
sources={s['id']:s for s in d['sources']}
claims={c[0]:c for c in d['claims']}
gaps={g['id']:g for g in d['gaps']}
from late_ottoman import add_late
add_late(d)
version=d['version']='3.3'
from ariha_articles import RELEASE_DATE, add_articles
from editorial_reviews import apply_gap_reviews, apply_name_reviews

add_articles(d)
apply_gap_reviews(d)
apply_name_reviews(d)
version = d['version'] = '3.4'
date = d['date'] = RELEASE_DATE
sources={s['id']:s for s in d['sources']}
claims={c[0]:c for c in d['claims']}
gaps={g['id']:g for g in d['gaps']}
for source in sources.values():
    key = source['id']
    source['relatedGaps'] = [gap['id'] for gap in gaps.values() if key in gap['refs'].split()]
    for event in d['timeline']:
        if key in event['refs'].split():
            related = source.setdefault('relatedEvents', [])
            if event['id'] not in related:
                related.append(event['id'])

d['releases'].append(dict(
    version=version, date=date, sources=len(sources), claims=len(claims),
    archives=len(d['archives']), names=len(d['candidates']), families=len(d['families']),
    gaps=len(gaps), verifiedNames=sum(n['originalReviewed'] for n in d['candidates']),
    disputedFields=len(disputed),
    changes=[
        'إضافة مدخل «تاريخ أريحا عبر العصور» مع خمس فترات متصلة بالمصادر والأسئلة.',
        'مقابلة مادة ريحاء عند ياقوت وإضافة شواهد عن عام ١٩٣٣ وعن أحداث ٢٠١٩ و٢٠٢١.',
        'حفظ مراجعات الأسئلة البحثية وإتاحتها بجانب ما بقي مفتوحًا.',
        'إتاحة البحث برقم بطاقة الوصول أو اسم الوثيقة والجهة الحافظة.',
    ],
))

from place_periods import add_ranges

add_ranges(d)
version = d['version'] = '3.5'
d['releases'].append(dict(
    d['releases'][-1],
    version=version,
    changes=[
        'ربط الخريطة والخط الزمني بمعرّفات المواضع والفترات وحفظ التحديد في الروابط.',
        'إتاحة التصفية بالسنة الميلادية، مع عرض مستقل للسجلات التي لا نملك لها مدى ميلاديًا.',
        'التمييز بين الشاهد بلا موضع محدد وبين الإحداثيات الحديثة المعروضة للاستدلال.',
    ],
))

from record_relationships import add_relationships

add_relationships(d)
version = d['version'] = '3.6'
d['releases'].append(dict(
    d['releases'][-1],
    version=version,
    changes=[
        'إضافة مرشّحات النوع والحقبة والموضع ودرجة الاستناد إلى البحث العام.',
        'تمييز اقتراحات البحث من المطابقات، والحفاظ على المرشّحات عند العودة من الوثيقة.',
        'عرض سجل للعلاقات يربط الأسماء والأماكن بالدفاتر والشواهد ويشرح حدود القرابة.',
    ],
))

from witness_comparison import COMPARISONS

d["comparisons"] = COMPARISONS
version = d['version'] = '3.7'
d['releases'].append(dict(
    d['releases'][-1],
    version=version,
    changes=[
        'إضافة مقارنة الشواهد في أربع مسائل تمس النصوص والأعداد وحياة المدينة.',
        'إتاحة نسخ إحالة تتضمن موضع الفقرة وحالة الوصول ورابط المقارنة.',
        'ربط اختلافات القراءات بطلب النسخة المصوّرة والإبقاء على حالتها الترجيحية.',
    ],
))

from local_memory import add_city_memory, add_memory

add_memory(d, date)
version = d['version'] = '3.8'
sources = {source['id']: source for source in d['sources']}
d['releases'].append(dict(
    d['releases'][-1],
    version=version,
    sources=len(sources),
    changes=[
        'إضافة معرض للرويحة يقارن صورتين مؤرختين ومرخّصتين من ١٩٤٠ و٢٠٠٩.',
        'إتاحة إحالة إلى شهادة عن أريحا مرتبطة بالمدينة، مع فصل زمن المقابلة عن زمن الوقائع.',
        'إدراج الصور وروابط الذاكرة في البحث وإتاحة مشاهدة مصادرها ومواضعها على الخريطة والخط الزمني.',
    ],
))

from recent_ariha import add_recent_updates

add_recent_updates(d, date)
version = d['version'] = '3.8.1'
sources = {source['id']: source for source in d['sources']}
d['releases'].append(dict(
    d['releases'][-1],
    version=version,
    sources=len(sources),
    changes=[
        'إضافة خبرين عن التعليم والقضاء في ٢٠٢٦ مع تمييز المدينة عن منطقة الخدمات التعليمية.',
    ],
))

from population_evidence import add_population_evidence

add_population_evidence(d, date)
version = d['version'] = '3.8.2'
sources = {source['id']: source for source in d['sources']}
claims = {claim[0]: claim for claim in d['claims']}
d['releases'].append(dict(
    d['releases'][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    changes=[
        'توثيق نتائج تعداد ٢٠٠٤ للمدينة والناحية والمنطقة في جداول المكتب المركزي للإحصاء وإغلاق سؤال التعداد.',
        'تعيين ص٣٧٢ من دليل بيدكر المنشور في ١٩٠٦ مصدرًا لتقدير سكان ريحا، مع بقاء سنة الرصد مفتوحة.',
    ],
))

add_city_memory(d, date)
version = d['version'] = '3.8.3'
sources = {source['id']: source for source in d['sources']}
d['releases'].append(dict(
    d['releases'][-1],
    version=version,
    sources=len(sources),
    changes=[
        'نشر صورة مرخّصة لمدينة أريحا من جبل الأربعين التُقطت في ٢٢ نيسان ٢٠٢٣.',
        'فهرسة صورة من أحد أحياء المدينة عام ١٩٨٤ مع إحالة إلى الجهة الناشرة.',
    ],
))

version = d['version'] = '3.8.4'
d['releases'].append(dict(
    d['releases'][-1],
    version=version,
    changes=['تثبيت صفحة التصحيح كأداة محلية لإعداد المسودة ونسخها من المتصفح دون حساب أو خدمة إرسال.'],
))

from research_evidence import add_research_evidence

add_research_evidence(d, date)
version = d['version'] = '3.9'
sources = {source['id']: source for source in d['sources']}
claims = {claim[0]: claim for claim in d['claims']}
d['releases'].append(dict(
    d['releases'][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d['archives']),
    places=len(d['places']),
    timelineEvents=len(d['timeline']),
    changes=[
        'توثيق ثماني مراجعات بحثية في دفعة تمتد من آثار الرويحة ووصف ريحا الوسيط إلى البلدية المعاصرة.',
        'مقابلة صورتَي سالنامة ١٣١٣ و١٣١٥هـ وتصحيح اسمين وتثبيت الخانات والسكان والقرى بحسب الوحدة.',
        'إرجاع تقدير بيدكر إلى طبعة ١٨٧٦ وتصحيح رقم المرسوم المؤرخ في ١٩٣٣ إلى ٩٣٢.',
        'بيان الفرق الحسابي في سطر زيت ريحا مع حفظ المبلغ كما طُبع في التحرير.',
    ],
))

from facsimile_research import add_facsimile_research

add_facsimile_research(d, date)
version = d["version"] = "3.9.1"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    latePeople=len(d["latePeople"]),
    lateRecords=len(d["lateRecords"]),
    lateStats=len(d["lateStats"]),
    changes=[
        "فتح الجزء المصوّر من تحرير حلب ٣٩٧ وتعيين مواضع أريحا وجبل بني عليم والوقف والزيت.",
        "مقابلة صورتَي سالنامة ١٣١٤ و١٣٢٦هـ وحسم مصدر الأرقام السكانية والإدارية المنشورة.",
        "توثيق اختلاف عدد المحلات بين الوصف والفهرس في ١٣٢٦هـ وتصحيح قراءة عدد الحمامات.",
        "إضافة شواهد من سرجيلا وتراجم حمل بن سعدانة ووصف مياه ريحا وذاكرة المدينة في ٢٠٢٦.",
    ],
))

from dating_research import add_dating_research

add_dating_research(d, date)
version = d["version"] = "3.9.2"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    changes=[
        "إسناد تقدير عدد مسلمي ريحا إلى زيارة طومسون المؤرخة في ٣١ آب ١٨٤٦، ومقابلته ببيدكر.",
        "إضافة وصف بركهارت لسوق ريحا وبيوتها والمدافن المحيطة بكفرلاثا في شباط ١٨١٢.",
        "توثيق مكتبتَي الناحية من صورتَي سالنامة المعارف، ومقابلة أرقام العوارض حسب النطاق.",
        "قراءة تقسيم سنة ١٥٢٢ في مقالة تشاكار وخريطة محرري دفتر ٣٩٧، وتحديث توثيق صون جبل الزاوية في ٢٠٢٦.",
    ],
))

from place_research import add_place_research

add_place_research(d, date)
version = d["version"] = "3.9.3"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    changes=[
        "توثيق تأريخ منشأة نبع كفرلاتا في دراسة النقش، ومقابلته بتقرير بتلر المعماري.",
        "قراءة مجمل ١٥٣٠ ومقابلة أسماء اثني عشر موضعًا بين تحرير ١٥٣٦ وعوارض ١٦١٦ وسالنامة ١٣٢٦هـ.",
        "تعيين إحالة حجة وقف المؤيد شيخ، وإضافة قراءة دوسو للمسالك وريحا والروج.",
        "توثيق مسح أضرار آثار البارة سنة ٢٠٢٣ وتحديث عرض نتائج السالنامات من صفحاتها المصوّرة.",
    ],
))

from inscription_research import add_inscription_research

add_inscription_research(d, date)
version = d["version"] = "3.9.4"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    places=len(d["places"]),
    timelineEvents=len(d["timeline"]),
    latePeople=len(d["latePeople"]),
    lateRecords=len(d["lateRecords"]),
    changes=[
        "مقابلة نص نقوش ريحا وكفرلاتا في طبعة ١٩٠٨ وإضافة شاهد مدافن مغر رمضان المؤرخ بتموز ٣٨٦م.",
        "توثيق حصن كفرلاثا في زبدة الحلب، وقراءة سالنامات ١٢٨٤ و١٢٨٥ و١٢٩٠هـ في باب إدارة الناحية.",
        "توسيع مقابلة أسماء المواضع إلى ٢١ قيدًا ومراجعة سطر الزيت والفارق في مجموع الروج في نقل العوارض.",
        "نشر لقطة عين لاروز من ١٩٣٥ وتوثيق مرحلة من تأهيل طريق إدلب وأريحا في تشرين الأول ٢٠٢٦.",
    ],
))

from register_research import add_register_research

add_register_research(d, date)
version = d["version"] = "3.9.5"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    latePeople=len(d["latePeople"]),
    lateRecords=len(d["lateRecords"]),
    changes=[
        "إضافة دليل مواضع ٥٥ سطرًا اسميًا في صور تحرير أريحا، مع أربعة أمثلة لقراءات أولية.",
        "مقابلة نشر نقش كفرلاتا المبكر عند وادينغتون، وتوثيق خبر بسرفوث وبني عليم عند ابن العديم.",
        "تعيين صفحات السالنامات ١٢٨٦–١٢٨٨هـ، وتوثيق رقم ٣٬٠٠٠ لريحا في دليل موراي المطبوع سنة ١٨٦٨.",
        "توثيق حصة بلدية أريحا في قرار ١٩٣٤، وإعلان انتهاء صيانة محور اللاذقية–أريحا في ٢٠٢٦.",
    ],
))

from edition_research import add_edition_research

add_edition_research(d, date)
version = d["version"] = "3.9.6"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    changes=[
        "توثيق زيارة وادينغتون إلى مدافن أريحا ومقابلة نشر نقش المدفن مع قراءة برنتس.",
        "إضافة وصف بسرفوث عند ياقوت وقراءة محرري وثائق حلب لمراسلات أريحا سنة ١٨٦٧.",
        "ربط خمس قراءات أولية جديدة بمواضعها في تحرير ١٥٣٦ وإتاحة تنزيل القراءات التسع.",
        "مقابلة رقم سكان ريحا بفهرس طبعة موراي الأولى سنة ١٨٥٨، وتوثيق ذكر أريحا في تقرير استجابة الزلزال.",
    ],
))

from map_and_inscription_research import add_map_and_inscription_research

add_map_and_inscription_research(d, date)
version = d["version"] = "3.9.7"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    places=len(d["places"]),
    evidenceRecords=len(d["evidence"]),
    timelineEvents=len(d["timeline"]),
    changes=[
        "مقابلة صورة نقش أريحا في نشر بوكوك وصورة المدخل ٩١٥٠ في مجموعة النقوش اليونانية.",
        "توثيق بصرفوت وكفرلاثا في حوادث ٥٤٢هـ وصيغ أريحا في معجم الأرشيف العثماني، وتعيين مقتطفات وثيقة وقف المؤيد.",
        "تعيين ثمانية مواضع حول أريحا في خريطة اللاذقية–حماة المطبوعة سنة ١٩٤٣.",
        "إضافة إعلانَي مجلس أريحا عن المياه وربط تعداد المنطقة والتقرير الإغاثي ببطاقة المنطقة.",
    ],
))

from library_and_place_research import add_library_and_place_research

add_library_and_place_research(d, date)
version = d["version"] = "3.9.8"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    places=len(d["places"]),
    timelineEvents=len(d["timeline"]),
    changes=[
        "قراءة موضع أريحا في أربع خرائط بين ١٧٥٤ و١٩١٣ ومقابلتها بلوحة ١٩٤٣.",
        "مقابلة نقش كفرلاتا رقم ٦٨٤، وتوثيق وصف سبط ابن العجمي لماء الكرساني والجامع والآبار.",
        "إضافة قيد عين لازور لسنة ١٥٣٦ ومقابلة ثلاثة أعداد من المعارف لإكمال شواهد المكتبتين.",
        "إضافة وصف كرد علي لقضاء إدلب وإعلان مجلس أريحا عن مشروع طريق معترم.",
    ],
))

from page_and_table_research import add_page_and_table_research

add_page_and_table_research(d, date)
version = d["version"] = "3.9.9"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    changes=[
        "مقابلة صورة ص٦١٦ من دليل موراي ١٨٥٨ وتوثيق أقدم نشر متاح لتقدير سكان ريحا ضمن الأدلة المقابلة.",
        "تعيين مواضع جداول تشاكار عبر إحالات أونال وتوثيق نطاق الوصول إلى كتابه وأطروحته.",
        "مقابلة صورة نبع كفرلاتا في تقرير بتلر وإضافة نقش كفرلاتا الثاني وخبر جبلَي السماق وبني عليم عند ابن العديم.",
        "إضافة رصد تشغيل محطات المياه في منطقة أريحا للربع الثاني من ٢٠٢٤.",
    ],
))

from fiscal_geography_research import add_fiscal_and_geography_research

add_fiscal_and_geography_research(d, date)
version = d["version"] = "3.9.10"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    places=len(d["places"]),
    evidenceRecords=len(d["evidence"]),
    timelineEvents=len(d["timeline"]),
    changes=[
        "مقابلة حساب قيد زيت ريحا بمعادلة البارة في قانون حلب وجداول نقدية، وإضافة ثلاثة قيود مقارنة.",
        "توثيق تقريظ محمد نوري أفندي الذي يذكر صفته في أريحا واسم والده.",
        "مقابلة شواهد نحلة في الجغرافيا القديمة والوسيطة مع خريطة أوتشا لناحية مركز أريحا.",
        "نشر صورة مئذنة كفرلاتا ومقبرتها سنة ١٩٤٠، وإضافة صف أريحا في تقييم المياه بعد زلزال ٢٠٢٣.",
    ],
))

from place_name_and_waqf_research import add_place_name_and_waqf_research

add_place_name_and_waqf_research(d, date)
version = d["version"] = "3.9.11"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    places=len(d["places"]),
    evidenceRecords=len(d["evidence"]),
    timelineEvents=len(d["timeline"]),
    changes=[
        "مقابلة أصل اسم جبل بني عليم بين ترجمة ابن سعد ونصوص ابن العديم والتحرير والغزي.",
        "تعيين صف إيراد جامع المؤيد في جدول الأوقاف ومواضع ريحا في فهرس KKA 556.",
        "إضافة مخطط تنقيب تل المسطومة ووصف منشأة الماء في إصطمك على بطاقة جغرافية واحدة.",
        "قراءة ريحا في خريطة أروسمث المنشورة سنة ١٨١٥، وإضافة شاهد حديث عن أريحا في آذار ١٩٢١.",
        "توثيق ذكر تين أريحا وجبل الزاوية في معرض دمشق وإجراء بلدي لتنظيم سوق أريحا سنة ٢٠٢٥.",
    ],
))

from urban_heritage import add_urban_heritage

add_urban_heritage(d, date)
version = d["version"] = "3.9.12"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    places=len(d["places"]),
    evidenceRecords=len(d["evidence"]),
    timelineEvents=len(d["timeline"]),
    changes=[
        "إتاحة فهرس ٢١ معلمًا ومثالًا من مسح البلدة القديمة، مربوطًا بخريطة المعالم وجدول الدراسة.",
        "مقابلة أسماء الخانات وذكر قسطل السوق، وتوثيق نصوص تجديد الجامع الكبير واختلاف نسبة المئذنة.",
        "توثيق توزيع الماء في سرجيلا ومراحل التنقيب في البارة، وإضافة جداول قضاء أريحا ومواضع مقارنة في دفتر النفوس.",
        "إضافة رواية أدهم آل الجندي عن جبل الأربعين، وتوثيق إعلان خطة محطة أرشفة عقارية في أريحا.",
    ],
))

from court_and_place_research import add_court_and_place_research

add_court_and_place_research(d, date)
version = d["version"] = "3.9.13"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    places=len(d["places"]),
    evidenceRecords=len(d["evidence"]),
    timelineEvents=len(d["timeline"]),
    changes=[
        "إتاحة حكمين من دفتر أحكام حلب ٢ يذكران قضاء أريحا، وتحديد موضع تحرير ١٠٨٩هـ في هامش الحكم ١٩١.",
        "مقابلة صور عريضة ١٨٦٧ ومراسلتَيها في طبعة الناشر وربطها بسالنامة ١٢٨٥هـ.",
        "إضافة آثار الحقول حول الرويحة وجرادة وصورة جوية تعود إلى ١٩٤٥، وتوثيق ذكر بئر كفر نجد وضرر الجامع الكبير في ٢٠٢٠.",
    ],
))

from register_and_monument_research import add_register_and_monument_research

add_register_and_monument_research(d, date)
version = d["version"] = "3.9.14"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    evidenceRecords=len(d["evidence"]),
    timelineEvents=len(d["timeline"]),
    changes=[
        "تحديد مجمل الموقوفات ٢٦٨٤ إلى جانب مفصّل العوارض، وتعيين إحالتَي ١٦٥٠–١٦٥١ و١٦٧٨ عن قضاء أريحا.",
        "مقابلة مواضع حلب وكيلس وعينتاب في دفتري النفوس، ومقارنة مكيال الزيت في قيدي ريحا وبنابل.",
        "إتاحة مخطط كنائس البارة ومخططها في دراسة الجامع وصورة محرابه، وربط المواقع بتقرير الصون لعام ٢٠٢٥.",
        "توثيق ذكر ريحا بين مواضع زراعة الزيتون في شمال سورية في دليل سنة ١٩١٩.",
    ],
))

from name_and_landscape_research import add_name_and_landscape_research

add_name_and_landscape_research(d, date)
version = d["version"] = "3.9.15"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    evidenceRecords=len(d["evidence"]),
    timelineEvents=len(d["timeline"]),
    changes=[
        "إضافة أربع قراءات أولية معيّنة الموضع في صور تحرير ١٥٣٦، وإتاحة البحث عن قراءات الأسطر وربطها بالمقابلة مع ١٥٢٦.",
        "مقابلة تعيين Magarataricha عند دوسو ودليل أطلس بارينغتون، وإضافة شاهد ريحا وجبل الزاوية في رسم منشور سنة ١٩٢٨.",
        "ربط الرويحة بمسح ٢٣ بيتًا وإضافة وصف زاوية البارة وحصنها وبساتينها عند ياقوت.",
        "توثيق خبر بدء تجهيز سوق أريحا الوقفي سنة ٢٠٢٢ وتكليفات أربعة مجالس محلية سنة ٢٠٢٥.",
    ],
))

from court_and_rural_history_research import add_court_and_rural_history

add_court_and_rural_history(d, date)
version = d["version"] = "3.9.16"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    places=len(d["places"]),
    timelineEvents=len(d["timeline"]),
    latePeople=len(d["latePeople"]),
    lateRecords=len(d["lateRecords"]),
    changes=[
        "إضافة رسالة قاضي أريحا في دفتر المهمة ٧٣، ومقارنة ذكر عبد الرحمن الشافعي بتراجم العاري وذيب ورواية آل المفتي.",
        "تعيين ثلاثة قيود من دفتر الأحكام المالية لسنة ١٦٨٤، مع مواضعها وصيغ أسماء القرى والمزارع والقراءات المتباينة.",
        "ربط دراسة العينات النباتية بتل المسطومة ومقابلة اسم أورم الجوز بين معجم ياقوت والدفتر المالي وقائمة الغزي.",
        "إضافة القرار المفهرس بشأن مجلس أريحا وسجلات المجالس سنة ٢٠١٧ إلى الخط الزمني.",
    ],
))

from biography_and_documents_research import add_biography_and_documents

add_biography_and_documents(d, date)
version = d["version"] = "3.9.17"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    evidenceRecords=len(d["evidence"]),
    timelineEvents=len(d["timeline"]),
    latePeople=len(d["latePeople"]),
    lateRecords=len(d["lateRecords"]),
    changes=[
        "مقابلة صور طبعة حلية البشر وترجيح ١١٠٨هـ لمولد محمد العاري، وتوثيق ثلاثة أجيال في أسرته ورحلة محمد بن محمد الأريحاوي.",
        "تعيين موضع صورة نقش كونكورديا وعنوان بحث فيسل وإضافة خبر وفاة قاضي حلب موسى الأنصاري في أريحا سنة ٨٠٣هـ.",
        "مقابلة وصف بئر كفر نجد في المصادر الوسيطة مع وصف مورد الماء عند الغزي.",
        "ربط قرار إنهاء المجالس المحلية في أريحا سنة ٢٠١٧ ببيان الرد عليه وتوثيق التاريخين في فهرس الأمر وتفريغه.",
    ],
))

from mufti_register_and_water_research import add_mufti_register_and_water_research

add_mufti_register_and_water_research(d, date)
version = d["version"] = "3.9.18"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    evidenceRecords=len(d["evidence"]),
    timelineEvents=len(d["timeline"]),
    latePeople=len(d["latePeople"]),
    lateRecords=len(d["lateRecords"]),
    changes=[
        "إضافة خمسة تعيينات لمفتي أريحا مع تواريخها وإحالاتها في دفترَي المشيخة، وإتاحة دليل طلب الصور.",
        "تعيين ملف أحوال محمد نوري، وقراءة رتبته في تذكرة ١٨٩٥ المصوّرة، وتوثيق تعيينه في إفتاء إدلب سنة ١٩٠٦ بحسب الجدول.",
        "إضافة ترجمة متحف كونكورديا للشاهد، ومقابلة وصفَي الهروي والقزويني لماء كفر نجد وتعيين موضع القرية على لوحة ١٩٤٣.",
        "ربط الخط الزمني بتصريح عن ضخ مياه أريحا سنة ٢٠١٩ وإعلان مزاد صهريج المياه سنة ٢٠٢٢.",
    ],
))

from olba_and_kafr_najd_research import add_olba_and_kafr_najd_research

add_olba_and_kafr_najd_research(d, date)
version = d["version"] = "3.9.19"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    places=len(d["places"]),
    timelineEvents=len(d["timeline"]),
    changes=[
        "مقابلة نص نقش كونكورديا وترجمته المطبوعة بشاهد أولبا المنشور سنة ٢٠٢٥، وإضافة تعيين معر تاريخ من الدراسة.",
        "إضافة وصف بئر كفر نجد عند ابن شداد وتحديد نقطة القرية الحديثة من ملف أوتشا برمز C6608.",
        "مقارنة حواصل الزيت في خمسة أسطر من تحرير حلب مع حاصل ريحا، وتوثيق تصريح عن توقف خط سيجر سنة ٢٠١٦.",
    ],
))

from nahla_waqf_and_toponyms import add_nahla_waqf_and_toponyms

add_nahla_waqf_and_toponyms(d, date)
version = d["version"] = "3.9.20"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    latePeople=len(d["latePeople"]),
    lateRecords=len(d["lateRecords"]),
    changes=[
        "مقابلة تعيين معر تاريخ في دراسة فيسل المصورة، وإضافة شواهده عن كفر نجد مع وصف ياقوت للعين الجارية.",
        "توثيق ثلاثة أجيال من النحلاويين الريحاويين، وتعيين وقفَي يحيى وابنه موسى على زاوية أبي درجين في حلب.",
        "إضافة شاهدَي ابن محفوظ والصيرفي، وتعيين موضع أمر تعداد حلب في سجل عينتاب ١٤٤، ص١٢٦.",
        "توثيق وصف زيارة كفر نجد سنة ١٩٨٠ وتصريح عن حفر آبار أريحا وتضرر شبكة نحلة سنة ٢٠٢٣.",
    ],
))

from waterworks_and_court_research import add_waterworks_and_court_research

add_waterworks_and_court_research(d, date)
version = d["version"] = "3.9.21"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    places=len(d["places"]),
    timelineEvents=len(d["timeline"]),
    changes=[
        "مقابلة مخطط حمّام سرجيلا وصورة فسيفسائه وتأريخها، وإضافة وصف سبط ابن العجمي لمنشأة إصطمك المائية.",
        "إضافة بطاقتي قسطل آل الغادري والقسطل الفوقاني وفق وصف محلي منشور، ومقابلة موقع الحمّام الصغير مع خبر إعادة تشغيله.",
        "تعيين مشروع سجلات حلب في دمشق بوصفه مسارًا لطلب صورة الحكم ١٩١ ورقم حفظ دفتره.",
        "توثيق أعمال التوسعة وفتح مقطع إدلب–المسطومة المؤقت ضمن مسار طريق أريحا.",
    ],
))

from waqf_and_site_layers import add_waqf_and_site_layers

add_waqf_and_site_layers(d, date)
version = d["version"] = "3.9.22"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    places=len(d["places"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تعيين البند ١١ والأسطر ٤٣٠–٤٣٥ من حجة المؤيد شيخ ٩٣٨ قديم للموضع المرجّح لأريحا، ومقابلته بقيد سنة ١٥٣٦.",
        "مقابلة صورة صفحة جبل أريحا والكرساني في كنوز الذهب، وصورة مخطط كنيسة دير سنبل عند بتلر.",
        "إضافة لوحة أقضية ١٩٢٦ ومقارنتها بمرسوم ١٩٣٣ وخريطة ١٩٤٣.",
        "مقابلة صور معاينتي دير سنبل في ٢٠١٥ و٢٠١٧ وتحديد البناء الموصوف في التقرير بوصفه موضع تحقيق.",
    ],
))

from aleppo_register6_and_kafr_lata import add_aleppo_register6_and_kafr_lata

add_aleppo_register6_and_kafr_lata(d, date)
version = d["version"] = "3.9.23"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    latePeople=len(d["latePeople"]),
    lateRecords=len(d["lateRecords"]),
    changes=[
        "تعيين قيدَي الكفالة والبستان في سجل محكمة حلب ٦، وإضافة بطاقات مواضع الأسماء ودليل طلب صور الصفحتين.",
        "ربط حجة المؤيد شيخ رقم ٩٣٨ قديم بالمدخل ٣٥٢ في فهرست محمد أمين وفق إحالة إيغاراشي المنشورة.",
        "مقابلة صور عين كفرلاتا وكتابة عمارة جامعها العمري المؤرخة سنة ٦٩٤هـ في تقرير ٢٠١٨.",
        "إضافة مشهدَي كفرلاتا ومئذنتها المؤرخين في الفهرس بسنتَي ١٩٤٠ و١٩٦٣.",
    ],
))

from fiscal_subtotals_and_landscape import add_fiscal_subtotals_and_landscape

add_fiscal_subtotals_and_landscape(d, date)
version = d["version"] = "3.9.24"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة مجموعَي قيد ريحا في ص٥٣٧ من دفتر ٣٩٧ وتعيين موضع البادهوا. عرض البنود في جدول جديد.",
        "تعيين صفحتَي الصرف بحلب في أيام كمال الدين الحائك وإضافتهما للمقارنة مع حساب ريحا.",
        "مقابلة قراءتَي أسماء نقش عين كفرلاتا وروايات حصار كفرلاثا وبصرفوت وتأريخ تملّكهما.",
        "إضافة اللقطة الجوية ٢٥٣٣٧ للرويحة من سنة ١٩٤٠، ومقابلة تقريري أضرار مساجد كفرلاتا سنة ٢٠٢٠.",
    ],
))

from dalloze_and_register_readings import add_dalloze_and_register_readings

add_dalloze_and_register_readings(d, date)
version = d["version"] = "3.9.25"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    places=len(d["places"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة نقشي دللوزة وصورتها الجوية ومعاينتها المصوّرة بقيد دير لوزة ووقفه في تحرير ٣٩٧.",
        "تعيين خبر تملّك كفرلاثا في متن مسالك الأبصار، ومراجعة التأريخ في ضوء اختلاف الروايات.",
        "مقابلة قيد ٢٨٥ سلطانيًا سنويًا لكفرلاتا والنيرب بصورته، وإضافة أربع قراءات إلى دليل أسماء ريحا.",
        "مراجعة قراءة الأب في قيد أبي بكر بمثال علامة الإحالة من الدفتر نفسه.",
    ],
))

from ariha_yearbooks_and_landmarks import add_ariha_yearbooks_and_landmarks

add_ariha_yearbooks_and_landmarks(d, date)
version = d["version"] = "3.9.26"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    places=len(d["places"]),
    mappedPlaces=sum(place["lat"] is not None for place in d["places"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    latePeople=len(d["latePeople"]),
    lateRecords=len(d["lateRecords"]),
    lateStats=len(d["lateStats"]),
    changes=[
        "مقابلة مديرَي أريحا وأعضاء الإدارة وصفِّ القرى والسكان في سالنامتَي حلب ١٢٩٥ و١٣١٠هـ.",
        "تعيين ملف أحوال عزيز عزت ووكالته لمديرية أريحا، وإضافة مواضع نسخة النفحات ونسختَي نور الإنصاف.",
        "مقابلة خربة اللوز على لوحة ١٩٤٣ بنقطتَي الفهرسين وإضافة نقطة مرجعية للتجمع مع وصف المدافن والكنيسة.",
        "إضافة مسقط قلعة أبي سفيان وذكر بئر جب علّون ومقابلة وصف الترميم برصد الزلزال.",
    ],
))

from archival_dates_and_ariha_administration import add_archival_dates_and_ariha_administration

add_archival_dates_and_ariha_administration(d, date)
version = d["version"] = "3.9.27"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    lateRecords=len(d["lateRecords"]),
    lateStats=len(d["lateStats"]),
    changes=[
        "مقابلة وصف كنيسة دللوزة عند بتلر وإضافة رسم برج البارة وقراءة فوردران لتأريخ تحصيناته.",
        "تعيين رقم دفتر أوقاف حلب ٥٥٦ لدى الحافظ وإظهار فرق التأريخ بين الفهرس والنشر التحقيقي.",
        "إضافة ٦٥٣ خانة و٤٬١٥٠ نسمة من سالنامة ١٣٠٥هـ ومقابلتها بأعداد النشرات اللاحقة.",
        "تعيين قرار نقل مدير ناحية أريحا في ١٩٣٧ ومصدر نطاق مشروع المياه المشترك عام ٢٠٢٣.",
    ],
))

from parallel_registers_and_heritage import add_parallel_registers_and_heritage

add_parallel_registers_and_heritage(d, date)
version = d["version"] = "3.9.28"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    places=len(d["places"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    lateRecords=len(d["lateRecords"]),
    latePeople=len(d["latePeople"]),
    changes=[
        "تعيين رقم النسخة الموازية لتحرير ٣٩٧ وصفحات ريحا في الإجمالات ٤٢٢ و٢٧٩ و٢٨٠.",
        "مقابلة مجلسَي أريحا في سالنامة ١٣٠٨هـ وإضافة سبعة مواضع أسماء، وتعيين صفحتَي عينتاب في إحالة دفتر النفوس.",
        "تعيين خبر البارة في زبدة الحلب ومقابلة وصف الأديرة ويوميات زيارة البارة وسرجيلا.",
        "إضافة صورة Tur’an من ١٩٤٠ ورصد حالة دللوزة والبارة وسرجيلا في تقارير ٢٠٢٣ و٢٠٢٦.",
    ],
))

from dated_local_sources import add_dated_local_sources

add_dated_local_sources(d, date)
version = d["version"] = "3.9.29"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    lateRecords=len(d["lateRecords"]),
    latePeople=len(d["latePeople"]),
    lateStats=len(d["lateStats"]),
    changes=[
        "توثيق مسح كنيسة البارة E.5 ومقابلة خبر حصن البارة وكفر لاتا عند ابن الوردي بتأريخ فوردران.",
        "ربط موعد أداء الديموس بالنشر الرسمي لقانون حلب، وفصل خانات أريحا وسكانها مع القرى عن مجموع قضاء إدلب في سالنامة ١٣٠٩هـ.",
        "إضافة مواضع ذكر جديدة لمسؤولي أريحا وصورتَي إفريز البارة سنة ١٩٠٥ وسرجيلا الجوية سنة ١٩٣٨.",
        "إضافة رصد البارة وسرجيلا في تقرير حالة الصون لعام ٢٠١٣.",
    ],
))

from maps_and_administration_sources import add_maps_and_administration_sources

add_maps_and_administration_sources(d, date)
version = d["version"] = "3.9.30"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    lateRecords=len(d["lateRecords"]),
    changes=[
        "قراءة صفحة طوران في مسح تشالنكو وتعيين مرجع نقش مسجد خرابات عنكور في البارة.",
        "تعيين ص٣٣ في إجمال حلب ٥٤٤ لقيد ريحا، وإضافة أرقام مراسلات إفتاء إدلب وراتب محمد نوري أفندي.",
        "ربط صور نقوش الجامع الكبير بمواضعها وإضافة نقش التجديد المؤرخ في ١٣٤٥هـ.",
        "توثيق نطاق الإيقاف المعلن للأحوال المدنية في إدلب وريفها واستئناف الخدمة في أريحا عام ٢٠٢٥.",
    ],
))

from comparative_plates_and_registers import add_comparative_plates_and_registers

add_comparative_plates_and_registers(d, date)
version = d["version"] = "3.9.31"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    lateRecords=len(d["lateRecords"]),
    latePeople=len(d["latePeople"]),
    lateStats=len(d["lateStats"]),
    changes=[
        "مقابلة طوران في مفتاح خريطة الأديرة وإضافة رسم نقش خرابات عنكور وصورة عين كفرلاتا من لوحات تشالنكو.",
        "ربط وقف المؤيد بنص السيوطي عن الاستحقاق، وإضافة قيد نصيبين للمقابلة في حساب الزيت.",
        "إضافة قيد مختار أفندي وأعداد قصبة أريحا من سالنامة ١٣٠٧هـ.",
        "توثيق اختلاف نطاق تقديرات سكان أريحا والنزوح في تقرير نيسان ٢٠١٥.",
    ],
))

from source_collations_and_scans import add_source_collations_and_scans

add_source_collations_and_scans(d, date)
version = d["version"] = "3.9.32"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تعيين ثاني مدفني ريحا في نقل بوكوك من طبعة النقوش اليونانية وإضافة شاهد قبر البارة المؤرخ بسنة ٥٢٤هـ.",
        "ترجيح قراءة ٩٦٠ لرسم البنّاك في نصيبين وتعيين رمز رف رسالة داغتكين التي تفرّغ الحكم ١٩١.",
        "ربط لقطة ١٩٣٥ وبطاقة لقطة ١٩٣٨ التي تحمل اسم عين لاروز وإضافة مواقع مشروع مياه الشرب لسنة ٢٠٢٠ في محيط أريحا.",
    ],
))

from tomb_and_local_register_readings import add_tomb_and_local_register_readings

add_tomb_and_local_register_readings(d, date)
version = d["version"] = "3.9.33"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    lateRecords=len(d["lateRecords"]),
    latePeople=len(d["latePeople"]),
    lateStats=len(d["lateStats"]),
    changes=[
        "تعيين حجرتي مغر رمضان في طبعة النقوش، وإضافة خبر تبعية سرجة في الدر المنتخب.",
        "توثيق الاستثناء الصريح للبادهوا في بسامس وإضافة أعداد قصبة أريحا وقيد مفتي إدلب من سالنامة ١٣٠٦هـ.",
        "إضافة ذكر مقبولة حلبي في جدول تعليم الإناث سنة ١٩٣٧ وتقرير معاينة فسيفساء البارة سنة ٢٠١٧.",
    ],
))

from comparative_editions_and_local_records import add_comparative_editions_and_local_records

add_comparative_editions_and_local_records(d, date)
version = d["version"] = "3.9.34"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=319,
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    lateRecords=len(d["lateRecords"]),
    latePeople=len(d["latePeople"]),
    lateStats=len(d["lateStats"]),
    changes=[
        "تعيين اتجاهَي مدفني كفرلاتا في طبعة النقوش ومقابلة خبر عبس بن عيسى وسرجة في الدرر الكامنة.",
        "إضافة قيدي تيمار جبل بني عليم من إجمال ١٢٥، وتعيين ص١٨٠ لعريضة أهالي أريحا في دفتر أحكام حلب الأول.",
        "نشر قيد موسى فهمي ومقابلة قيود إفتاء إدلب. صُححت إحالة العدد إلى ١٣١٧هـ في الإصدار ٣.٩.٣٥.",
        "إضافة بطاقة صورة الرويحة من ١٩٤٠ وتوثيق ذكر دائرة أريحا العقارية في بيان ٢٠٢٦.",
    ],
))

from title_pages_and_historical_places import add_title_pages_and_historical_places

add_title_pages_and_historical_places(d, date)
version = d["version"] = "3.9.35"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    lateRecords=len(d["lateRecords"]),
    latePeople=len(d["latePeople"]),
    lateStats=len(d["lateStats"]),
    changes=[
        "تصحيح سنة قيد موسى فهمي أفندي إلى ١٣١٧هـ من صفحة عنوان العدد ٢٧، وإضافة ذكر عز الدين أفندي مديرًا في ١٣١٨هـ.",
        "تعيين موضعَي المدفنين ٦٩١ و٦٩٢ في طبعة النقوش وإضافة تسمية سرجة بني عليم من معجم البلدان.",
        "تمييز إحالتَي بسرفوث وانتاف في هوامش تحرير ٣٩٧ وتعيين صيغة عين لاروز المنقولة عن خريطة ١٩٣٤.",
        "توثيق ورود دائرة أريحا في خطة إنشاء محطات الأرشفة العقارية في كانون الأول ٢٠٢٦.",
    ],
))

from objects_maps_and_appointments import add_objects_maps_and_appointments

add_objects_maps_and_appointments(d, date)
version = d["version"] = "3.9.36"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    lateRecords=len(d["lateRecords"]),
    latePeople=len(d["latePeople"]),
    changes=[
        "مقابلة نقشي كأس وصحن ريحا مع بطاقتَي دمبارتون أوكس، وتوثيق اختلاف قراءة اسم القلعة في خبر ١١١٩م.",
        "تعيين إحالة اسم أشنان في تحرير ٩٣، وإضافة رقمَي ملفَّي انتقال مديرين من أريحا وإليها في ١٩٠٨ و١٩١٧.",
        "قراءة اسم عين لاروز على لوحة اللاذقية–حماة وتعيين أرقام أوراق أدق للمقابلة.",
        "توثيق افتتاح مركز غسيل الكلى في أريحا في ١٧ آب ٢٠٢٦.",
    ],
))

from quarters_and_ain_laruz import add_quarters_and_ain_laruz

add_quarters_and_ain_laruz(d, date)
version = d["version"] = "3.9.37"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    places=len(d["places"]),
    mappedPlaces=sum(place["lat"] is not None for place in d["places"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    lateRecords=len(d["lateRecords"]),
    latePeople=len(d["latePeople"]),
    lateStats=len(d["lateStats"]),
    changes=[
        "قراءة قيدَي مدير الناحية في سالنامتي ١٣٢٠ و١٣٢١هـ وتوثيق أسماء المحلات الست في فهرس ١٣٢١هـ.",
        "إضافة بطاقة مروحة ريحا ومقابلة خبر ١١١١م في طبعة فوشيه، وقراءة حسابَي أشنان وإستالة من صورة تحرير ٣٩٧.",
        "إضافة نقطة عين لاروز الحديثة وفق أوتشا، وصف القرية في تعداد ٢٠٠٤، وبطاقتَي قرارَي المجلس المحلي.",
    ],
))

from yearbook_series_and_survey_records import REVIEW_DATE, add_yearbook_series_and_survey_records

add_yearbook_series_and_survey_records(d)
version = d["version"] = "3.9.38"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    date=REVIEW_DATE,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    lateRecords=len(d["lateRecords"]),
    latePeople=len(d["latePeople"]),
    lateStats=len(d["lateStats"]),
    changes=[
        "مقابلة سالنامات ١٣٢٢–١٣٢٤هـ لتوثيق أسماء مديري أريحا ونائب إدلب ومفتيها وأعداد الخانات وأسماء المحلات.",
        "مقابلة اتجاه المدفن الصخري عند برنتس وفي طبعة النقوش، وقراءة حاصل مزرعة بسرفوث في صورة تحرير ٣٩٧.",
        "إضافة خبر ألبرت الآخي عن ثلاثة مواضع وصورة باب بازيليكا بيزوس وتقرير التعاون بين أريحا والمسطومة لتوزيع المياه.",
    ],
))

from kafr_lata_and_riha_sources import add_kafr_lata_and_riha_sources

add_kafr_lata_and_riha_sources(d)
version = d["version"] = "3.9.39"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة قيدَي قرية كفرلاتا ومزرعتها في صور تحرير حلب ٣٩٧ وتعيين حصص كل حاصل.",
        "توثيق نقشي بيزوس وعتب دار مؤرخ في الرويحة، ومقابلة ريحا في معجم البلدان ومراصد الاطلاع.",
        "تعيين بطاقة سالنامة حلب ١٣١٩هـ وورقة معرة النعمان ١٩٤٥م، وإضافة يومية بيل وتقرير يعيّن أربع مدارس في ريف أريحا.",
    ],
))

from kafr_lata_names_and_fiscal_terms import add_kafr_lata_names_and_fiscal_terms

add_kafr_lata_names_and_fiscal_terms(d)
version = d["version"] = "3.9.40"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "توثيق اسم كفرلاتا في إحالة النقوش، ونقش جنائزي في الرويحة، وخبري الحصن عند ابن العديم وذكر البارة عند اليعقوبي.",
        "مقابلة بند باشخانة ريحا بمدلوله في سجلات حماة وأنطاكية، وتوضيح نطاق دفاتر النفوس المشار إليها في دليل الوصول.",
        "معاينة خريطتَي عين لاروز وأريحا لسنتي ١٩٨٠ و١٩٨٤، وإضافة وصف حديث لموضع ضريح بيزوس وإعلان مشروع مائي.",
    ],
))

from heritage_survey_and_waqf import add_heritage_survey_and_waqf

add_heritage_survey_and_waqf(d)
version = d["version"] = "3.9.41"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    places=len(d["places"]),
    mappedPlaces=sum(place["lat"] is not None for place in d["places"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تعيين المواضع التقريبية لخانات السوق والقيصرية والبازار وإتاحة بيانات مطابقة رسم المسح.",
        "مقابلة قراءة اسم كفرلاتا في نقش كوريكوس وقراءة ملخّص وقفية المؤيد في طبعة بولاق.",
        "مقارنة مقاطعتَي باشخانة والقبّان في ريحا وأنطاكية سنة ١٥٣٦ وتوثيق ورشة الموزاييك في البارة سنة ٢٠١٩.",
        "قراءة اسم نائب إدلب في صورة سالنامة حلب لسنة ١٢٩٩هـ.",
    ],
    lateRecords=len(d["lateRecords"]),
    latePeople=len(d["latePeople"]),
))

from water_landmarks_and_yearbooks import add_water_landmarks_and_yearbooks

add_water_landmarks_and_yearbooks(d)
version = d["version"] = "3.9.42"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    places=len(d["places"]),
    mappedPlaces=sum(place["lat"] is not None for place in d["places"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    lateRecords=len(d["lateRecords"]),
    latePeople=len(d["latePeople"]),
    changes=[
        "تقييد المواضع النسبية لخان المنزل وخان الشعارين وقسطل السوق وقسطل البازار، وتعيين خبر وقف منزل الضيوف في وصف الغزي.",
        "قراءة صورة مادة ريحاء في طبعة ١٨٦٧ ومقابلة شاهد كوريكوس ٤٤٥ بجمع النقوش الأربعة.",
        "قراءة بندَي باشخانة وقبّان أنطاكية في تفريغ تحرير ٣٩٧، وقيدَي الإدارة والإفتاء من سالنامتي ١٣٠٢ و١٣٠٥هـ.",
        "توثيق ورشة تعليم الخط العربي في البارة في شباط ٢٠١٩.",
    ],
))

from register_names_and_conservation import add_register_names_and_conservation

add_register_names_and_conservation(d)
version = d["version"] = "3.9.43"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    lateRecords=len(d["lateRecords"]),
    latePeople=len(d["latePeople"]),
    changes=[
        "مقابلة عنوان محلة أريحا الثانية بصورة دفتر ٣٩٧ وفهرسَين رسميين وإضافة سبع قراءات أولية من صور ص٥٣٥–٥٣٧.",
        "مقابلة خبر ألواح أورم الجوز عند ياقوت والقزويني، وتعيين إحالات كفرلاتا في فهرس جغرافية بيزنطة ودليل المواضع لسنة ١٩٤٥.",
        "قراءة اسم مختار أفندي مديرًا لأريحا في سالنامة حلب ١٣٠٦هـ.",
        "ربط تقرير رصد سنة ٢٠٢٥ ببطاقات البارة وسرجيلا والرويحة.",
    ],
))

from gazetteer_and_field_surveys import add_gazetteer_and_field_surveys

add_gazetteer_and_field_surveys(d)
version = d["version"] = "3.9.44"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    lateRecords=len(d["lateRecords"]),
    latePeople=len(d["latePeople"]),
    changes=[
        "تعيين قيد أريحا وعدد السكان الوارد لها في دليل المواضع لسنة ١٩٤٥، ومقابلته بقيد كفرلاتا.",
        "إضافة مخطط تل المسطومة في العصر الحديدي ومقابلة خبر حصن كفرلاثا في الروضتين.",
        "إضافة ثلاث قراءات من تحرير ١٥٣٦ ومراجعة قراءة رابعة، وإتاحة خانة مدير أريحا في سالنامة ١٣٠٥هـ.",
        "مقابلة توثيق سرجيلا المصوّر سنة ٢٠٢٠ بتقرير الصون عن ٢٠٢٥ ونتائج مشروع جبل الزاوية.",
    ],
))

from waqf_index_and_village_rows import add_waqf_index_and_village_rows

add_waqf_index_and_village_rows(d)
version = d["version"] = "3.9.45"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    lateRecords=len(d["lateRecords"]),
    latePeople=len(d["latePeople"]),
    changes=[
        "قراءة مدخل حجة وقف المؤيد في فهرست وثائق القاهرة، وتعيين ذكر النسخة الخطية المؤرخة في ١٩٠٩.",
        "فهرسة أسطر معربليت وكفرلاتا في تحرير ٣٩٧ وإضافة سبع قراءات أولية قابلة للبحث بحسب القرية.",
        "قراءة اسم يحيى أفندي مديرًا لريحا في سالنامة حلب ١٣٠٠هـ وتعيين النائب والمفتي في قضاء إدلب.",
        "توثيق مرحلتَي كنيسة سرجيلا، ومقابلة مربعي أريحا وكفرلاتا على خريطة ١٩٤٣، وتوثيق بدء حملة تشجير إدلب من مصيبين.",
    ],
))

from soubat_and_archival_witnesses import add_soubat_and_archival_witnesses, add_waqf_edition_check

add_soubat_and_archival_witnesses(d)
version = d["version"] = "3.9.46"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    lateRecords=len(d["lateRecords"]),
    latePeople=len(d["latePeople"]),
    changes=[
        "تعيين البطاقة الببليوغرافية لطبعة ٢٠٠٣ لحجة وقف المؤيد شيخ في دليل الوصول.",
        "مقابلة صورتَي قيد باشخانة وقبّان أنطاكية بالتفريغ، وقراءة خانة مدير ريحا في سالنامة ١٣٠٣هـ.",
        "ربط تأريخ دير سوباط بصورة مبنى المزرعة سنة ١٩٠٥ وبشواهد التوثيق والترميم والأضرار بين ٢٠١٧ و٢٠٢٦.",
    ],
))

add_waqf_edition_check(d)
version = d["version"] = "3.9.47"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    changes=[
        "مقابلة طبعة ٢٠٠٣ لحجة المؤيد شيخ وتوثيق موضع حذف أسطر أوقاف الشام التي تضم بند أريحا.",
        "ربط صفحة النص والهامش المنشورَين ببطاقة الوصول وتصويب موضع طلب صورة بند أريحا.",
    ],
))

from soubat_plans_and_rugia import add_soubat_plans_and_rugia

add_soubat_plans_and_rugia(d)
version = d["version"] = "3.9.48"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    changes=[
        "إضافة بطاقة دير سوباط في الأطلس وربطها بالمخطط التاريخي وصورة ٢٠٠٩ وتقرير الواجهتين في ٢٠٢١.",
        "توثيق اختلاف تعيين Rugia في مسار أنطاكية والبارة والمعرة بين حاشية بريهييه ودراسة فوردران.",
        "تدقيق موضع إبراهيم في تحرير ٣٩٧ وتسجيل قراءة أولية لداود في السطر الأول من ص٥٣٧.",
    ],
))

from urban_survey_and_talat import add_urban_survey_and_talat

add_urban_survey_and_talat(d)
version = d["version"] = "3.9.49"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    changes=[
        "تعيين ١٢ نقطة تقريبية إضافية لمساجد أريحا القديمة وحماماتها وزواياها وساحاتها من رسم مسح ٢٠٢٢.",
        "فتح بطاقة وصول لمخطوط تعطير النادي بإحالة منقولة إلى تاريخ – طلعت 2083 والورقة ٧/ب.",
        "توسيع مقابلة Megara وRugia، وإضافة تقرير عن تأهيل أزقة الجامع الكبير وإفادة عن أسواق الحرف.",
    ],
))

from routes_and_heritage_witnesses import add_routes_and_heritage_witnesses

add_routes_and_heritage_witnesses(d)
version = d["version"] = "3.9.50"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    changes=[
        "مقابلة مسلكَي ريحا إلى البارة على خريطة دروموند وفتح بطاقة للورقة ٧٦ في مكتبة فانسن.",
        "إتاحة نص سترابون عن ميغارا وصورة صفحة رايموند داغيلير التي تورد Roiam، ومقابلة اقتراح المشيرفة.",
        "ربط صور كنيسة بيزوس المؤرخة في ١٩٧٨ بمعاينة ١٩٩٨، وتوثيق اختلاف وصف الحمامات وجولة تقييم مسار سياحي.",
    ],
))

from baths_and_ottoman_registers import add_baths_and_ottoman_registers

add_baths_and_ottoman_registers(d)
version = d["version"] = "3.9.51"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    changes=[
        "تدقيق تاريخي الحكم ١٩١ من تفريغه وتحديث بطاقة مجمل نفوس حلب ٣٧٢٧ بتأريخه وإحالة قيد عينتاب.",
        "ربط سرجيلا بنقطة تقريبية في الأطلس ومقابلة حمّامها وصهريجها في الرحلات والدراسة والتقرير الحديث.",
        "مقابلة Roiam بمتن طبعة ١٨٦٦ وترجيح صلة اسم الحمّام الريحاوي باسم الصغير في تقريري ٢٠١٧.",
    ],
))


from waqf_bara_and_register_evidence import REVIEW_DATE as WAQF_BARA_REVIEW_DATE, add_waqf_bara_and_register_evidence

add_waqf_bara_and_register_evidence(d)
version = d["version"] = "3.9.52"
date = d["date"] = WAQF_BARA_REVIEW_DATE
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    date=date,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    changes=[
        "تحديد موضع انقطاع صور حجة وقف المؤيد شيخ في طبعة ١٩٩٤ ومقابلته بحدود نشر أوقاف الشام في طبعة ٢٠٠٣.",
        "مقابلة رسم أبي بكر في ثلاثة مواضع من تحرير ٣٩٧، وإضافة قراءة أولية في السطر الثاني من ص٥٣٧.",
        "توثيق مراحل حمّام البارة من القرن الخامس إلى العصر المملوكي، وإضافة صورة دير سوباط سنة ٢٠٠٧ وشاهدَي حالته في ٢٠١٨ و٢٠٢٣.",
    ],
))


from nuri_and_ariha_appointments import add_nuri_and_ariha_appointments

add_nuri_and_ariha_appointments(d)
version = d["version"] = "3.9.53"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    changes=[
        "إتاحة صدر تقريظ محمد نوري وخاتمته في صور ثلاث نسخ من نور الإنصاف، وتوثيق لقبه واسم والده وسنة ١٣٠٦هـ.",
        "تعيين إحالات تعيين سعد الله بك وسعد الدين أفندي في أريحا سنة ١٨٦٠ وإضافتها إلى دليل الوصول والسجلات.",
        "مقابلة مسقطَي حمّام البارة، وإضافة صورتين لدير سوباط من ١٩٩٦ وتوثيق أعمال الصون المحلية.",
    ],
))


from waqf_copies_and_kafr_lata import add_waqf_copies_and_kafr_lata

add_waqf_copies_and_kafr_lata(d)
version = d["version"] = "3.9.54"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    places=len(d["places"]),
    timelineEvents=len(d["timeline"]),
    changes=[
        "تعيين ثلاثة أرقام لحفظ نسخ موازية من دفتر أوقاف حلب ٥٥٦ وتحديث طريقة طلب أوراق أريحا.",
        "إضافة بطاقة عين كفرلاتا ذات القبّة، وتوثيق صفتها مقابل نبع شرقي آخر، وربط الشاهدين بقراءة النقش.",
        "مقابلة وصف جامع كفرلاثا في النص الجغرافي بلوحة عمارته، وإضافة صور منشورة سنة ٢٠٢٤ لعمران أريحا السكني.",
    ],
))


from wadi_ariha_and_feissel import add_wadi_ariha_and_feissel

add_wadi_ariha_and_feissel(d)
version = d["version"] = "3.9.55"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    places=len(d["places"]),
    mappedPlaces=sum(place["lat"] is not None for place in d["places"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "إتاحة صورة صفحة فيسل التي توثّق ذكر هيئة محلية في نقش عين كفرلاتا ومقابلتها بطبعة النقش.",
        "إضافة تلّ دينيت وقميناس إلى الأطلس، وتوثيق طبقاتهما وصلة الوادي بطريق ريحا في لوحة دروموند.",
        "تحديد رقمَي مقتنيات خرائط إدلب ومعرة النعمان في جامعة طوكيو، وتوثيق مياه الشرب في ناحية أريحا في تقييم ٢٠٢١.",
    ],
))


from kafr_haya_and_census_witnesses import add_kafr_haya_and_census_witnesses

add_kafr_haya_and_census_witnesses(d)
version = d["version"] = "3.9.56"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    places=len(d["places"]),
    mappedPlaces=sum(place["lat"] is not None for place in d["places"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة قيدَي كفر حايا في جبل بني عليم والباب وإضافة القرية الحديثة إلى الأطلس.",
        "توثيق دانيث ودانيث البقل في خبرَي ٥٠٩ و٥١٣هـ وإضافة دراسة آثار الحصاد في قميناس.",
        "تعيين رقم مقتنى المجلد الذي يشمل سجل عينتاب ١٤٤، وتوثيق رواية بركهارت عن إدارة ريحا سنة ١٨١٢.",
        "إضافة إطلالة جبل الأربعين المؤرخة في ٢٠١٠ وصور مقارنة العمران في كفر حايا ونحلة وكفرلاتا.",
    ],
))


from corona_and_ariha_avariz import add_corona_and_ariha_avariz

add_corona_and_ariha_avariz(d)
version = d["version"] = "3.9.57"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تحديد رقم دفتر عوارض حلب لسنة ١٨١١ ومقابلة صف قضاء أريحا في الجدول المنقول.",
        "مقابلة صور كتابة جامع كفرلاتا في ٢٠٠٩ و٢٠١٨ وإضافة إحالة إلى شواهد القبور قربه.",
        "إتاحة لقطتين من أطلس CORONA توثّقان عمران أريحا والقرى المجاورة في ١٩٦٨ و١٩٧٠.",
        "تعيين رقم جرد ثقل تلّ دينيت وإضافة إعلان مبادرة مجلس أريحا لتنظيم الأرصفة والطرق سنة ٢٠٢٦.",
    ],
))


from mastuma_and_ariha_routes import add_mastuma_and_ariha_routes

add_mastuma_and_ariha_routes(d)
version = d["version"] = "3.9.58"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "توثيق مخطط أثقال النول في تل المسطومة وإضافة قراءة ثانية لوظيفة المبنى الجنوبي.",
        "تصحيح رابط ابن العديم إلى خبر عين الكرساني ومقابلة عينَي ريحا وكفرلاثا في طبعتين.",
        "تسجيل إحالة جباية تيمارات أريحا سنة ١٧٩٢ وإضافة رقم دفتر تيمارات حلب المفهرس لسنة ١٢٠٨هـ.",
        "تدقيق قراءة لوحة الطرق والقرى لحالة الأرض سنة ١٩٨١ وتوثيق دراسة تأهيل طريق جبل الأربعين وأولوية الموقع السياحية.",
    ],
))


from directory_and_court_catalogues import add_directory_and_court_catalogues

add_directory_and_court_catalogues(d)
version = d["version"] = "3.9.59"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تفريغ خمسين قيدًا وتوابع القرى في ناحية أريحا سنة ١٩٥٢، وربطها بالأطلس والبحث وتنزيل CSV.",
        "توثيق صور البارة من زيارة ١٩٩٨ وربط أسماء الحصون في خبر ابن عساكر بروايات جبل بني عليم.",
        "تعيين مواضع تفريغ أحكام حلب ٥ وأوامر حلب ١٠ ومراجعة حدود دراسة الدفتر التاسع.",
        "إضافة قرار المركز الثقافي سنة ١٩٧١ وقراءة خطة مسح مباني مدينة أريحا سنة ٢٠١٧.",
    ],
))


from administrative_comparison_and_local_witnesses import add_administrative_comparison_and_local_witnesses

add_administrative_comparison_and_local_witnesses(d)
version = d["version"] = "3.9.60"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة ٩٤ اسمًا من دليل ناحية أريحا لعام ١٩٥٢ بأربعة جداول من تعداد ٢٠٠٤ وإتاحة النتائج في الأطلس وملف CSV.",
        "إضافة وصف مدفن دير سنبل، وخبر بديثا في أوقاف الخانقاه القديمة، وقراءة معرزاف في مصادر العصور الوسطى ودفتر التحرير.",
        "تسجيل قانون إحداث محافظة إدلب سنة ١٩٥٧ ونقل مرسوم سنة ١٩٦٣ بشأن تبعية دير سنبل وشنان ومركيا.",
        "توثيق النطاق الجغرافي لطلب عروض توريد مياه الشرب في ناحية إحسم سنة ٢٠٢٢.",
    ],
))


from shnan_baserfout_and_census_sources import add_shnan_baserfout_and_census_sources

add_shnan_baserfout_and_census_sources(d)
version = d["version"] = "3.9.61"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تعيين صفَّي مدينة أريحا ومنطقتها في تعداد ١٩٧٠ وربطهما بصور الجداول، وإضافة بطاقة دليل ١٩٦٨ المطبوع.",
        "توثيق مبنى شنان الشرقي وبعض واجهات المدافن المؤرخة في دير سنبل والمغارة والبارة.",
        "إضافة رسم بسرفوث في وثيقة ١١٦٨ ومقارنة فرضية بزابور بالشواهد العربية والعثمانية.",
        "مقابلة قيد الرامي وبسامس وجوزف في ناحية الزاوية وتعيين اختلاف عنوانها في إحالتين إلى تحرير ١٠٤٠.",
        "توثيق محاور توسيع المخطط التنظيمي ومنطقة أريحا الصناعية المقترحة سنة ٢٠٢٦.",
    ],
))


from inscriptions_waqf_and_reference_boundaries import add_inscriptions_waqf_and_reference_boundaries

add_inscriptions_waqf_and_reference_boundaries(d)
version = d["version"] = "3.9.62"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة نقشي مدفنَي دير سنبل والبارة وحجر حدّ الكنيسة في صور صفحات الطبعة النقشية.",
        "ربط خبر بديثا العائد لأواخر العصور الوسطى بقيدها العثماني الصريح في وقف خانقاه نور الدين.",
        "تعيين صفحة كلود كاهن في بحث موقع بسرفوث وإضافة موضع أريحا ضمن محافظة إدلب في خريطة سنة ١٩٦٧.",
        "إتاحة طبقة اختيارية لحدود أربع نواحٍ من أوتشا وملف GeoJSON مع الرموز والمصدر والترخيص.",
    ],
))


from deir_sunbul_bzabour_and_community_records import add_deir_sunbul_bzabour_and_community_records

add_deir_sunbul_bzabour_and_community_records(d)
version = d["version"] = "3.9.63"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "إضافة رسم مدفن دير سنبل في اللوحة ٨١ ونشر نقوش المدافن. راجع تصحيح تأريخ اللوحة في الإصدار 3.9.64.",
        "تعيين اسم المقشاتية من رواية الطباخ وإضافة قيد مزرعة بديتا في يد أهالي القرية سنة ١٥٣٦.",
        "مطابقة مرجع قرية بزابور في دليل ١٩٤٥ بلوحة اللاذقية–حماة بعد تمييز رمز القرية عن علامة الارتفاع، وربطه بفرضية موضع بسرفوث.",
        "إتاحة مقابلة أسماء جداول تعداد ٢٠٠٤ وسبعة مواضع إضافية من دليل ١٩٥٢ بسجل رموز التجمعات لعام ٢٠١٨.",
        "مقابلة بيان مؤسسة وطن وتقرير فرش عن مشروع تجهيز محطتي المياه في أريحا بالطاقة الشمسية.",
    ],
))


from tomb_documents_and_conservation import add_tomb_documents_and_conservation

add_tomb_documents_and_conservation(d)
version = d["version"] = "3.9.64"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تصحيح تأريخ مدفن اللوحة ٨١ في دير سنبل إلى تموز ٤٢٠م بالرجوع إلى شرح دو فوغويه.",
        "تعيين ترتيب بسرفوت وكفرلاثا وذكر جفري بلنك في صورتَي نص ابن العديم.",
        "توثيق صف خانات إدلب وأريحا وسرمين ومعرة مصرين في صورة وثيقة سنة ١٨٨١.",
        "تمييز قيدَي دير سنبل في دليل ١٩٤٥ بمربعي لامبرت وإضافة تقييم صون البارة في ٢٠٢٦.",
    ],
))


from paintings_memoirs_and_census_access import add_paintings_memoirs_and_census_access

add_paintings_memoirs_and_census_access(d)
version = d["version"] = "3.9.65"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة تاريخ مدفن ليبانيوس بوصف الطلاء الأحمر وتعيين رسم كسرة الباب البازلتي المجاور.",
        "الرجوع إلى عبارتي رَيّ ودوسو في خلاف موضع بسرفوث ومقابلتهما بنص ابن العديم ووثيقة الإسبتارية.",
        "توثيق زيارة سعيد باشا لمغارة الأربعين وتعيين قائمتي إدلب وإحالة خريطة الولاية في تقرير الخانات.",
        "تعيين مجلد إدلب وبكرته في تعداد ١٩٦٠ وإضافة بطاقة وصول مفصّلة.",
        "توثيق حملة سرجيلا تتنفس ومشاركة أهالي أريحا والبارة في حزيران ٢٠٢٦.",
    ],
))

from photographs_and_historical_locators import add_photographs_and_historical_locators

add_photographs_and_historical_locators(d)
version = d["version"] = "3.9.66"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "توثيق صور المنزلين ١ و١٨أ وعتبة باب كنيسة دير سنبل من مجموعة فرانك كيدنر.",
        "مقابلة بئر كفر نجد عند الهروي بوصف العين عند ياقوت وشاهدي ابن العديم وابن شداد.",
        "تمييز قيود كفرلاتا وتل مروان وتعيين خمس صفحات من تحرير ١٠٤٠، واستكمال نطاق طلب عوارض أريحا.",
        "مقابلة بطاقتي خريطتي إدلب وسراقب بمواصفات الشبكة في دراسة تل آفس.",
        "إضافة الجولة التعليمية في سرجيلا والبارة بتاريخ ٢٤ كانون الأول ٢٠٢٦.",
    ],
))

from register_originals_and_villa import add_register_originals_and_villa

add_register_originals_and_villa(d)
version = d["version"] = "3.9.67"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مطابقة مخطط بتلر وصور كيدنر مع الفيلا الواردة في تقرير أضرار دير سنبل لسنة ٢٠١٧.",
        "إضافة وصف القزويني لعين كفر نجد إلى مقابلة الشواهد الوسيطة.",
        "قيد مزرعة كفرلاتا في مطَخ وقيد تل مروان في الروج من صور أصل تحرير ٣٩٧ والتفريغ الرسمي.",
        "تعيين صف كفر نجد في دليل ١٩٤٥ باسمها العربي واللاتيني وخانة السكان ومرجع الشبكة.",
    ],
))


from ariha_and_kafr_ziba_witnesses import add_ariha_and_kafr_ziba_witnesses

add_ariha_and_kafr_ziba_witnesses(d)
version = d["version"] = "3.9.68"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "إضافة تل كفر نجد من خريطة المسح الأثري لسهل إدلب، مع مفتاح يميّز التل عن التجمع الحديث.",
        "توثيق رسم أريحا وموقعها في خريطتي ترجمة ابن شداد المنشورتين لدى المعهد الفرنسي.",
        "مقابلة قيد قرية Kefr-Zibv[a] في أصل تحرير ٣٩٧ بتفريغه، وتعيين إحالة تحرير ١٠٤٠ ص٩٠١.",
        "تتبّع كفر زيبا بين دليل ١٩٤٥ ودليل ١٩٥٢ وتعداد ٢٠٠٤، وتوثيق جولة جامعة إدلب إلى جبل الأربعين وسرجيلا.",
        "تحديث بطاقة تقرير أضرار دير سنبل وربطها بتعيين المنزل ١ المبني على مقابلة المخطط والصور.",
    ],
))


from mastuma_and_summaq_witnesses import add_mastuma_and_summaq_witnesses

add_mastuma_and_summaq_witnesses(d)
version = d["version"] = "3.9.69"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تعيين مرجع مسح التلال حول المسطومة لسنة ١٩٩٣ وإضافة بطاقة وصول إلى التقرير.",
        "مقابلة اسم إصطمك ووصف قناطرها عند ابن العديم بقيد الموضع في تحرير جبل السماق، مع إحالة إلى المسطومة.",
        "مقابلة قيد كفر أنجد في أصل تحرير ٣٩٧ وتعيين صفحتي الإحالة في تحريرَي ٩٣ و١٠٤٠.",
        "تعيين موضعَي كفر زيبا وكفر نجد باللوحة الطبوغرافية لسنة ١٩٤٣ ومقابلتهما بدليل ١٩٤٥.",
        "توثيق خرائط ومقترحات ورشة إيوآف المعمارية لأريحا سنة ٢٠١٧.",
    ],
))


from mastuma_inscription_and_service import add_mastuma_inscription_and_service

add_mastuma_inscription_and_service(d)
version = d["version"] = "3.9.70"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "إضافة لوحة نقش أشتاماكو من بوابات بلاوات، وتأريخي كينغ وغرايسون، وترجيح تعيينها بالمسطومة.",
        "تصحيح نسبة وصف قناطر إصطمك إلى فصل جبل السماق ومقابلة صيغتي النص.",
        "قراءة قيدَي البريج وتل اللوف من أصل التحرير، وتحديد إحالة إضافية إلى ص٩٧٠ من تحرير ١٠٤٠.",
        "تعيين صف المسطومة في دليل ١٩٤٥ وإظهار فرق موقع رمزه على لوحة ١٩٤٣ عن المرجع الشبكي المنشور.",
        "إضافة شهادات تُبيّن نطاق خدمة محطة المسطومة لأريحا والقرى المجاورة، ومتابعة أزمة الضخ في ٢٠١٨.",
    ],
))


from qminas_and_istamak_witnesses import add_qminas_and_istamak_witnesses

add_qminas_and_istamak_witnesses(d)
version = d["version"] = "3.9.71"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "إضافة ديري إصطمك وQWMYS MNSʾ من جدول المراسلات السريانية، وبيان اختلاف الباحثين في تعيين اسم قميناس.",
        "إضافة مدخل أقميناس عند ياقوت ومقابلته بقيد القرية في أصل تحرير حلب ٣٩٧ وذكر حصة وقف مدرسة قانبك الرماح.",
        "مقابلة سطر قميناس في دليل المواضع لسنة ١٩٤٥ باسمي القرية والتل على لوحة اللاذقية–حماة.",
        "توثيق تطور نتيجة تحقيق الأمم المتحدة في واقعة قميناس بين تقريرَي آب وتشرين الأول ٢٠١٦.",
    ],
))


from como_and_waqf_records import add_como_and_waqf_records

add_como_and_waqf_records(d)
version = d["version"] = "3.9.72"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة نقش كومو المؤرخ إلى ٤٠١م بقراءة بيراغي وتعيين دوسو المحتمل لقميناس.",
        "تعيين مرجع حجة قانباي الرماح المملوكية ومقابلة قيد وقف فقرو في أصل تحرير حلب.",
        "إضافة رسم قيناس في ناحية سراقب ورسم المسطومة في ناحية أريحا من دليل ١٩٥٢.",
        "إضافة إعلان الهيئة الوطنية للمفقودين بشأن بلاغ الرفات أثناء توسعة طريق أريحا–إدلب.",
    ],
))


from manuscript_and_map_witnesses import add_manuscript_and_map_witnesses

add_manuscript_and_map_witnesses(d)
version = d["version"] = "3.9.73"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تعيين رقم مخطوط المراسلات السريانية ومواضع اسمي إصطمك ودير أندريا، وتوثيق اختلاف تأريخ الاتفاق الثاني.",
        "مقابلة ترجمة واقف المدرسة عند ابن إياس وحصص قيد معرزاف في أصل تحرير حلب ٣٩٧.",
        "قراءة اسمَي Menâz وStumak على خريطة بلانكنهورن لشمال سورية.",
        "إضافة توثيق براء الشامي ومشروع الشعراء الألف من مقابلة وبيان للناشر.",
    ],
))


from historical_names_and_road_records import add_historical_names_and_road_records

add_historical_names_and_road_records(d)
version = d["version"] = "3.9.74"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة ترقيم اتفاقَي الأديرة السريانية بين فهرس رايت المطبوع وتفريغه الرقمي.",
        "إضافة صورة مدخل إقميناس في مراصد الاطلاع، ومقابلة Emine في النص اللاتيني بإحالتَي رَيّ ودوسو وخريطة بلانكنهورن.",
        "مقابلة حاصل سراقب وجوباس وحصة وقف قانبك الرماح في صور تحرير حلب ٣٩٧.",
        "توثيق مسار طريق معرة النعمان إلى أريحا نحو ١٩٤٧م وإفادة محمد أيهم سليمان عن ذاكرة النزوح.",
    ],
))


from qminas_and_road_witnesses import add_qminas_and_road_witnesses

add_qminas_and_road_witnesses(d)
version = d["version"] = "3.9.75"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة قميناس وتلها بين لوحة اللاذقية–حماة لسنة ١٩٤٣ وتقرير شوقي شعث.",
        "إتاحة صورة وصف عين كفر نجد في طبعة وُستنفلد لآثار البلاد لسنة ١٨٤٨.",
        "مقابلة مجموعَي قيد أقميناس وصورة سطر مزرعة زيتوني في تحرير حلب ٣٩٧.",
        "توثيق تصنيف طريق المعرة–أريحا سنة ١٩٤٧ ومراحل تأهيل طريق إدلب–أريحا في ٢٠٢٦.",
    ],
))


from excavation_and_route_witnesses import add_excavation_and_route_witnesses

add_excavation_and_route_witnesses(d)
version = d["version"] = "3.9.76"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تعيين مخطط حفريات قميناس عند الحافة الشمالية للقرية ومقابلته برسم تل قميناس على لوحة ١٩٤٣.",
        "مقابلة رواية اللوح القبلي في أورم الجوز في صورة طبعة القزويني لسنة ١٨٤٨.",
        "تعيين رقم رسالة متسلّم حلب التي تذكر ريحا بين الأقضية سنة ١٨٢٩، وتوثيق عين آسية في وصف الجندي.",
        "إدراج تصريح تشرين الأول عن مقاطع طريق أريحا وإعلان إنجاز تأهيل طريق كفرنبل–أورم الجوز.",
    ],
))


from inscription_and_district_witnesses import add_inscription_and_district_witnesses

add_inscription_and_district_witnesses(d)
version = d["version"] = "3.9.77"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تعيين إحالة فيسل وقراءة نقش كومو المنقولة عن سانّاتسارو وإضافة مواصفات حفظ اللوح.",
        "إضافة بطاقة نسخة باريس من كتاب الهروي لمقابلة نص بئر كفر نجد.",
        "تعيين الحكم العثماني لسنة ١٧٩٣ الذي يذكر قلعة في ريحا وإحالة البلاغ الإداري لسنة ١٩٦١.",
        "توثيق وصول جولة تقييم مسار معرة النعمان السياحي إلى أريحا وجبل الأربعين.",
    ],
))


from ledger_and_administrative_witnesses import add_ledger_and_administrative_witnesses

add_ledger_and_administrative_witnesses(d)
version = d["version"] = "3.9.78"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    lateRecords=len(d["lateRecords"]),
    latePeople=len(d["latePeople"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "ربط صور أدوات قميناس وتأريخها بعرض مقتنيات جامعة تسوكوبا.",
        "تحديد ناسخ مخطوط الهروي وتاريخ فراغه من مقدمة شِفِر.",
        "توثيق حساب مقاطعة أريحا وكفر نجد ومقابلته بخبر القلعة العثماني.",
        "تعيين أريحا في صف نواحي قضاء إدلب عام ١٩٣٦ وتوثيق دراسة مسار جبل الأربعين.",
    ],
))


from bulletin_and_manuscript_witnesses import add_bulletin_and_manuscript_witnesses

add_bulletin_and_manuscript_witnesses(d)
version = d["version"] = "3.9.79"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    lateRecords=len(d["lateRecords"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة تبعية ناحية أريحا بص٣٢ من أصل النشرة الرسمية لسنة ١٩٣٦.",
        "تعيين أوراق كتاب الهروي في مجموع فيينا وتحديد موضع إيداع الأنصال في قميناس.",
        "توثيق ذكر سكان أريحا في حكم رسوم القطن من دفتر أوامر حلب ٢٣.",
        "إضافة حديث أمينة متحف إدلب عن نتائج المسوحات ومخاطر التوسع العمراني في البارة.",
    ],
))


from mufti_family_dossier import add_mufti_family_research

add_mufti_family_research(d)
version = d["version"] = "3.9.80"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    archives=len(d["archives"]),
    timelineEvents=len(d["timeline"]),
    lateRecords=len(d["lateRecords"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "توسيع ملف آل المفتي بين رواية الغزي وملفات المشيخة والسالنامات.",
        "مقابلة قيد مدرسة الشيخ ديب في أربعة أعداد وتعيين بانيها ومدرّسها.",
        "إضافة شاهد سنة ١٣٢٦هـ على إفتاء محمد نوري وقيد عريضة الزاوية سنة ١٩١٠.",
        "توثيق قائمة المؤلفات وفروع البحث في محمد مظهر والأسماء المماثلة.",
    ],
))


from jarade_and_earthquake_research import add_jarade_and_earthquake_research

add_jarade_and_earthquake_research(d)
version = d["version"] = "3.9.81"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة ذكر ريحا إدلب في قصيدة زلزال ١٨٢٢ ودراسة الأضرار وتمييزها من ريحا فلسطين في خبر ٤٢٥هـ.",
        "إضافة بطاقة جرادة التي تربط وصف عمارتها بقيدها الإداري في دليل ١٩٥٢ وتقريرَي الصون لسنتَي ٢٠١٥ و٢٠٢٠.",
        "مقابلة مساحة مكوّن الرويحة وجرادة مع النصين المنشورين لحدود مواقعه الأثرية.",
        "توثيق تداول رواية الجامع والسباطات في مطوية محافظة إدلب لسنة ٢٠٢٦.",
    ],
))


from maarrat_ulya_and_maatrem import add_maarrat_ulya_research

add_maarrat_ulya_research(d)
version = d["version"] = "3.9.82"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة خبر وقف جامع تغري بردي في معرة العليا بصورة تحرير ١٥٣٦ وتدوين حصص الأوقاف وفرق الجمع.",
        "تمييز معرة العليا ومعلتاية ومعترم بخرائط ١٩٤٣ ودليلَي ١٩٤٥ و١٩٥٢.",
        "إضافة نقطتي معارة عليا ومعترم الحديثتين وتدقيق تابعَي معترم في دليل ١٩٥٢.",
        "مقابلة وصف قلعة معترم في تقريرَي ٢٠١١ و٢٠٢٦ ببحث تحديد نخاشِّه في العصر البرونزي.",
    ],
))


from mufti_family_witnesses import add_mufti_family_witnesses

add_mufti_family_witnesses(d)
version = d["version"] = "3.9.83"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "إثبات صيغة اسم محمد نوري آل المفتي من تقريظ بيروت سنة ١٣٣١هـ وتوثيق صلته بأدباء معرة النعمان.",
        "تعيين خبر مظهر الريحاوي وشيخه عبد الرحمن الحجار في طبعة الطباخ الأولى ومقابلته بالسجلات.",
        "تتبّع طبعات النفحات في المكتبات والفهارس حتى ٢٠٢٥ وتعيين موضع إحالة تعطير النادي في دار الكتب المصرية.",
    ],
))


from ruj_basin_research import add_ruj_basin_research

add_ruj_basin_research(d)
version = d["version"] = "3.9.84"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "توثيق مجمّع تلال الكرخ وتأريخ أقدم طبقات عين الكرخ من تقارير البعثة الأثرية.",
        "ضبط كورة الروج عند ياقوت ومقابلة ناحية الروج وقيود الكرخ وحيلا والبالعة بتحرير ١٥٣٦.",
        "قراءة ص٧٢١ من المقتبس ومقابلة ذكر عرى وحيلا في دليل التقسيمات الإدارية لسنة ١٩٥٢.",
        "تتبّع بحيرة البالعة السابقة ونفق التصريف وخزان الري ومراحل تأهيله إلى ٢٠٢٦.",
    ],
))


from ariha_names_and_waqf import add_ariha_names_and_waqf

add_ariha_names_and_waqf(d)
version = d["version"] = "3.9.85"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "إضافة قراءات أولية لأسماء الآباء وعلامات الإحالة في ستة مواضع من تحرير ريحا ١٥٣٦.",
        "تعيين قيد وقف قانباي في فهرست أمين ومكان نشر نسخة ١٩٠٩ في رسالة جامعية سنة ١٩٧٥.",
        "مقابلة تواريخ وقف قانباي بين الفهرس ودراستَي إيغاراشي وتحديث مسار طلب حجة الوقف.",
    ],
))


from mufti_family_collation import add_mufti_family_collation

add_mufti_family_collation(d)
version = d["version"] = "3.9.86"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "قراءة اسم أحمد مظهر أفندي شيخ ديب من صورة الطبعة الأولى للطباخ ومقابلته بشواهد محمد مظهر.",
        "تعيين رضوان في غَرزان ومقابلة اختلاف المواضع والنيابة والإفتاء في ترجمتَي محمد نوري.",
        "تعيين رقمي نسختي الفرقان الدامغ في مكتبة أتاتورك لطلب الصفحات عن زاوية أريحا.",
        "تتبّع تداول خبر الأسرة في دراسة ٢٠٢٠ وتوثيق الإفتاء والتعليم وزاوية الكيالي في القرن العشرين.",
    ],
))


from jarade_avariz_and_road import add_jarade_avariz_and_road

add_jarade_avariz_and_road(d)
version = d["version"] = "3.9.87"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "توثيق ساحة الرويحة وتمييز برج جرادة المدني من برج الكنيسة بالصور والمخطط التاريخي.",
        "ضبط مواضع ست علامات إحالة إضافية في تحرير ريحا ومقابلة بنية دفتر عوارض ٦٧٨.",
        "توثيق تاريخ الجاهزية الفنية وإعادة فتح محور اللاذقية–أريحا عند جسر القساطل.",
    ],
))


from mufti_ahdali_research import add_mufti_ahdali_research

add_mufti_ahdali_research(d)
version = d["version"] = "3.9.88"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "قراءة طبعة القول الأعدل المصوّرة وتوثيق أبوة محمد ديب لمظهر ومقابلة مسار صهيون وإدلب.",
        "تعيين نسخ شرح عبد الرحمن العاري في برلين والأزهر والرياض وحلب ومقابلة صلات بيت العاري وذيب.",
        "ضبط اسم مفتي حلب أحمد الزويتيني وقراءة اسم محمد نوري آل المفتي الأريحاوي على غلاف طبعة النفحات سنة ٢٠٢٥.",
    ],
))


from park_and_landscape import add_park_and_landscape

add_park_and_landscape(d)
version = d["version"] = "3.9.89"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تعيين رسم متنزه الرويحة وجرادة في خريطة اليونسكو وقياس الفرق بين مساحة الرسم والمساحة المدرجة.",
        "توثيق نطاق آثار الحقول القديمة وصورة عام ١٩٤٥ ومخطط المسح وقرار الصون لسنة ٢٠٢٦.",
        "مقابلة روايات سيل وادي بني عليم وشنان سنة ٤٦٠هـ، وإضافة شاهد سرمين إلى بحث قياس الزيت في تحرير ريحا.",
    ],
))


from mufti_office_and_family_research import add_mufti_office_and_family_research

add_mufti_office_and_family_research(d)
version = d["version"] = "3.9.90"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "قراءة اسم أحمد مظهر أفندي قاضي جسر الشغور في سالنامة المشيخة سنة ١٩١٦، ومقابلته بالصيغ التي أوردها الغزي والطباخ والأهدلي.",
        "مقابلة تتابع محمد هلال والحاج أحمد وطاهر في إفتاء إدلب بالسالنامات ودفتر المشيخة المنقول.",
        "تعيين شاهد برهان الدين في الإفتاء سنة ١٩١٦، ومراجعة رواية التعيين والنسب وحلقة محمد العاري وشيخه في إدلب.",
    ],
))


from afis_and_historical_grid import add_afis_and_historical_grid

add_afis_and_historical_grid(d)
version = d["version"] = "3.9.91"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "إضافة تل آفس إلى الأطلس، وتوثيق قطاعات التحصين ومسلّة زكّور ونشرها سنة ١٩٠٧، ومسار حفظ لقى البعثة في حماة.",
        "مقابلة أسفونا وجوزن بأشعوبا وجوزف في روايات القرن الخامس الهجري، وتحقيق صلة الحصن بسفوهن.",
        "حساب فرق الحاصل في حصص معرة العليا وتعيين مرجعي معلتاية ومعيان على شبكة الخريطة التاريخية.",
    ],
))


from mufti_beylan_and_aleppo import add_mufti_beylan_and_aleppo

add_mufti_beylan_and_aleppo(d)
version = d["version"] = "3.9.92"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة أربعة أعداد من سالنامة حلب وتعيين قيد نوري أفندي في نيابة بيلان سنة ١٣٠٢هـ.",
        "توثيق أسرة مصطفى ابن محفوظ وصلاتها بالأزهر وإفتاء إمبابة، ومقابلة بياناته بمصطفى والد محمد نوري.",
        "قراءة اسم محمد ديب الريحاوي في قائمة تلاميذ هاشم عيسى في حلب، ومقابلته بترجمة المشيخة وشهادة الأهدلي.",
    ],
))


from asfuna_gazetteer_and_cadastre import add_asfuna_gazetteer_and_cadastre

add_asfuna_gazetteer_and_cadastre(d)
version = d["version"] = "3.9.93"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "توثيق مواضع ألواح تل آفس وقراءة وصف أسفونا وسفوهن في المعجم وخبر جناح الدولة سنة ٤٩٦هـ.",
        "مقابلة معترم ومعيان ومعلتاية بقائمة الناحية والتحقق من جرد ٤٣ ورقة من خرائط المسح الفرنسي.",
        "مقابلة صيغ التاريخ في ثلاثة أوامر عثمانية وتوثيق تصريح لاحق عن مرحلة صون الرويحة.",
    ],
))


from mufti_sahyun_ajlun_and_verse import add_mufti_sahyun_ajlun_and_verse

add_mufti_sahyun_ajlun_and_verse(d)
version = d["version"] = "3.9.94"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "قراءة اسم محمد نوري أفندي نائبًا لصهيون في سالنامة ولاية سورية ومقابلته بشهادة الأهدلي وملف المشيخة.",
        "تعيين قيدَي محمد نوري في نيابة عجلون سنة ١٨٩٠ و١٨٩١ ومقابلة شاغلي الخانة في الأعداد المحيطة.",
        "توثيق تقريظَي محمد نوري الريحاوي وأحمد مظهر أريحاوي في قلادة النحر، ومقابلة الاسم بقيد قاضي الجسر.",
    ],
))


from mufti_insaf_and_local_witnesses import add_mufti_insaf_and_local_witnesses

add_mufti_insaf_and_local_witnesses(d)
version = d["version"] = "3.9.95"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "إضافة تقريظ محمد نوري ابن الحاج مصطفى المفتي الريحاوي سنة ١٣٠٦هـ وأرقام حفظ نسخ نور الإنصاف.",
        "تعيين مواضع العثور على نقوش تل آفس في المنطقتين A وG، وقراءة خبرَي مسح جبل بني عُلَيم وكتابة نحلة.",
        "إضافة ثلاث قراءات أولية من دفتر التحرير ٣٩٧ ومقابلة عددي أبواب أريحا وتوثيق توسعة طريق المسطومة.",
    ],
))


from mastuma_nahla_and_sayyaf_waqf import add_mastuma_nahla_and_sayyaf_waqf

add_mastuma_nahla_and_sayyaf_waqf(d)
version = d["version"] = "3.9.96"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة طبقات تل المسطومة بسياقات اللقى وتعيين راوي خبر كتابة نحلة في صورة كتاب ابن العديم.",
        "قراءة وقف السياف في كفرلاتا، وضبط سياق ذكر فؤاد أفندي في نهر الذهب، وإضافة خريطة دوسو.",
        "إضافة بطاقة تعميم مياه المسطومة وتقارير مراحل نقل الشبكات في توسعة طريق إدلب–أريحا.",
    ],
))



from mufti_court_and_school_research import add_mufti_court_and_school_research

add_mufti_court_and_school_research(d)
version = d["version"] = "3.9.97"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "قراءة تصديق الدردري وتعيين قيد نوري الريحاوي رقم ١١٢ لسنة ١٣٢١هـ، وتصحيح الخلط بين سنة القيد وسنة نسخ المشجّرات.",
        "مقابلة صفّي المدرسة الكريميّة ومدرسة الشيخ ديب في أربعة أعداد من سالنامة المعارف.",
        "إضافة مواضع طلب أصول السجلين وحجج الأوقاف، ومسار البحث عن عقود دائرة أريحا في القرن العشرين.",
    ],
))



from ruweiha_and_local_research import add_ruweiha_and_local_research

add_ruweiha_and_local_research(d)
version = d["version"] = "3.9.98"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تعيين البيوت المرقّمة في الرويحة ومقابلة تاريخ حصن كفرلاتا في طبعتين وموضعين من بغية الطلب.",
        "إضافة عينتين من تحرير أريحا وإظهار رسم الإحالة تحت عثمان، مع بيان حدود القراءة.",
        "إضافة شاهدَي التعليم في أريحا وتعز ووصف خط أريحا وبنش، وربط إحالات خبر العقود العقارية بمصدره الواحد.",
    ],
))



from kafr_lata_waqf_and_court_research import add_kafr_lata_waqf_and_court_research

add_kafr_lata_waqf_and_court_research(d)
version = d["version"] = "3.9.99"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تعيين قيدَي القدس المحال إليهما في وقف كفرلاثا ومقابلتهما بحصة القدس في تحرير ٣٩٧.",
        "مقابلة مخطط كنيسة بيزوس والضريحين وقائمة حصون جبل بني عليم في التاريخ الباهر.",
        "توثيق نطاق محكمة الصلح في أريحا سنة ١٩٥٣، وإضافة شاهدين على إمدادات المياه في جداريا وكورين.",
    ],
))


from mufti_early_yearbooks_and_print import add_mufti_early_yearbooks_and_print

add_mufti_early_yearbooks_and_print(d)
version = d["version"] = "3.9.100"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "قراءة قيد هلال أفندي في أربعة أعداد مبكرة من سالنامة حلب ومقابلتها بجدول إفتاء أريحا وإدلب.",
        "مقابلة أختام عريضة أريحا في بحث أحمد بن مصطفى، وتعيين ترجمة يحيى مفتي أنطاكية.",
        "تعيين الإحالة إلى تاريخ الفراغ من النفحات الهدائية ومقابلة بيانات تداول طبعتها في ٢٠٢٥.",
    ],
))


from idlib_museum_and_kiepert_research import add_idlib_museum_and_kiepert_research

add_idlib_museum_and_kiepert_research(d)
version = d["version"] = "3.9.101"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تعيين لقى المسطومة وآفس في وصف متحف إدلب وشواهد الإشغال الإسلامي في سرجيلا والبارة.",
        "مقابلة رسوم الزيتون في قانون لواء حلب بموضع حساب الزيت في تحرير ريحا.",
        "قراءة أسماء أريحا والقرى من لوحة كيبرت وتوثيق تقرير الصهاريج وبطاقة تعميم المياه.",
    ],
))


from jerusalem_agencies_and_ariha_sewerage import add_jerusalem_agencies_and_ariha_sewerage

add_jerusalem_agencies_and_ariha_sewerage(d)
version = d["version"] = "3.9.102"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تعيين المحاسبة ووكالات جباية وقف كفرلاثا في فهارس القدس، ومقابلة المقطوع المشترك مع قيد التحرير.",
        "توثيق مقارنة فخار المسطومة وآفس، وموضع مسجد البارة ونشر دراسة حفرياته.",
        "مقابلة طبعتي كيبرت ١٩٠٧ و١٩١٦، وتعيين صفوف الصرف في مدينة أريحا والقرى سنة ٢٠٠٨.",
    ],
))


from mufti_nasim_manuscript import add_mufti_nasim_manuscript

add_mufti_nasim_manuscript(d)
version = d["version"] = "3.9.103"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "قراءة اسم محمد نوري وأبيه مصطفى وجدّه محمد من صدر مخطوط نسيم الصبا، ومقابلته بتقريظ نور الإنصاف وجدول المشيخة.",
        "تعيين موضع صورة المخطوط وتاريخ إتاحتها، وتتبع صلته بأبي الهدى الصيادي ومحمد مهدي الرواس.",
        "مقابلة ترجمة محمد بن محمد الأريحاوي بين أريحا ومصر وحلب لتدقيق الأسماء في بحث قرابة الأسرة.",
    ],
))


from afis_bara_and_land_registers import add_afis_bara_and_land_registers

add_afis_bara_and_land_registers(d)
version = d["version"] = "3.9.104"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تعيين طبقة الفخار 8b في تل آفس وأبعاد مسجد البارة وموضع بئر ساحته.",
        "فهرسة ثلاث قراءات اسمية أولية من تحرير المحلة الثانية ومقابلة أسماء أريحا وجوارها على نسخة خريطة فيليبس سنة ١٩١٨.",
        "توثيق مكتب أريحا ومسار النسخ الفرعية والمركزية في دراسة إدلب وشاهد على معاملة عقار موروث.",
    ],
))


from kafr_lata_sources_and_water_maps import add_kafr_lata_sources_and_water_maps

add_kafr_lata_sources_and_water_maps(d)
version = d["version"] = "3.9.105"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تعيين شواهد كفرلاتا في دراسة نقوش كوريكوس وأطلس بارنغتون وقراءة خبر كفرلاثا في صورة طبعة ابن العديم.",
        "إضافة قراءتين أوليتين من محلة عليم وتعيين رقم ورقة آثار إدلب وإحالتها إلى خرائط طبوغرافية من سنة ١٩٣٨.",
        "توثيق محطات معترم وكورين وأورم الجوز في جدول سنة ٢٠٢٠ وقراءة خرائط رصد مياه الشرب المنشورة سنة ٢٠٢٥.",
    ],
))


from fountain_calendar_and_regional_records import add_fountain_calendar_and_regional_records

add_fountain_calendar_and_regional_records(d)
version = d["version"] = "3.9.106"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "إتاحة صورة شرح تأريخ نقش عين كفرلاتا إلى أيلول ٤٤٩م ومقابلة سياق الصلح وخبر الحصن في طبعتين لابن العديم.",
        "تعيين قراءتين أوليتين في السطر الخامس من محلة عليم ومراجع الخرائط في رسم إدلب المؤرخ سنة ١٩٤٢.",
        "مقابلة إفادة عن مجرى صرف أريحا سنة ٢٠٢٢ بصف التصريف المنشور في جدول جايكا سنة ٢٠٠٨.",
    ],
))

from mufti_leiden_and_ridvan import add_mufti_leiden_and_ridvan

add_mufti_leiden_and_ridvan(d)
version = d["version"] = "3.9.107"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تعيين مخطوط نور الإنصاف في لايدن وربطه بصور التقريظ المطبوع باسم محمد نوري ابن الحاج مصطفى.",
        "مقابلة سالنامات دياربكر والدولة وبدليس في قضية نيابة رضوان وتمييز اسم النائب من اسم القائمقام.",
        "تتبّع مؤلفات محمد بن سليمان الريحاوي وإجازاته في الأزهر وإحالاتها في مصر وإسطنبول وكيوتو والموصل.",
    ],
))


from mastuma_korykos_and_survey import add_mastuma_korykos_and_survey

add_mastuma_korykos_and_survey(d)
version = d["version"] = "3.9.108"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تعيين تجمعات أثقال النول في تل المسطومة وصفحات نقشَي كوريكوس وموضع النقش ٥٦٣ في مخطط المدافن.",
        "مقابلة رسم بسرفوث في مختصر ابن منظور، وإضافة قراءتين أوليتين من السطر السادس لمحلة عليم.",
        "توثيق مصدر ورقة حلب–حمص وسلاسل خرائط سورية، وإضافة إعلان تأهيل المياه والصرف في سبع قرى من منطقة أريحا.",
    ],
))

from mufti_gotha_and_aari import add_mufti_gotha_and_aari

add_mufti_gotha_and_aari(d)
version = d["version"] = "3.9.109"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة قيد إبراهيم مفتي أريحا سنة ١١٣٠هـ في فهرس غوتا بتراجم العاري وذيب الأريحاوي.",
        "توثيق نسختَي حاشية عبد الرحمن العاري، وقيد تملك الدجاني، وإحالة جرمانوس فرحات إليها.",
        "تعيين تحقيقَي منية الراغب في بغداد والقاهرة، ومراجعة تاريخ مولد محمد العاري في المصادر.",
    ],
))

from mastuma_bell_and_ruj import add_mastuma_bell_and_ruj

add_mastuma_bell_and_ruj(d)
version = d["version"] = "3.9.110"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "توثيق تحليل بقايا فخار المسطومة وحدود تعيين الزيت، وتحديد صفحات ذكر حجة المؤيد شيخ في رسالة ١٩٨٨.",
        "إضافة قراءتين أوليتين من السطر الثامن من محلة عليم، ومطابقة لقطة ضريح بيزوس المؤرخة سنة ١٩٠٥ بلوحة ١٩٠٧.",
        "مقابلة بدء تأهيل البالعة بإعلان تشغيلها وبيانات استطاعة المضخات ونطاق منظومة الري.",
    ],
))

from mufti_pertsch import add_mufti_pertsch

add_mufti_pertsch(d)
version = d["version"] = "3.9.111"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مطابقة أرقام مخطوط الحدائق البديعية في غوتا، وقراءة لقب إبراهيم العاري وتاريخ الفراغ من نسخه.",
        "توثيق تاريخَي منية الراغب، وموضع نسبة عبد الرحمن العاري إلى أريحا وسكنه حلب في وصف شرح أم البراهين.",
        "تحديث ملف أسرة المفتي ومواضع طلب الأوراق، مع بيان ما يلزم لإثبات صلة النسب ببيت العاري.",
    ],
))

from kerkh_photo_and_road import add_kerkh_photo_and_road

add_kerkh_photo_and_road(d)
version = d["version"] = "3.9.112"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "توثيق كشف مقبرة تل الكرخ وحصر الدفنات، ومقابلة خبر صاحب بسرفوت عند ابن العديم وديشان.",
        "إضافة قراءة أولية من السطر العاشر لمحلة عليم، ومطابقة نسختَي لقطة IFPO 22663 وفحص نسبة المشهد.",
        "مقابلة نطاق عقدَي صيانة طريق اللاذقية–أريحا وطول المقطع بين تقارير الجاهزية والافتتاح.",
    ],
))

from bauda_register_and_road import add_bauda_register_and_road

add_bauda_register_and_road(d)
version = d["version"] = "3.9.113"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة لقطة ١٩٣٨ بمخطط بعودا، وتوثيق رسم المتنزّه الرابع لدى اليونسكو والفرق بين مساحته المقيسة والمدرجة.",
        "تعيين موضع البركة والنافورة في مخططَي حمّام البارة، وإضافة ثلاث قراءات من محلة عليم.",
        "إضافة قيد قبض القرى في سجل القدس ٦٧ ومراجعة إحالة المائة سلطاني، ومتابعة أعمال طريق إدلب–المسطومة–أريحا.",
    ],
))

from mufti_copyists_and_mandate import add_mufti_copyists_and_mandate

add_mufti_copyists_and_mandate(d)
version = d["version"] = "3.9.114"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة نسب إسماعيل العاري وشيوخه في صورة حلية البشر بفهرس غوتا، وتوثيق سلسلة من أربعة أجيال.",
        "تعيين قيد عثمان بن نعمة والسيد فتحي في خاتمة مخطوط برلين، ومقابلته بفهرس ألوارت.",
        "مراجعة اسم القاضي مظهر في الطبعة الأولى من نهر الذهب وتعيين ملفات القضاء والأوقاف في نانت.",
    ],
))

from diet_baths_and_land import add_diet_baths_and_land

add_diet_baths_and_land(d)
version = d["version"] = "3.9.115"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "توثيق نطاق عينة غذاء تل الكرخ ومراجعة تأريخ فرن حمّام البارة وإحالاته.",
        "مقابلة سطر زيت ريحا بقيود قنطار الزيت في تحرير حلب وبمثال نقدي معاصر، وإضافة أربع قراءات من محلة عليم.",
        "تعيين اسم نعمة الله الريحاوي في خلاصة وقفيات حلب ومقابلة تقريري بعودا ومواعيد العمل على جسر القساطل.",
    ],
))

from waqf_catalogues_and_rouj import add_waqf_catalogues_and_rouj

add_waqf_catalogues_and_rouj(d)
version = d["version"] = "3.9.116"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة أعداد عينات عين الكرخ وروايتي حملة سنة ١٠٩٨ في البارة، وإضافة قراءتين من محلة عليم.",
        "تحديد طريق طلب مجموعة وقفيات المدرسة الرضائية وكتاب قضايا أوقافها في الانتداب.",
        "توثيق بدء تأهيل محطة البالعة ومقابلته بإعلان التشغيل ونطاقات الري في سهل الروج.",
    ],
))

from nasim_kerkh_and_local_water import add_nasim_kerkh_and_local_water

add_nasim_kerkh_and_local_water(d)
version = d["version"] = "3.9.117"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة طبعات أختام تل الكرخ بقطعة المدفن، ومراجعة رواية الأغيلي في صورة طبعة ١٨٦٦.",
        "إضافة قراءة من محلة عليم وقراءة شهادة محمد نوري عن لقائه بأبي الهدى الصيادي في نسيم الصبا.",
        "توسعة توثيق تشغيل محطة مياه أريحا وكلفته بين ٢٠١٦ و٢٠١٨ ومقابلة التصريحات المحلية.",
    ],
))

from school_and_regional_routes import add_school_and_regional_routes

add_school_and_regional_routes(d)
version = d["version"] = "3.9.118"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "توثيق أوعية التخزين في الكرخ ومقابلة موضع كفرطاب في رواية المسير ووصف ياقوت.",
        "مراجعة صفّي الديبية والكريميّة بين نقل عبد الحميد مشلح وصور السالنامات، وإضافة قراءة من تحرير ٣٩٧.",
        "مقابلة مقاس التوسعة المعلن على طريق أريحا عبر المسطومة بأخبار الأعمال اللاحقة.",
    ],
))

from kerkh_bara_and_mufti_school import add_kerkh_bara_and_mufti_school

add_kerkh_bara_and_mufti_school(d)
version = d["version"] = "3.9.119"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة مخطط الدفنة ٩٢٦ بنتيجة فحص القيد المجاور في تل الكرخ، وتعيين اختلاف ترتيب حملة بلك على البارة.",
        "مقابلة دراسة مدارس المعارف بصور قيد محمد نوري، وإضافة قراءة أولية من السطر الحادي والعشرين بمحلة عليم.",
        "توثيق طول تحويلة المسطومة وعرض التوسعة المعلن داخل البلدة وخارجها.",
    ],
))

from mastuma_bara_and_ayyashi import add_mastuma_bara_and_ayyashi

add_mastuma_bara_and_ayyashi(d)
version = d["version"] = "3.9.120"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة نسب نوى الزيتون في عينات المسطومة وتاريخ أخذ البارة في صورة طبعة ابن القلانسي.",
        "إضافة قراءتين من محلة عليم وتتبّع أجيال آل العيّاشي وموضع ذكر الفتاوي العياشية في التراجم.",
        "توثيق مقطعي تأهيل طريق النمرة–البالعة في سهل الروج ومقابلة إعلان المشروع بتقرير تموز.",
    ],
))

from serjilla_kafartab_and_school_archives import add_serjilla_kafartab_and_school_archives

add_serjilla_kafartab_and_school_archives(d)
version = d["version"] = "3.9.121"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تعيين كشفين من حملة سرجيلا الرابعة ومقابلة صهاريج كفرطاب في صورة بغية الطلب.",
        "إضافة قراءة من السطر الأخير بمحلة عليم ومقابلة رسم عياش زاده الكامل في المعارف بالنقل التركي.",
        "إضافة مسار طلب عدد الجريدة الرسمية لسنة ١٩٣٧ وتوثيق قوائم مدارس أريحا في تقارير ٢٠٢٦.",
    ],
))

from serjilla_yaqubi_and_mufti_books import add_serjilla_yaqubi_and_mufti_books

add_serjilla_yaqubi_and_mufti_books(d)
version = d["version"] = "3.9.122"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة رسم مؤلف الحكم البرهاني في أصل معجم سركيس، وضبط سلسلة النقل التي تحيل إلى تعطير النادي.",
        "تعيين البارة وكفرطاب في صورة اليعقوبي، ومقابلة معاصر سرجيلا بموضع كشف حملة ١٩٩٢.",
        "إضافة قراءة من المحلة الثانية وتوثيق شواهد انتقال كرز أريحا إلى أسواق المنطقة.",
    ],
))

from serjilla_archives_and_qawl import add_serjilla_archives_and_qawl

add_serjilla_archives_and_qawl(d)
version = d["version"] = "3.9.123"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "توثيق ذكر آل المفتي بأريحا في القول الفصل سنة ١٣١٣هـ، ومقابلة ص٣٦ بإحالة الحكم البرهاني.",
        "تعيين رصيد تنقيبات سرجيلا والبارة ورويحة، ومقابلة اسم الأطمين في تقويم البلدان بحاشية طبعة اليعقوبي.",
        "إضافة قراءة من المحلة الثانية وشهادات عن تسويق كرز أريحا واستخدامه في موسم القطاف.",
    ],
))

from serjilla_masalik_and_ariha_lodge import add_aleppo_lodge_comparison, add_serjilla_masalik_and_ariha_lodge

add_serjilla_masalik_and_ariha_lodge(d)
version = d["version"] = "3.9.124"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "قراءة عمارة زاوية أريحا ووقفها على محمد نوري آل المفتي في صورة نسخة الفرقان الدامغ ٦٠٨، ومقابلتها بعريضة ١٩١٠.",
        "توثيق رسم معصرة سرجيلا ومواضع لطمين وكفرطاب والبارة في المسالك والممالك.",
        "إضافة قراءتين من المحلة الثانية ومقابلة إحصاء كرز إدلب قبل الأزمة بتغطية ٢٠٢٥ مع بيان وحدات الحصر.",
    ],
))

add_aleppo_lodge_comparison(d)
version = d["version"] = "3.9.125"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "ضبط رقم صورة قيد عريضة محمد نوري وتاريخ المذكرة الهامشية وتعيين ورود رقمها في قيد آخر.",
        "مقابلة تواريخ زاوية باب الأحمر بحلب في الطبعة الأولى من نهر الذهب مع خزانة الإمداد والفرقان الدامغ.",
    ],
))

from nafahat_and_press_collations import add_nafahat_and_press_collations

add_nafahat_and_press_collations(d)
version = d["version"] = "3.9.126"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "معاينة نسخة النفحات الهدائية بجامعة ميشيغان ومقابلتها بفهرسة هارفارد والإحالات إلى طبعة البصير.",
        "تعيين معصرة سرجيلا P.02، ومقابلة الأطميم ولطمين عند ابن العديم، وإضافة قراءة من المحلة الثانية.",
        "توثيق وظيفة سوق أريحا في تسويق الكرز وصف محافظة إدلب في الخارطة الاستثمارية الزراعية.",
    ],
))

version = d["version"] = "3.9.127"
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    changes=[
        "ضبط بيانات سجل هارفارد الأصلي للنفحات، وتعيين رقم المصوّرة ومطبعة البصير وسنة ١٣١٦هـ.",
        "إضافة رابط المصوّرة المعيّنة في سجل هارفارد وتوثيق حالة الوصول.",
    ],
))

from burhani_print import add_burhani_print

add_burhani_print(d)
version = d["version"] = "3.9.128"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "معاينة طبعة الحكم البرهاني سنة ١٣١٣هـ، وتثبيت رسم محمد مظهر آل المفتي ورقم قيد نسخة السليمانية القديم ٣٨٧.",
        "توثيق رسالتَي مظهر إلى الطويراني وجوابيهما ومقابلة سياق ص٨–٩ بموضع ص٣٦–٣٧ من القول الفصل.",
    ],
))

from serjilla_latmin_and_post import add_serjilla_latmin_and_post

add_serjilla_latmin_and_post(d)
version = d["version"] = "3.9.129"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تعيين معصرة البيت التاسع في سرجيلا برقم P.03، وقراءة مدخل لطمين في صورة معجم البلدان.",
        "قراءة اسم مظهر أفندي في خانتَي الكتابة بمحكمة إدلب، وتوثيق قيدَي البريد والبرق لأريحا سنة ١٩٢٧.",
        "توثيق شهادة سوق الكرز في كفرحايا وتعيين نسخة المجموعة الإحصائية الزراعية لدى أكساد.",
    ],
))

from idlib_court_and_national_cherries import add_idlib_court_and_national_cherries

add_idlib_court_and_national_cherries(d)
version = d["version"] = "3.9.130"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة وظائف مظهر في سالنامات محكمة إدلب، وإثبات وروده رئيسًا للكتّاب ومحمد نوري نائبًا في قيد المحكمة الشرعية سنة ١٣٢٢هـ.",
        "توثيق فسيفساء البيت التاسع في سرجيلا، ومقابلة تل لطمين بموضع محطة البريد المملوكية المرجّح.",
        "إضافة عنوان مركز بريد أريحا في دليل ٢٠٢٦ وقراءة جداول الكرز الوطنية في المجموعتين الإحصائيتين ٢٠١٨ و٢٠١٩.",
    ],
))

from idlib_early_court_and_communications import add_idlib_early_court_and_communications

add_idlib_early_court_and_communications(d)
version = d["version"] = "3.9.131"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "قراءة محكمة بداية إدلب في أعداد ١٣١٣–١٣١٥هـ، وتقديم أقدم قيد مقروء لمظهر في رئاسة كتابتها.",
        "مقابلة بناء معصرة سرجيلا الكبرى وقراءة أصل وصف طريق لطمين عند العمري ونقله عند القلقشندي.",
        "توثيق استئناف الهاتف الأرضي في أريحا سنة ٢٠١٧ ومقابلة إحالات زراعة الكرز في محافظة إدلب.",
    ],
))

from serjilla_latmin_and_idlib_succession import add_serjilla_latmin_and_idlib_succession

add_serjilla_latmin_and_idlib_succession(d)
version = d["version"] = "3.9.132"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة تعاقب الإفتاء في إدلب سنة ١٣٢٤هـ بترجمتَي محمد طاهر العيّاشي ومحمد نوري الريحاوي في طبعة الطباخ الأولى.",
        "تعيين المعصرة الكبرى P.01 في بطاقة صورة سرجيلا وقراءة خبرَي لطمين في حوادث ٤٧٧ و٤٧٨هـ.",
        "مقابلة خدمات المعرة وأريحا، وإضافة شهادات سوق الكرز من موسمي ٢٠٢١ و٢٠٢٤.",
    ],
))


from latmin_roads_and_cherry_records import add_latmin_roads_and_cherry_records

add_latmin_roads_and_cherry_records(d)
version = d["version"] = "3.9.133"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "قراءة مخطط معصرة الجناح الغربي في سرجيلا ومقابلة خبر لطمين وتل فاس في شعبان ٤٢٩هـ.",
        "إضافة قراءة أولية من محلة عليم وفصل فتح شارع أبي العلاء عن تعبيد طريق المعرة وأريحا.",
        "توثيق نطاق تقدير مساحة كرز أريحا وشهادة مزارع من جوزف عن بيع محصوله في سوقها.",
    ],
))


from press_covers_and_mandate_records import add_press_covers_and_mandate_records

add_press_covers_and_mandate_records(d)
version = d["version"] = "3.9.134"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة صورتَي معصرة سرجيلا الكبرى وتوقيت رواية ابن القلانسي مع خبرَي لطمين وتل فاس.",
        "إضافة قراءتين من محلة عليم وتوثيق اسم محمد نوري آل المفتي وردمك طبعة النفحات على غلافها.",
        "تعيين ملفات المعرة وإدلب والهاتف في فهرس الانتداب وتوثيق بداية مزاد الكرز في أريحا سنة ٢٠٢٦.",
    ],
))


from press_arches_and_ariha_market import add_press_arches_and_ariha_market

add_press_arches_and_ariha_market(d)
version = d["version"] = "3.9.135"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تعيين الأقواس الأربعة في معصرة سرجيلا الكبرى، وإضافة شاهد بقايا العنب والزيتون.",
        "مقابلة وادي بني عليم وعين آسية بخبر السيل ووصف طريق المعرة، وتسجيل قراءة من السطر الحادي عشر في تحرير ٣٩٧.",
        "توثيق اسم معلم القاضي المقيّد، وفهرسة إعلان تأجير محال سوق الهال، وإضافة شهادة عن تين كنصفرة في سوق أريحا.",
    ],
))


from press_dimensions_and_muhayya_records import add_press_dimensions_and_muhayya_records

add_press_dimensions_and_muhayya_records(d)
version = d["version"] = "3.9.136"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة قياس معصرة سرجيلا في تقرير تسوكوبا بملف الترشيح، وتوثيق باب شيث ومعالم المحيا وعين آسية.",
        "إضافة قراءتين من محلة عليم ومقابلة تراجم محمد علي الكحيل والقاضي المقيّد وعبد الرحمن الكواكبي.",
        "مقابلة بطاقتَي إعلانَي تأجير المحال في أريحا وتعيين رقم إعلان تموز ٢٠٢١.",
    ],
))


from bustan_deeds_and_qarnasiyya import add_bustan_deeds_and_qarnasiyya

add_bustan_deeds_and_qarnasiyya(d)
version = d["version"] = "3.9.137"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تعيين نطاق تصوير كنيسة سرجيلا جوًا، وقراءة موضع بلاد المعرة في طبعة رايت ودي خويه من رحلة ابن جبير.",
        "توثيق حدود بستان الجنان في نقل حجتين من المعرة وإضافة قراءة إبراهيم في تحرير ٣٩٧.",
        "مقابلة تراجم ابن محفوظ والبادنجكي والزرقا وتتبع ذكر أحمد مظهر، وتوثيق إعلان إزالة الأنقاض في أريحا وحصيلتها المنشورة.",
    ],
))


from siath_and_qarnasiyya_research import add_siath_and_qarnasiyya_research

add_siath_and_qarnasiyya_research(d)
version = d["version"] = "3.9.138"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة نطاق رصد الكنيسة وأراضي سرجيلا في تقريرين، وتوثيق سياث والهرماس في الديوان ومعجم البلدان.",
        "مقابلة ألفاظ منشآت وقف ابن ست العيش في بستاني الجوزة والمغيبين من صفحات الجندي.",
        "توثيق عطاء الله المدرّس وتولية الزرقا أمانة الفتوى وقضاء حلب، وإضافة الإحصاء التراكمي للأنقاض في منطقة أريحا.",
    ],
))


from siath_gazetteer_and_aleppo_council import add_siath_gazetteer_and_aleppo_council

add_siath_gazetteer_and_aleppo_council(d)
version = d["version"] = "3.9.139"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تعيين مخرجَي الماء قرب معصرة سرجيلا وكنيستها، ومقابلة نقل حجارة سياث إلى قلعة المعرة بتأريخ بنائها.",
        "قراءة موضعين لاسم عدلان في تحرير ٣٩٧، ومقابلة قيدَي بكري وأحمد في ثلاث سالنامات لحلب.",
        "قراءة مدخل سياث في صورة المعجم الجغرافي ومقابلة إعلانَي صيانة القسم المتضرر من المجمع الحكومي في أريحا.",
    ],
))


from babulin_siath_and_fatwa import add_babulin_siath_and_fatwa, add_waqf_print_omission

add_babulin_siath_and_fatwa(d)
version = d["version"] = "3.9.140"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    date="2026-12-27",
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "توثيق منحوتات بابولين الرومانية وعرضها بمتحف المعرة، ومقابلة خبر سياث عند أسامة بن منقذ بروايتي ياقوت وابن العديم.",
        "تعيين مكتبة جامعة القاهرة للبحث عن ملحق حجة المؤيد شيخ، ومقابلة نقش خان أسعد باشا برواية الجندي عن حجارة القلعة.",
        "توثيق أسماء العاملين في دار فتوى حلب وصلتها العلمية بابن محفوظ، وتوثيق بدء رفع الأنقاض في إحسم.",
    ],
))

add_waqf_print_omission(d)
version = d["version"] = "3.9.141"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "توثيق موضع تجاوز الأسطر ٣٤٥–٤٨٠ الخاصة بأوقاف الشام في طبعة حجة المؤيد شيخ لسنة ٢٠٠٣، ومقابلته بإحالة بند ريحا.",
    ],
))


from rabia_and_maarra_courts import add_rabia_and_maarra_courts

add_rabia_and_maarra_courts(d)
version = d["version"] = "3.9.142"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "توثيق بقايا ربيعة واسمها في رحلة ١٨١٢ ومساحتها الأثرية في قرار ٢٠١٠، ومقابلة خبر حصن زور بوصف قلعة البارة.",
        "توثيق قضاء سرمين ومعرة مصرين ومقابلة نواب المعرة والجسر في سالنامة ١٣٢٤هـ بشواهد مظهر، وتصحيح قراءة محمد مرآت.",
        "تصحيح وحدة إحصاء الأنقاض في منطقة أريحا في بطاقة إحسم ومقابلتها بالمصدر المنشور في تشرين الثاني.",
    ],
))


from mantaf_nahla_and_court_readings import add_mantaf_nahla_and_court_readings

add_mantaf_nahla_and_court_readings(d)
version = d["version"] = "3.9.143"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة خبرَي مغارة منطف وإسناد المشاهدة والكتابة في نحلة، وتصحيح رقم قرار تسجيل ربيعة وموضع صفحة المساحة.",
        "حصر قيود سنة ٩٩٧هـ في فهرس القدس ومقابلة عبارتي رتبة مظهر في سالنامتَي إدلب والمعرة.",
        "توثيق إعلانَي ترميم بلديتي مرعيان وبليون ضمن جبل الزاوية.",
    ],
))


from jerusalem_index_and_regional_records import add_jerusalem_index_and_regional_records

add_jerusalem_index_and_regional_records(d)
version = d["version"] = "3.9.144"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "تعيين قيد المائة سلطاني في السجل ٦٩ مع سنة الريع وتاريخ القبض، وقراءة مبالغ القرى من طبعة إرسيكا للسجلين ٥٧ و٦٧.",
        "توثيق مدافن معرة الشلف، ومقابلة وصف أسواق سرمين وصناعة الصابون، وتدقيق سياق رؤوس تدريس إستانبول في قيد مظهر.",
        "توثيق زيارة سرجيلا وجبل الأربعين ثم ورودهما في أولويات التأهيل بمديرية سياحة إدلب.",
    ],
))


from frikya_inab_and_early_receipts import add_frikya_inab_and_early_receipts

add_frikya_inab_and_early_receipts(d)
version = d["version"] = "3.9.145"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "توثيق ضريح أبدربساس في فركيا، ومقابلة خبر حصن إنب عند ابن العديم بتعيينه في معجم البلدان وحاشية التحقيق.",
        "قراءة دعوى مقاطعة كفر لانا والنيرب في سجل القدس ٤٣ وتفصيل غلال كفر روما في السجل ٤٦.",
        "تعيين ملف برهان الدين العياشي ومنشورَي نقابة إدلب، ومقابلة الرقمين المنشورين لجسر القساطل.",
    ],
))


from funerary_court_and_road_records import add_funerary_court_and_road_records

add_funerary_court_and_road_records(d)
version = d["version"] = "3.9.146"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "ضبط تاريخ نقش ضريح فركيا ومقابلة ترجمتي قاضي المعرة كمال الدين عمر.",
        "قراءة قيد غلال كفر لانا في سجل القدس ٥٩ وشهادة انتخاب الأهدلي لإفتاء الجسر سنة ١٩١٨.",
        "توثيق الإنشاء والسير التجريبي المعلن لأوتوستراد اللاذقية–أريحا وأعمال تصريف المياه ضمن صيانته.",
    ],
))


from receipts_and_public_works import add_receipts_and_public_works

add_receipts_and_public_works(d)
version = d["version"] = "3.9.147"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "قراءة إقرار ٢٦٦ سلطانيًا وتعيين حجة محكمة معرة النعمان، وإضافة وكالة كفر روما وإحالات وقف الكوبرلي.",
        "إضافة قراءتين من تحرير المحلة الثانية، وشاهدين عن موارد كفرلاتا ومياه كفرطاب.",
        "توثيق أعمال طريق حلب عبر أريحا سنة ١٩٢٥، وشاهدَي الكهرباء في عين التينة وإنب.",
    ],
))


from kafr_ruma_and_burhani_context import add_kafr_ruma_and_burhani_context

add_kafr_ruma_and_burhani_context(d)
version = d["version"] = "3.9.148"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة نقش مدفن كفر روما وخبر حصنها، وتعيين إحالة تحرير ٩٣ إلى ص٤٧٧.",
        "قراءة وكالة كفر لانا وكفر روما سنة ٩٦٥هـ وإقرار يعيّن قاضي المعرة في ٩٩٦هـ.",
        "توثيق سياق النيل في الحكم البرهاني، ونشاط كامل شحادة وزيارة التدريب الميداني إلى سرجيلا والبارة.",
    ],
))


from kafr_ruma_waqf_and_research import add_kafr_ruma_waqf_and_research

add_kafr_ruma_waqf_and_research(d)
version = d["version"] = "3.9.149"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "مقابلة رسم كفر روما وكفر دوما في وكالة ٩٨٤هـ، وتعيين قيود ريع الوقفين في سجل القدس ٦١.",
        "توثيق تيجان كفر روما ومعاينة ١٩٧٧، وخبر الحصن في ٥١٣هـ، وحجة وقف العجيل وشاهد السكان.",
        "تعيين مدخل حفظ جريدة النيل في دار الكتب المصرية وتوثيق مشاركة كفر روما في جلسة خدمات سنة ٢٠٢٦.",
    ],
))


from deinit_and_idlib_petitions import add_deinit_and_idlib_petitions

add_deinit_and_idlib_petitions(d)
version = d["version"] = "3.9.150"
sources = {item["id"]: item for item in d["sources"]}
claims = {item[0]: item for item in d["claims"]}
d["releases"].append(dict(
    d["releases"][-1],
    version=version,
    sources=len(sources),
    claims=len(claims),
    timelineEvents=len(d["timeline"]),
    evidenceRecords=len(d["evidence"]),
    changes=[
        "توثيق مصبنة المحلة الغربية بأريحا، ومقابلة اسم كفر روما وموعد الوكالة في سجل القدس ٣٦.",
        "تعيين قيدَي محمد نوري والكيّالي في دفتر واردات المشايخ ومتابعة هوية شيخ التكية.",
        "عرض كنز تل دينيت وحفرياته وجرد لُقاه وبرنامج البحث حتى ٢٠٢٦، وإضافة خبر البارة في صلح ٥١٤هـ.",
    ],
))
