"""Supplemental judicial and Maarif-yearbook evidence."""
from library_and_place_research import LIBRARY_SUMMARY, MAARIF_REFS, MAARIF_WITNESSES

TUBA='https://www.tuba.gov.tr/files/yayinlar/tibkm-serisi/Osmanl%C4%B1%20Ulema%20Defterleri.pdf#page=185'
KEM='https://acikerisim.sakarya.edu.tr/bitstream/handle/20.500.12619/100777/T10566.pdf?sequence=1'
CHICAGO='https://www.lib.uchicago.edu/e/collections/mideast/microformat/ManuscriptsA-H.pdf#page=10'
ISAM='https://isamveri.org/salname/sayilar.php?sidno=D02458'
TUFS='https://www.tufs.ac.jp/common/fs/asw/tur/htu/list2.html'
def supplement(ctx):
 e,section,notice,table,link,ext,grid,card,refs=[ctx[k] for k in ['e','section','notice','table','link','ext','grid','card','refs']]
 body=notice('شواهد التعيينات والمكتبات','يضم الملحق مواضع تعيين قضائي من الفهارس والنصوص المنشورة، ومقابلة صور خمسة أعداد من سالنامة المعارف.')
 issue_links=''.join('<li>'+ext(url,f'{year} · ص{printed}')+'</li>' for _,year,printed,_,url in MAARIF_WITNESSES)
 body+=grid([
 card('929هـ / 1523م — مولانا حسين چلبي', '<span class="badge verified">مثبت في نقل الدفتر المتاح</span><p>ورد حسين چلبي (Hüseyin Çelebi) قاضيًا لأريحا ضمن عنوان لواء حلب. يذكر القيد مناصبه السابقة في الموصل وأياس. هذا إثبات منصب، لا انتماء عائلي أو مولد محلي.</p><dl><dt>المصدر: تحقيق دفتر قضاة ومدرسين</dt><dd>TSMA D.8823.1، الورقة 7a [33] وفق ترتيب التحقيق؛ XVI. Yüzyıl Osmanlı Ulema Defterleri، ص184، PDF185؛ نشر الأكاديمية التركية TUBA. يحدد المحقق تاريخ الدفتر 929هـ / 1523م.</dd><dt>الحد</dt><dd>النص المنشور مفحوص؛ صورة القيد لم تُقابل.</dd></dl>'+ext(TUBA,'فتح ص184 من التحقيق'),'J01'),
 card('1145–1146هـ / 1732–1734م — تعيينات قضاة باسم Eriha','<span class="badge pending">النسبة الجغرافية تحتاج تحققًا</span><p>قيد 77 [12b-4] يشير إلى انتهاء مدة السيد حسين في قضاء Eriha وتولية مولانا السيد مصطفى بـ300 آقجة يوميًا. قيد 323 [36a-2] يذكر نور الله وتثبيت التعيين السابق لمولانا السيد مصطفى. لا ندمج ذكري مصطفى آليًا، ولا نثبت أنها أريحا حلب دون سند إضافي يحدد الإقليم.</p><dl><dt>المصدر: رسالة تفريغ روزنامجة</dt><dd>Abdurrahman Kemaloğlu، H. 1145–1146 (M. 1732–1734) tarihli 5193-35 numaralı Anadolu Kazaskerliği Ruznamçe Defteri، جامعة سكاريا، 2023؛ القيدان 77 و323، على الترتيب.</dd><dt>الحد</dt><dd>لا أسماء آباء أو موضع سكن؛ التعيينات ليست أحكام قضاء محلية.</dd></dl>'+ext(KEM+'#page=104','القيد 77 في الرسالة')+' · '+ext(KEM,'فتح الرسالة والبحث عن القيد 323'),'J02'),
 card('مكتبتا شيخ ديب وعبد الكريم زاده', '<p>'+e(LIBRARY_SUMMARY)+'</p><p>يرد اسم الأولى مختصرًا إلى شيخ ديب في بعض الأعداد. تتطلب صلة الألقاب بالأسر دليلًا مستقلًا.</p><ul>'+issue_links+'</ul>'+link('family-mufti.html','ملف آل المفتي','ref')+' · '+link('families.html#family1','آل عبد الكريم','ref')+refs(MAARIF_REFS+' S20'),'J03'),
 card('نسخ سالنامات وسجلات شرعية بديلة','<span class="badge partial">فهارس؛ ليست تفريغًا اسميًا</span><p>فهرس ISAM يعرض العدد 23 (1313هـ، 36.03 MB)، والعدد 25 (1315هـ، 14.63 MB)، والعدد 35 (1326هـ، 21.77 MB). فهرس مشروع جامعة طوكيو للدراسات الأجنبية ومكتبة بايزيد يعرض أعدادًا بديلة منها 1313 و1326، لكن فتح الفهرس التفصيلي تعذر في هذه الجولة. كتالوج الميكروفيلم بجامعة شيكاغو يسجل نسخًا من أجزاء سجلات محاكم حلب؛ ليس دليلًا على وجود أحكام أريحا في جزء بعينه.</p><dl><dt>خطوة العمل</dt><dd>طلب الصفحات المصورة من الحافظ؛ البحث في فهارس أجزاء حلب وإدلب بأسماء المواضع واللقب، ومعرفة شروط طلب نسخة أو زيارة قاعة القراءة.</dd></dl>'+ext(ISAM,'أعداد ISAM')+' · '+ext(TUFS,'مشروع TUFS / بايزيد')+' · '+ext(CHICAGO,'فهرس ميكروفيلم شيكاغو'),'J04')
 ])
 return section('ملحق التعيينات القضائية وسالنامات المعارف',body,'late-supplement','شواهد أخرى ذات صلة مباشرة أو محتملة؛ مواضع ومصادر مفصلة وحدود مستقلة.')
