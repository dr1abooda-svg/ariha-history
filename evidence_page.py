"""Build evidence library using existing site helpers; imported by build.py after map/timeline."""
def render_evidence(ctx):
 # Pass the build module's helpers to avoid duplicate rendering conventions.
 globals().update({k:v for k,v in ctx.items() if k in ['d','e','page','heading','notice','section','grid','card','attrs','refs','ext','link','copybtn','correction','controls','select','table','URL','version','gaplinks','claimlinks','sources']})
 body=heading('الوثائق والخرائط التاريخية','مكتبة شواهد أريحا وجبل بني عليم: افتح النسخة لدى الحافظ، واقرأ استخراج النصوص، وميّز بين الأصل والفهرس وإعادة البناء.')
 historical_map_count=sum(record['category']=='original-map' for record in d['evidence'])
 metrics=[(historical_map_count,'خرائط من الحقبة','items'),(len(d['evidence']),'مواد موثقة','items'),(len(d['villages']),'قرية في TD 397','villages'),(len(d['farms']),'مزرعة في TD 397','farms')]
 body+= '<div class="metrics evidence-metrics">'+''.join(f'<a href="#{anchor}"><strong>{n}</strong><span>{label}</span></a>' for n,label,anchor in metrics)+'</div>'
 body+=notice('معيار الإثبات','الصورة مرتبطة بموقع الحافظ الخارجي، لا تعني معاينتها أو تفريغها. النص الرسمي المفحوص يثبت ما نُقل فيه فقط؛ لا نعرض صورًا بديلة مولّدة، ولا ننسب حدودًا أو أسماء أشخاص إلى أصل لم يُقرأ. جميع روابط الصور الخارجية تبقى لدى أصحاب المجموعات.')
 body+='<div class="action-row">'+link('map.html','الأطلس الجغرافي','button')+link('evidence.csv','تنزيل فهرس المواد CSV','button')+link('bani-alim-1536.csv','تنزيل بيانات القرى والمزارع CSV','button')+link('#toponyms','مقابلة أسماء المواضع','button')+link('#yearbooks','شواهد السالنامات','button')+link('#urban-survey','معالم أريحا القديمة','button')+'</div>'
 body+=section('المواد الأرشيفية والخرائط',controls('evidence',select('filterCategory','نوع المادة',list(d['evidenceCategories'].items()))+select('filterState','حالة الوصول',list(d['evidenceStates'].items())))+grid([
 card(e(r['title']),f'<span class="badge {("partial" if r["state"]=="linked-scan" else "restricted" if r["state"]=="blocked" else "read" if r["state"]=="text-only" else "indirect")}">{e(d["evidenceStates"][r["state"]])}</span><p>{e(r["detail"])}</p><dl><dt>موضع الحفظ / الصفحة</dt><dd>{e(r["locator"])}</dd><dt>حدود الاستناد</dt><dd>{e(r["limit"])}</dd><dt>إعادة الاستخدام</dt><dd>{e(r["rights"])}</dd></dl>'+refs(r['refs'])+'<div class="action-row">'+ext(r['url'],'فتح العارض / المرجع لدى الحافظ')+copybtn(r['title']+' | '+r['locator']+' | '+r['url']+' | '+URL+'evidence.html#'+r['id'])+correction(r['id'])+'</div>',r['id'],attrs('evidence',' '.join(r.values()),{'category':r['category'],'state':r['state']}),r['id']+' · '+r['period']+' · '+d['evidenceCategories'][r['category']]) for r in d['evidence']]),'items','بحسب نوع المادة والإتاحة. لا تتساوى المواد في درجة الإثبات.')
 survey_pdf=sources['S142']['url']
 urban_rows=[
  [f'<span id="{r["id"]}">{r["number"]}</span>',
   link('map.html#'+r['placeId'],r['name']) if r.get('placeId') else e(r['name']),e(r['kind']),e(r['note']),
   ext(f'{survey_pdf}#page={r["page"]}',f'الجدول ١، ص{r["page"]+50}')]
  for r in d['urbanSurvey']
 ]
 body+=section('معالم أريحا القديمة في مسح ٢٠٢٢',
               notice('٢١ بندًا في جدول الدراسة',
                      'يطابق رقم كل بند رقم المعلم أو المثال في خريطة الباحثين. تربط أسماء المعالم ١–١٥ بمراكز علاماتها التقريبية على الأطلس. تخص أوصاف الحالة وقت الرصد. '
                      +refs('S142')+link('evidence.html#D16','بطاقة الخريطة','ref')+' '
                      +ext(survey_pdf+'#page=10','فتح الشكل ٥ لدى الناشر'))
               +table(['رقم الشكل','المعلم','النوع','ما يورده المسح','موضع الشاهد'],urban_rows,
                      'أسماء معالم البلدة القديمة وحالتها في المسح المنشور')
               +link('witnesses.html#W18','مقارنة الخانات','button')+' '+link('witnesses.html#W19','نقوش الجامع الكبير','button'),
               'urban-survey')
 body+=section('جبل بني عليم 1536 — استخراج من النص الرسمي',notice('397 خانة لا 397 شخصًا','جمع خانات القرى الإحدى عشرة يساوي 397. مجموع الأعداد المذكورة للمجردين 46 (الرويحة دون عدد مسجل) وللأئمة 13. فئة 6 شرفاء في مجدليا منفصلة. الحاصل هو البند الأساسي كما ورد، وليس مجموع دخل القرية؛ تختلف الرسوم الداخلة فيه ولا تُجمع للمقارنة. أسماء المواضع العربية نقل تقريبي من الرسم اللاتيني في التحقيق. '+refs('S27'))+claimlinks(['C22','C44','C45','C46'])+table(['القرية / الرسم المنشور','صفحة الأصل','الخانات','المجردون','الأئمة','الحاصل (آقجة)','ملحوظة / شاهد'],[[f'<span id="{v["id"]}"><strong>{e(v["name"])}</strong></span><br><small dir="ltr">{e(v["latin"])}</small> {link("map.html#"+v["place"],"نقطة مرشحة","ref") if v["place"] else ""}',e(v['originalPage']),e(v['households']),e(v['bachelors'] if v['bachelors'] is not None else 'غير مذكور'),e(v['imams']),f'{v["baseRevenue"]:,}',e(v['note'])+' '+link('sources.html#S27','S27','ref')] for v in d['villages']],'قرى ناحية جبل بني عليم، TD 397، الأصل 573–577، التحقيق 343–344؛ وليس قائمة أفراد'),'villages')
 body+=section('المزارع الأربع عشرة',notice('تعريف المزرعة','تثبت عناوين القيود المزارع التاريخية؛ لا تثبت وجود قرية مأهولة أو موقع حصن. بعض المسميات تتكرر في نواحٍ أخرى؛ يجب تطبيق رقم الصفحة والناحية عند المطابقة. النص يذكر المستفيدين أو أهل القرى الذين يزرعونها، لا أفرادًا بالضرورة.')+table(['المزرعة / الرسم المنشور','صفحة الأصل','الحاصل (آقجة)','ملحوظة / شاهد'],[[f'<span id="{v["id"]}"><strong>{e(v["name"])}</strong></span><br><small dir="ltr">{e(v["latin"])}</small>',v['originalPage'],f'{v["baseRevenue"]:,}',e(v['note'])+' '+link('sources.html#S27','S27','ref')] for v in d['farms']],'TD 397 الأصل 578، التحقيق 344–345؛ كل القيم من النقل الرسمي'),'farms')
 rows=[]
 for item in d['placeCollations']:
  name=f'<strong id="{e(item["id"])}">{e(item["name"])}</strong>'
  if item['place']:
   name+=' '+link('map.html#'+item['place'],'بطاقة الموضع','ref')
  witnesses=[ext(witness[1],witness[0]) if witness else '—' for witness in item['witnesses']]
  rows.append([name,*witnesses,e(item['note'])])
 body+=section('أسماء القرى والمزارع في ثلاثة شواهد',notice('كيف تُقرأ المقابلة','لكل اسم رسمه في الشاهد وصفحته. في ١٥٣٦ قيود تحرير، وفي ١٦١٦ وحدات عوارض، وفي ١٣٢٦هـ فهرس للقرى. تشير الشرطة إلى أن الجدول لا يورد قراءة لتلك السنة. تحتاج استمرارية الاستيطان والحدود إلى شواهد مستقلة. '+refs('S01 S27 S06 S67'))+table(['الموضع','تحرير ١٥٣٦م','عوارض ١٦١٦م','سالنامة ١٣٢٦هـ','ملحوظة'],rows,'أسماء مختارة وصفحاتها في المصادر المنشورة')+claimlinks(['C81'])+gaplinks(['G14','G15']), 'toponyms')
 body+=section('شواهد سالنامات ولاية حلب',notice('موظفو الناحية في الأعداد المبكرة','تظهر أريحا في صفحات قضاء إدلب بمأمور للضبطية في ١٢٨٤هـ، ومدير للناحية في الأعداد ١٢٨٥–١٢٨٨ و١٢٩٠هـ. '+refs('S87 S88 S94 S95 S96 S89')+link('witnesses.html#W07','مقابلة الشواهد الإدارية','button')+' '+link('late-ottoman.html#R15','ذكر أمين آغا في ١٢٨٦هـ','button'))+notice('الوصف والفهارس في ١٣٢٦هـ','ص٣٠٦ تسجل ٧ محلات و٨٦٢ خانة و٤٬٨٦٨ نسمة، وتذكر ثلاثة حمامات في وصف القصبة. يفهرس ص٣٠٩ ستة أسماء لمحلات، ويعدّ ص٣١٠ تسعًا وخمسين قرية للناحية. وقوبلت كذلك أعداد ١٣١٣ و١٣١٤ و١٣١٥هـ. '+refs('S62 S63 S66 S67'))+claimlinks(['C48','C49'])+link('late-ottoman.html#R10','بطاقة عدد ١٣٢٦هـ','button')+' '+link('witnesses.html#W05','مقابلة الوصف والفهارس','button'), 'yearbooks')
 body+=section('طلبات النسخ ذات الأولوية',gaplinks(['G01','G02','G03','G07','G15'])+link('research.html#requests','صفحات طلب النسخ ونموذج التواصل','button'), 'requests')
 page('evidence.html','الوثائق والخرائط التاريخية','مكتبة الخرائط الأصلية والسالنامات وقيود القرى والمزارع في النص العثماني المنشور مع بيان الوصول والأدلة.',body)
