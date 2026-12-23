# أرشيف أريحا — Ariha Historical Atlas

موقع عربي ثابت قابل للنشر على GitHub Pages. أنشئ بالذكاء الاصطناعي (ChatGPT)، ويعرض بحثًا في تاريخ أريحا السورية، الدفاتر العثمانية ودرجات التوثيق والمصادر وحدود الوصول.

## التشغيل
افتح index.html في المتصفح أو انشر الفرع main من الجذر (Settings → Pages → Deploy from a branch).

## البيانات
- data.js: المصادر، القيود، الدفاتر، معلومات البحث، 500 بند ترجيحي من المدونة منسوب لصاحبها، وليس تفريغًا رسميًا مستقلاً.
- app.js: البحث، التصنيف، المقارنة، التصدير CSV.
- index.html: واجهة عربية متجاوبة؛ يعمل المحتوى دون الاعتماد على خدمات خارجية؛ يُحمّل كود إحصاءات الزيارات من Cloudflare.

لا يجوز استخدام قائمة الأسماء غير المحققة لإثبات النسب. الروابط والإحالات تحدد مواضع البحث، وليست ضمانًا للوصول إلى الأصول. تستخدم المنصة خدمة Cloudflare Web Analytics للإحصاءات الإجمالية للزيارات والأداء. التصحيحات الموثقة مطلوبة قبل اعتماد أي سلسلة نسب.

## الإصدار 2.1
- تصنيف أنواع المصادر في الواجهة الرئيسية إلى ثمانية أنواع، وحالة الوصول المستقلة، مع دليل قابل للبحث والتصدير.
- بحث شامل وفهرس مستقل للأسر الواردة في الغزي، وروابط مباشرة إضافية للنصوص التاريخية.
- تحسين تصميم الهاتف والتنقل، مع الحفاظ على السجل السابق وشروط التوثيق. لا يثبت الموقع صلة نسب معاصرة.

## الإصدار 2.2
- صفحة research.html: 14 فجوة مسجلة، أولويات وقيود وخطوات إغلاق، ومصفوفة التغطية التاريخية.
- research-data.js: سجل الفجوات ولقطات الإصدارات (تُضاف لقطة عند كل تحديث تحريري لاحق، دون اختلاق بيانات للأيام التي لم تُقَس).
- أضيفت ثلاثة مسارات بحث مفهرسة: سالنامات حلب، كتاب تشاكار، ودليل بيدكر؛ لم تُستخرج بيانات أريحا منها بعد.

### إحصاءات الزيارات (مفعّلة)
أضيف مقتطف Cloudflare Web Analytics إلى صفحتي index.html وresearch.html قبل وسم إغلاق body، وحُدّث بيان الخصوصية فيهما. تعرض لوحة Cloudflare إحصاءات الزيارات والأداء بعد بدء جمع البيانات. يمكن تصفية المسار /ariha-history/ في لوحة التحليل. لا تتوفر قياسات ما قبل التفعيل. GitHub Insights → Traffic يقيس المستودع نفسه، لا الموقع المنشور.

[وثائق Cloudflare](https://developers.cloudflare.com/web-analytics/get-started/) · [سياسة الخصوصية](https://www.cloudflare.com/privacypolicy/)

### تحليل الاهتمامات والفجوات البحثية
- Google Analytics 4: G-MDC8KJC06R، ربط مباشر اختياري بعد موافقة الزائر. لا تستخدم GTM في الوقت نفسه لتجنب تكرار قياس الصفحة. Cloudflare مستقل.
- لا تُرسل عبارة بحث حرة: تُطابق قائمة ثابتة من الموضوعات التاريخية العامة وتُربط بمعرفات الفجوات G01–G14؛ الباقي "unmapped". لا بيانات شخصية أو نصوص اقتراحات. لا يشمل القياس زيارات غير الموافقين.
- أحداث: ariha_search (search_term, research_topic, gap_id, search_scope, result_state, result_count)، ariha_topic_request (gap_id, research_topic)، ariha_gap_interest (gap_id)، ariha_resource_click وariha_reference_open وariha_download (resource_id)، ariha_result_open وariha_compare (search_scope).
- يجب تعطيل Enhanced measurement: Site search وForm interactions وOutbound clicks في Web stream لتجنب تسجيل عبارات/روابط غير مصنفة؛ القياس المخصص موجود مسبقًا. لا تفعّل Google Signals أو الإعلانات.
- GA4 Admin → Custom definitions → Create custom dimension: Event scope؛ أسماء/معلمات: Gap ID=gap_id، Result state=result_state، Research topic=research_topic، Search scope=search_scope، Resource ID=resource_id. Search term بعد التحقق من المتاح مسبقًا؛ Result count مقياس مخصص اختياري.
- Explore → Free form؛ استورد Gap ID, Result state, Event name, Event count. Rows: Gap ID, Result state; Values: Event count; Filter: Event name exactly matches ariha_search. اختر الفترة وصدّر CSV. التقارير المخصصة تتأخر، ويبدأ جمع الأبعاد بعد تعريفها. استخدم فترتين متساويتين ولا تفسّر الصفوف غير المتاحة كصفر.
- صفحة research.html#interests: اقتراح موضوع ثابت، استيراد ملفين من التقارير المجمعة محليًا لحساب حجم البحث ونسبة عدم النتائج والتغير وربط الأولويات بالفجوات. لا ترسل الأداة الملفات ولا تحفظها. لا توجد بيانات فعلية معبأة مسبقًا.
- Google Search Console ينتظر رمز التحقق. GTM-P8QK2FFP لم يثبّت؛ يمكن الانتقال إليه بدل الربط المباشر إذا ضُبطت الحاوية لاحقًا.
