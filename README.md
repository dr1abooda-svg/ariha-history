# أرشيف أريحا | الإصدار 3.8.3

منصة تاريخ أريحا في إدلب السورية، منشأة بالذكاء الاصطناعي. لا تُمثل جهة رسمية ولا تثبت الأنساب المعاصرة.

## النشر والبناء
- GitHub Pages من الفرع main، الجذر. لا حاجة لخادم أو npm.
- مصدر البيانات التحريري: baseline.json (لقطة موثقة لبيانات 2.2، لم تتغير الوقائع الأصلية) وmodel.py (تطبيع المعرّفات وحالات الحقول وعلاقات الأدلة وسجل التغير).
- نفّذ `python3 build.py` من جذر المستودع. يولّد HTML ثابتًا وملفات catalog-data.js / catalog-index.js وreadings.csv وsitemap.xml. لا تعدّل الملفات المولدة يدويًا.
- `node test.js` يتحقق من الأعداد، التطبيع العربي، الفجوات، الحقول المختلف عليها، والتحليل المحلي. `python3 validate.py` يتحقق من المعرّفات والروابط الداخلية والملفات المطلوبة. شغّل node --check على ملفات JS قبل الدمج.
- للاسترجاع: احفظ رقم آخر commit سليم. استخدم revert في GitHub بعد مراجعة الفرق، ولا تحذف تاريخ المستودع. كان الإصدار 2.2 على f3d5a33ca49dc1e198e12b2e070ed954e7fcfe1e.
- الروابط السابقة index.html#Sxx / #Cxx / #familyN وأقسامها تعاد إلى صفحاتها الجديدة بواسطة site.js. صفحات المصادر والعبارات والفجوات تقرأ نصيًا دون JavaScript. الفهرس الاسمي الكامل متاح أيضًا في readings.csv.
- أُبقيت data.js وresearch-data.js كملفي النسخة السابقة إن بقيا في المستودع؛ مصدر بناء الإصدار الحالي baseline.json فقط.

## لوحة التشغيل (لا تتضمن حساب دخول)
operator.html أداة محلية بلا Cloudflare أو GA، noindex، لا ترفع ملفات. استخدم تقرير GA4 بعد التصفية إلى ariha_search وindex_version=3.7 أو أحد الإصدارات السابقة بحسب اختيار إصدار واحد للفترتين. الصيغة: Gap ID, Result state, Event count, Event name, Index version. Search scope اختياري. الصفوف المكررة وغير الصالحة أو خارج الإصدار تظهر في سجل الاستيراد. لا تُملأ الموضوعات الغائبة بصفر. استخدم فترتين متساويتين. صفحة الأداة عامة تقنيًا لكنها لا تخزن الملفات أو بيانات الحساب؛ لا ترفع أي تقرير غير مجمع إلى المستودع.

## ما يحتاج إلى مالك المنصة في الحسابات
1. Google Analytics: معرّف القياس G-MDC8KJC06R محفوظ. البرنامج يحمّل Google فقط بموافقة جديدة. Web stream → Enhanced measurement: إيقاف Site search وForm interactions وOutbound clicks؛ يفضل إيقاف القياسات التلقائية غير المطلوبة منعًا للتكرار. عطّل إشارات Google والإعلانات. لا تستخدم GTM بالتزامن.
2. Admin → Custom definitions: Event-scoped dimensions: Gap ID=gap_id، Result state=result_state، Search scope=search_scope، Index version=index_version، Result type=result_type، Interest action=interest_action. Event name وEvent count في تقارير GA4. result_count مقياس اختياري.
3. بعد السماح في جلسة اختبار منفصلة، افحص DebugView/Realtime ورفض/سحب الموافقة. لا يوجد نص بحث حر في معاملات الأحداث المخصصة. احتفظ بالقياس الفعلي منفصلًا عن بيانات الاختبار.
4. Search Console: استخدم URL prefix https://dr1abooda-svg.github.io/ariha-history/، اضغط Verify إذا لم يتم، ثم أرسل sitemap.xml وافحص عناوين الصفحات. ملف تحقق Google وmeta محفوظان. وجودهما لا يؤكد الملكية أو الفهرسة.
5. Cloudflare: الرمز الموجود في النسخة السابقة محفوظ في الصفحات العامة؛ تحقق من استقبال الزيارات الفعلية وبلدانها في لوحة حسابك.

## ضبط البحث ومسؤولية التحرير
- 500 بند مرشح لا يمثل 500 اسمًا محققًا. 7 حقول أب متنازع عليها بين البيانات السابقة ومقتطف شاركه المالك، بدائلها محفوظة ولا يثبت الأصل. الموضع تقديري حتى تحديد السطر.
- حفظ مرفقات الوثائق الخاصة خارج المستودع العام. طلب صفحات 1040 و397 أولًا حسب research.html#requests والتحقق من أذونات الصور. قارئان مستقلان ثم تحكيم عند الحاجة. لا تُرفع درجة القراءة آليًا.
- المساهمة مسودة محلية مع رابط GitHub Issues العلني. لا توجد قناة خاصة أو إرسال تلقائي. على المالك توفير وسيلة تواصل خاصة إذا أراد استقبال مواد حساسة.
- تعيين مسؤول ومواعيد حقيقية لكل فجوة مطلوب. سجل التحسينات في updates.html. قياس أثر الزوار يتطلب فترة لاحقة وبيانات حسابات فعلية.
- خريطة 3.1 تستخدم نقاطًا حديثة من مراجع جغرافية ومركز التراث العالمي، لا مضلعات تاريخية. شجرة العائلة الآلية مؤجلة؛ تحتاج أدلة موثقة وحقوق نشر. المقارنة وصفية دون ربط هويات أو حساب فروق سكانية غير متجانسة.

## الإصدار 3.1 — الأطلس والخط الزمني
- history.py يضيف 22 بطاقة موضع (14 نقطة مرجعية حديثة و8 غير محددة)، و25 سجلًا زمنيًا، ومصدرين S25/S26 وفجوة G15. لا تُفسّر النقاط الحديثة بوصفها حدودًا عثمانية.
- map.html يعرض شبكة إحداثيات محلية دون بلاطات خارجية، وتصفية وتكبير وتحريكًا واختيارًا؛ الرابط المباشر لكل موضع يحيل إلى بطاقته. places.geojson يحوي النقاط فقط، مع رابط الإسناد؛ المواضع غير المحددة تبقى في الدليل.
- timeline.html يعرض فترات ودرجات توثيق وروابط متبادلة مع الخريطة؛ timeline.csv للتصدير. ترتيب العصور تقريبي وليس محورًا زمنيًا متناسبًا.
- مؤشر القياس 3.1؛ أُضيفت scopes places/timeline وحدث ariha_place_open بمعرّف موضع لا نص بحث. operator.html يتيح التقارير 3.0 أو 3.1 منفصلة.
- استكمال الخرائط التاريخية يتطلب الخرائط الأصلية/المساحة ومطابقة قيد كل مكان؛ لا بيانات تضاريس أو طرق أو مضلعات مفترضة.

## الإصدار 3.2 — الوثائق والخرائط

- evidence.html تعرض 12 مادة، منها 4 خرائط تاريخية مرتبطة لدى الحافظ، ومجموعات سالنامات رسمية ونسخة مصورة مرتبطة، ومواضع النص الرسمي والأصول المطلوبة. لا إعادة نشر للصور.
- evidence.py بيانات قابلة للمراجعة: 11 قرية و14 مزرعة في TD 397 الأصل 573–578؛ 397 خانة. تظل القراءات الاسمية غير محققة؛ الإحداثيات الحديثة لا تثبت حدودًا تاريخية.
- evidence.csv وbani-alim-1536.csv للتنزيل؛ تشغيل build.py ثم validate.py وnode test.js. قياس 3.2 مع G16 وفئات البحث الجديدة.

## 3.3 — السجلات العثمانية المتأخرة
- `late_ottoman.py` adds sourced data and explicit limits; `late_ottoman_page.py` generates `late-ottoman.html`, with 21 name mentions, ten records, four explicit parent-child links from one transcribed order, and four contextual statistics rows.
- `late-people.csv` and `late-records.csv` are generated UTF-8 BOM exports; filter export is also available.
- NFS.d 3724 (1849) is identified from Yıldırım, p. 148 n. 692; its Ariha pages have not been obtained. HESD 191, MVL 1060/8 and 1060/9, ŞD.2271/34.27 and the 1313 yearbook have source-local citations with limitations. None is presented as an exhaustive register of residents, an original-image verification, or proof of modern descent.
- Analytics index version 3.3 retains prior consent and topic-only measurement. Rebuild and test: `python3 build.py && python3 validate.py && node test.js`.
- `late_supplement.py` renders an explicitly separate, sourced appendix: a 1523 judge, candidate 1732–1734 judicial appointment mentions whose geography needs checking, two family-linked libraries in a Maarif-yearbook study with inconsistent year citations, and additional access catalogs. These supplementary leads are not counted in or exported as part of the 21 core mentions.

## ملحق دليل الوصول — 23 ديسمبر 2026
- `access_guide.py` ينظم 14 بطاقة لمسارات الوصول بمراجع مباشرة وأرقام حفظ ومواضع وحدود، وسبع بطاقات جهات وفهارس، وجدول سالنامات حلب والمعارف، ونماذج طلب بالعربية والتركية والإنجليزية. ينتج `archive-access.html` و`archive-access.csv`؛ التصفية من `archive-access.js` محلية بلا إرسال نص البحث.
- هذا ملحق وصول مستقل عن إحصاءات الشواهد التاريخية؛ يبقى فهرس التحليلات 3.3. لا صور جديدة محققة ولا اتصالات أرسلت. راجع الإتاحة والترخيص قبل النشر. الوصول عبر التنقل الرئيسي والمصادر والفجوات وصفحات الدفاتر.

## تحرير المقالات وسجل التحقيق

- تُحرّر المقالات وشواهدها في `ariha_articles.py`. يولّد `build.py` صفحة التاريخ وفهرس البحث. عدّل ملفات التحرير لإعادة إنشاء المخرجات.
- تُسجّل متابعة السؤال في `gap-reviews.json` مع التاريخ والمصدر والخطوة التالية. يحتاج إغلاقه إلى دليل. تُسجّل المقابلات المعتمدة للأسماء في `name-reviews.json` بعد استيفاء شروط التحقيق. تبقى قراءتا المراجعة والمواد الخاصة محفوظتين خارج المستودع العام.
- تعمل صفحة التصحيح حاليًا في وضع إعداد المسودة على الجهاز. يعود الإرسال بعد تفعيل خدمة خاصة مجانية واجتياز اختبارات الدخول والصلاحيات.
