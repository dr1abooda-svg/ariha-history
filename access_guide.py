"""Archival access guide with precise page links where available."""
from nafahat_and_press_collations import HARVARD_MARC, NAFAHAT_HARVARD_IMAGES, NAFAHAT_HARVARD_RECORD
from afis_and_historical_grid import AWM_SARAQEB, FELLI_PDF, FELLI_UPDATE, LOUVRE, MAP_COMMONS, POGNON
from ariha_names_and_waqf import AMIN_641, IGARASHI_NEW, QANIBAY_CATALOGUE, QANIBAY_THESIS, THESIS
from aleppo_register6_and_kafr_lata import AMIN_CATALOG, IGARASHI, REGISTER_TEXT, TABAN
from ariha_and_kafr_ziba_witnesses import ZIBA_ORIGINAL, ZIBA_TEXT
from asfuna_gazetteer_and_cadastre import ARIHA_GAZ, ASFOUNA_GAZ, FRENCH_INVENTORY, MAATREM_GAZ, SFOUHEN_GAZ
from mastuma_and_summaq_witnesses import ENCED_INDEX, MASTUMA_BOOK, WEBER, WEBER_TEXT
from mastuma_inscription_and_service import FARMS, FARMS_TEXT
from mufti_beylan_and_aleppo import BEYLAN_1300, BEYLAN_1302, BEYLAN_1303, BEYLAN_1305
from qminas_and_istamak_witnesses import QMINAS_REGISTER, QMINAS_TRANSCRIPT
from qminas_and_road_witnesses import ROAD_GAZETTE, ROAD_LAW, ROAD_MICROFILM
from excavation_and_route_witnesses import EFE_REFERENCE, EFE_RIHA
from inscription_and_district_witnesses import (
    HANNA_P293, HARAWI_1953, HARAWI_CATALOGUE, HARAWI_DIGITAL, MEKTUME_AUTHOR, MEKTUME_STUDY,
)
from bulletin_and_manuscript_witnesses import (
    BULLETIN_ORDER, BULLETIN_TABLE, VIENNA_P198, VIENNA_P273,
)
from ledger_and_administrative_witnesses import (
    HALEP_FONDS, HALEP_LEDGER, SCHEFER_CATALOGUE, SCHEFER_PREFACE,
)
from historical_names_and_road_records import WRIGHT_PAGE
from manuscript_and_map_witnesses import BRITISH_LIBRARY, CHABOT_INDEX, SYRIAC_CATALOGUE, SYRIAC_DATES, SYRIAC_NAMES
from como_and_waqf_records import FAKRU_ORIGINAL, WAQF, WAQF_DEED_REF, WAQF_PLAN, WAQF_SYRIA
from archival_dates_and_ariha_administration import DECREE_386, KKA, KKA_CODE, REGISTER_PERIOD
from ariha_yearbooks_and_landmarks import CANBAZ_ARIHA, CANBAZ_RECORD, NUR_YEK
from comparative_plates_and_registers import SUYUTI
from baths_and_ottoman_registers import KURT_CATALOG, KURT_PAGE, ORDER_DATES, REGISTER_SUMMARY
from comparative_editions_and_local_records import COURT, COURT_CODE, COURT_PERIOD, SAL1317, SAL1318, TD125, TD397
from corona_and_ariha_avariz import AVARIZ_FINDING, AVARIZ_NUMBER, AVARIZ_PAGES, BAYRAKTAR, METU_PAGE
from court_and_place_research import AHKAM, AHKAM_TEXT, GUIDE
from court_and_rural_history_research import MAD, MAD_CATALOG, MHM_ORDER
from directory_and_court_catalogues import AHKAM5, AKTURK, KARASU, KARASU_FINDING, YUNSU
from shnan_baserfout_and_census_sources import CATALOGUE, CINII, TOYO
from late_ottoman import TDBB as TDBB_PDF
from mastuma_and_ariha_routes import GUIDE_FINDING, TIMAR_CODE, TIMAR_GUIDE, TIMAR_THESIS
from facsimile_research import TD397_IMAGE
from heritage_survey_and_waqf import DEPUTY, MUBARAK_SCAN, SAL1299_IDLIB, WAQF as MUBARAK_FINDING
from idlib_early_court_and_communications import SAL1319_CHICAGO
from water_landmarks_and_yearbooks import SAL1302_IDLIB, SAL1305_ARIHA, SAL1305_IDLIB
from waqf_bara_and_register_evidence import WAQF_BOOK, WAQF_PHOTO_FINDING, WAQF_PLATES
from waqf_index_and_village_rows import AMIN_ENTRY, SAL1300_IDLIB, WAQF_CATALOGUE
from soubat_and_archival_witnesses import WAQF_EDITION, WAQF_NOTE, WAQF_OMISSION, WAQF_TEXT
from dating_research import AVARIZ, TD397_TEXT
from inscription_research import SAL1284, SAL1285, SAL1290
from inscriptions_waqf_and_reference_boundaries import WAQF_TEXT as BEDITA_WAQF_TEXT
from kafr_lata_names_and_fiscal_terms import MAP_IDLIB as IDLIB_SHEET, MAP_LARUZ, NUFUS, POPULATION
from kafr_lata_and_riha_sources import CNRS_MAP, YEARBOOK_29, YEARBOOK_29_NOTE, YEARBOOK_LOCATOR
from kafr_haya_and_census_witnesses import QADIRI_FINDING, QADIRI_INDEX, SICIL_CATALOG, SICIL_CODE
from library_and_place_research import LIBRARY_SUMMARY, MAARIF_REFS, MAARIF_WITNESSES
from maps_and_administration_sources import add_access_cards
from nuri_and_ariha_appointments import (
    APPOINTMENT_CODES, DIRECTORS_PERIOD, EFE_PAGE, NURI_FACSIMILE, NUR_IMAGES, NUR_LOCATOR, URKMEZ,
)
from park_and_landscape import LAYER_ITEM, NAVIGATOR, PARK_MAP, PARK_RECORD, PARK_SECTION
from mufti_ahdali_research import AARI_COPIES, AHDALI_ITEM, AHDALI_SAHYUN, AHDALI_STUDENTS, AHDALI_VARIANT, JUNDI_PDF
from mufti_family_collation import FURQAN_ISTANBUL
from mufti_family_dossier import FURQAN_ARIHA, FURQAN_CATALOGUE, FURQAN_COVER, FURQAN_EXCERPT, MECLIS_1767, MECLIS_EDITION
from mufti_office_and_family_research import IDLIB_1916, ILMIYE_CATALOG, JISR_1916
from jarade_avariz_and_road import GUNDUZ
from mufti_register_and_water_research import ATATURK_NUR, BIB_ALEX, ISAM_ACCESS, ISAM_MUFTIS, NUR_1306, PROMOTION, YILDIZ
from nahla_waqf_and_toponyms import GHAZZI_AWQAF, GHAZZI_ZAWIYA, TABBAKH_5, YILDIRIM_CATALOG
from objects_maps_and_appointments import EFE, HAMA_MAP, MAP_IDLIB, MAP_INDEX, MAP_MAARRET
from photographs_and_historical_locators import INDEX_1040, KAFR_LATA_INDEX, MONTIS, REGISTER_FINDING, SARAQEB, SARAQEB_FINDING
from paintings_memoirs_and_census_access import CENSUS_INDEX, CENSUS_LIBRARY, CENSUS_PRINT, CEVDET_LETTER, MEMOIR_CATALOG
from parallel_registers_and_heritage import ABBREVIATED_LOCATORS, KAZCI, KKA3, KKA3_CODE, SUMMARY_279, SUMMARY_422, SUMMARY_PERIOD, TKGM_FOLIOS
from place_research import WAQF
from register_names_and_conservation import SAL1306_ARIHA
from register_originals_and_villa import MATAH_PHOTO, TELMARWAN_PHOTO
from quarters_and_ain_laruz import SAL1320, SAL1321
from register_and_monument_research import CAKAR, OZTURK_CENSUS
from routes_and_heritage_witnesses import FRENCH_MAP_ACCESS, FRENCH_MAP_CATALOG, FRENCH_MAP_CODE, FRENCH_MAP_TITLE, MAP_CATALOG
from source_collations_and_scans import HARRAN, HARRAN_FINDING
from tomb_and_local_register_readings import GAZETTE_CATALOG, GAZETTE_FILE, SCHOOL
from urban_survey_and_talat import TALAT, TALAT_CODE, TALAT_HOLDER, TALAT_POST, TALAT_TITLE
from waqf_and_site_layers import LOISEAU_WAQF
from waqf_copies_and_kafr_lata import CAKAR_PAGE, COPIES, COPY_CODES, REGISTER_INDEX
from wadi_ariha_and_feissel import IDLIB_FINDING, IDLIB_MAP, MAARRA_FINDING, MAARRA_MAP, TOKYO_MAP_CODES
from waterworks_and_court_research import DAGTEKIN, KABACIK, KABACIK_PDF
from yearbook_evidence import SAL1314, SAL1326
from yearbook_series_and_survey_records import REVIEW_DATE, SAL1322, SAL1323, SAL1324

BOA='https://katalog.devletarsivleri.gov.tr/'
BOA_INFO='https://www.devletarsivleri.gov.tr/Sayfalar/Sayfa.aspx?h=AA54A70923B86C8AD74249E0E555F5948A9923AE2A51E06E2DFE30B4D635A1E2&icerik=12'
BETSIS='https://www.devletarsivleri.gov.tr/Sayfalar/Sayfa.aspx?h=E82E2E152A0EDDCEBACD12E4FD6194A33830B07932BDA84FE10AA35AE29E62D3&icerik=1045'
TD397=TD397_TEXT+'#page=342'
ISAM='https://isamveri.org/salname/sayilar.php?sidno=D02458'
MAARIF='https://isamveri.org/salname/sayilar.php?sidno=D02473'
KILIS_STUDY='https://www.kilispostasi.com/images/files/2025/11/69171005801c8.pdf#page=72'
PHD='https://avesis.ktu.edu.tr/yonetilen-tez/ead83165-c7d9-4366-a375-0a4de86ec776/tanzimat-doneminde-ayintabin-gaziantep-sosyal-ve-ekonomik-yapisi-1839-1876'
TDBB='https://kutuphane.tdbb.org.tr/en/books/osmanli-belgelerinde-halep'
CHICAGO='https://www.lib.uchicago.edu/e/collections/mideast/microformat/ManuscriptsA-H.pdf#page=10'
TTK='https://kutuphane.ttk.gov.tr/details?id=573000'
NDL='https://ndlsearch.ndl.go.jp/en/books/R100000002-Ia1000030847'
TUNIS='https://www.bibliotheque.nat.tn/BNTK/doc/SYRACUSE/5789170'
IFPO='https://www.ifporient.org/ressources/mediatheque-ifpo/bibliotheque-damas/'
types={'population':'دفاتر النفوس والإحصاء','tahrir':'دفاتر التحرير','court':'المحاكم الشرعية والقضاء','petition':'عرائض وأوامر ووثائق إدارية','yearbook':'السالنامات والمطبوعات الرسمية','education':'المعارف والمكتبات','waqf':'حجج الأوقاف','map':'خرائط تاريخية','archaeology':'تقارير المسح الأثري','manuscript':'المخطوطات'}
states={'original':'نسخة مصورة أو مجموعة رقمية','text':'نص منشور أو دراسة متاحة','catalog':'فهرس أو رقم حفظ مثبت بالإحالة','lead':'خيط بحث؛ الصلة تحتاج تأكيدًا'}
priorities={'1':'عاجلة — لسد فجوة اسمية','2':'مهمة — لتوسيع التسلسل','3':'استكشافية — للتحقق من الصلة'}
# Each card records the extent of source access and verification.
def record(id,title,period,kind,state,priority,holder,code,known,limit,request,links,refs,gaps,related):
 return dict(id=id,title=title,period=period,kind=kind,state=state,priority=priority,holder=holder,code=code,known=known,limit=limit,request=request,links=links,refs=refs,gaps=gaps,related=related)
records=[
record('A01','دفتر نفوس ولاية حلب: أريحا','1265هـ / 1849م','population','catalog','1','الأرشيف العثماني، إسطنبول','BOA NFS.d 3724 (109 صفحات)','إحالة يلدراي يلدرم، أطروحة جامعة كارادنيز التقنية 2017، ص148 هامش 692 تذكر أريحا. يحدد يلدرم ص١٠١–١٠٩ لقيد عينتاب، ويحدد باموك ص٧١–٨١ لقيد ضيوف كيلس، ويحيل أوزتورك ص١٩–٢٠ إلى دار والي حلب.','صفحات أريحا غير محددة؛ النص الكامل للأطروحة لم يعد قابلًا للتنزيل من الرابط الموقّع الذي عُثر عليه. أسماء أريحا تحتاج إلى تحديد صفحتَي البداية والنهاية وقراءة القيود الأصلية.','اطلب فهرس الدفتر وصور جميع الصفحات المختصة بأريحا مع الغلاف والترقيم. دوّن الحي، الاسم، الأب، العمر، المهنة والملاحظات حيث ترد؛ تحقّق من نطاق الفئات.',[(BOA,'البحث عن NFS.d 3724'),(PHD,'بطاقة الأطروحة (بيانات ببليوغرافية)'),(KILIS_STUDY,'حاشيتا باموك عن صفحات كيلس'),(OZTURK_CENSUS+'#page=8','إحالة موضع قيد دار والي حلب')],'S37 S147 S16',['G04','G05','G06'],[('late-ottoman.html#R02','دليل ذكر أريحا في الدفتر')]),
record('A02','دفتر نفوس مجاور للمقارنة','القرن التاسع عشر','population','lead','2','الأرشيف العثماني، إسطنبول','BOA NFS.d 3727','يصفه يلدرم بمجمل لـ٤٩ قضاءً مع نواحيها، ويعيّن ص٤٠–٤٤ لعينتاب ونواحيها. ويحدد باموك ص٢٥ لكيلس، وأوزتورك ص٧ لحلب.','لم يثبت أن هذا الدفتر يشمل أريحا. رقم 49 لا يعني 49 عائلة أو قرية لأريحا.','اطلب وصف الوحدة الإدارية والفهرس أولًا؛ إذا ظهرت أريحا السورية فاطلب القسم المعني فقط.',[(BOA,'فهرس الأرشيف'),(PHD,'مرجع الدراسة'),(KILIS_STUDY,'موضع الإحالة إلى ص٢٥ من المجمل'),(OZTURK_CENSUS+'#page=9','موضع الإحالة إلى ص٧ للمجمل')],'S37 S147 S16',['G04','G06'],[('late-ottoman.html#R03','السجل المرشح')]),
record('A03','دفتر تحرير 1040: عليم بن صباح وعبد الرحيم','933هـ / 1526م','tahrir','catalog','1','الأرشيف العثماني، إسطنبول','BOA TD / TT.d 1040 (الرقم القديم 264)','1058 صفحة وفق وصف الدفتر. قضاء أريحا 784–1057؛ جبل بني عليم 872–884، جبل السماق 886–911. تحيل الحواشي 995–997 من الجزء الأول لتحرير 397، ص334 المطبوعة / PDF342، إلى ص888–889 من الأصل. وتذكر الحاشية 996 رئيسَي المحلة.','صور 1040 غير معاينة؛ الرسم العربي لعالم/عليم بن صباح غير محسوم، ولا إثبات قرابة مع عبد الرحيم أو اتصال بعائلة حديثة.','اطلب ص887–892 أولًا (خصوصًا 888–889)، ثم بقية قيود أريحا من الفهرس. راجع الصفحات والعناوين مع قارئ سياقت.',[(BOA,'البحث عن TT.d 1040'),(TD397,'هامش الإحالة في الطبعة الرسمية')],'S01 S02 S04',['G01','G03'],[('td1040.html','ملف دفتر 1040')]),
record('A04','دفتر تحرير 397: الأصل المصور','943هـ / 1536م','tahrir','original','1','الأرشيف العثماني؛ مكتبة المجمع التاريخي التركي TTK، أنقرة','BOA TD / TT.d 397؛ B.I/5890-2؛ ISBN 9789751948137','الجزء الثاني المصوّر، 2010، رقم النشر 110. أريحا ص٥٣٥–٥٣٧ في الملف ص١٥١ و١٥٠؛ جبل بني عليم ص٥٧٣–٥٧٨ في الملف ص١٣٣ إلى ١٣٠.','قوبلت مواضع العناوين والوقف والزيت. تحتاج الأسماء الفردية إلى قراءتين مستقلتين وموضع كل اسم في السطر.','ابدأ بفتح ص١٥١ وص١٥٠ من الملف. استخدم ص١٣٣ لعنوان ناحية جبل بني عليم، ثم ص١٣٢ إلى ١٣٠ لبقية الصفحات المستهدفة.',[(TD397_IMAGE,'كامل الجزء المصور'),(TD397_IMAGE+'#page=151','ص٥٣٥ · عنوان ريحا والوقف'),(TD397_IMAGE+'#page=150','ص٥٣٦–٥٣٧ · المحلة الثانية والزيت'),(TD397_IMAGE+'#page=133','ص٥٧٣ · جبل بني عليم'),(TTK,'كتالوج الجزء المصور: TTK')],'S03 S08 S27',['G02','G03','G07','G08','G15'],[('td397.html','ملف الدفتر'),('names.html','فهرس القراءات')]),
record('A05','دفتر تحرير 397: النص الرسمي المنقول','943هـ / 1536م؛ نشر 2010','tahrir','text','1','منشورات الأرشيف العثماني؛ TTK، أنقرة','المجلد الأول؛ B.I/5890-1','طبعة الدراسة والنقل اللاتيني متاحة؛ موضع ص334 المطبوعة (PDF342) فيه إحالات 1040، ومواضع أريحا وجبل بني عليم في نص التحرير المنشور.','النقل ليس صورة مخطوطة، ولا يثبت قراءة كل اسم؛ الترقيم المطبوع يختلف عن ترقيم الأصل.','نزّل النص للمقارنة، ودوّن أرقام صفحات الأصل والمطبوع كلًا على حدة؛ قابل القراءة بالصورة في A04.',[(TD397,'فتح ص334 المطبوعة'),('https://kutuphane.ttk.gov.tr/details?id=572349','فهرس الجزء الأول TTK'),('https://www.devletarsivleri.gov.tr/Sayfalar/Yayinlar/Yayinlar.aspx','منشورات الأرشيف')],'S01 S04 S27',['G01','G02','G03'],[('evidence.html#villages','قيود قرى جبل بني عليم')]),
record('A06','دليل سجلات المحاكم الشرعية العثمانية بدمشق','دليل مطبوع 1999','court','catalog','1','مركز الوثائق التاريخية، دمشق (مجموعة السجلات)؛ نسخ من الدليل في اليابان وتونس','ISBN 2901315542؛ NDL Y775-M113؛ تونس A-4-16137','دليل Brigitte Marino وTomoki Okawara ودعد الحكيم لسجلات المحاكم العثمانية المحفوظة بمركز الوثائق التاريخية. فهرس NDL والفهرس التونسي يثبتان وجود الدليل. Archnet يصف انتقال كثير من سجلات حلب إلى دمشق.','هذه فهارس للدليل ووصف لمجموعة حلب؛ لم يحدد سجل خاص بأريحا أو حفظه الفعلي الحالي. لا نسخة رقمية كاملة للدليل ثبت الوصول إليها.','اطلب صفحات الفهرس المعنية بحلب وإدلب وريحا، أرقام السجلات وتواريخها وفهارس المواضع. اسأل عن قيود الميراث والوقف والبيع والزواج إن كانت محفوظة.',[(NDL,'فهرس المكتبة الوطنية اليابانية'),(TUNIS,'فهرس المكتبة الوطنية التونسية'),('https://www.archnet.org/collections/3087','وصف مجموعة محكمة حلب'),(IFPO,'استفسار مكتبة المعهد الفرنسي للشرق الأدنى')],'S14 S15',['G04','G05','G06','G07','G17'],[('late-ottoman.html#late-supplement','شواهد القضاء')]),
record('A07','سجلات محكمة حلب بالميكروفيلم','العهد العثماني؛ نطاق الأجزاء يُتحقق منه','court','catalog','2','جامعة شيكاغو، Regenstein Library، قسم الشرق الأوسط','microfm DS39 A370؛ microfm DS39 A3702','فهرس المجموعة الرقمية يسجل ميكروفيلم لسجلات محاكم حلب.','لم يثبت أن أجزاء الميكروفيلم تشمل أريحا؛ لا نستنتج عدد المجلدات أو سنواتها من OCR غير واضح. الاستفادة قد تتطلب مراسلة أو زيارة.','اطلب بيانات الأجزاء والمجلدات والفهارس؛ هل يوجد Eriha/Riha/Ariha/Idlib؟ إن ثبتت الصلة اطلب صور المواضع وشروط استخدامها.',[(CHICAGO,'فهرس الميكروفيلم، PDF ص10'),('https://www.lib.uchicago.edu/e/collections/mideast/microformat/','مجموعة الشرق الأوسط')],'S14 S15',['G04','G05','G06','G17'],[('research.html#G04','فجوة وصل الأسر')]),
record('A08','عريضة أريحا وأختام أهلها ومراسلتان','١٢٨٣–١٢٨٤هـ / ١٨٦٧م','petition','original','1','الأرشيف العثماني؛ نشر اتحاد بلديات العالم التركي TDBB','BOA MVL 1060/8 و1060/9؛ ص٤٦٨–٤٧٣ في المطبوع','قوبلت عريضة الأهالي ومراسلة إحالتها وطلب التحقيق بصورها في طبعة Osmanlı Belgelerinde Halep. تظهر خمسة صفوف من الأختام في صورة العريضة.','الأسماء السبعة من تفريغ الطبعة. يلزم تصوير أوضح لقراءة الأختام ومراجعة الأسماء وإتمام ملف التحقيق.','ابدأ من صورة العريضة ص٤٧٢ في الملف. اطلب صور الأصل عالية الدقة مع الوجه الخلفي وجواب التحقيق وقرار الصدارة.',[(TDBB,'كتالوج الناشر'),(TDBB_PDF+'#page=470','صورة مراسلة التحقيق'),(TDBB_PDF+'#page=472','صورة العريضة والأختام'),(TDBB_PDF+'#page=474','صورة مذكرة الإحالة'),(BOA,'طلب الأصل')],'S39',['G04','G06'],[('late-ottoman.html#R04','مراسلة ٤ حزيران'),('late-ottoman.html#R05','العريضة ومذكرة ٢ حزيران')]),
record('A09','اعتراض أهالي أريحا سنة 1877','1877م','petition','catalog','2','الأرشيف العثماني (رقم منقول)','BOA ŞD 2271/34.27','رواية منشورة لفارس الأتاسي تشير إلى اعتراض الأهالي؛ تظهر في السجل المتأخر أسماء وكلاء.','رقم الحفظ منقول، ولم تُقابل صورة الوثيقة أو كامل الأسماء. تحقق من بنية رقم الملف/المرفق في الفهرس.','ابحث ضمن ŞD عن 2271/34، واطلب المرفق 27 وما يرتبط به من تواقيع وأختام ومضابط.',[(BOA,'فهرس الأرشيف')],'S40',['G04','G06'],[('late-ottoman.html#R06','السجل المتأخر')]),
record('A10','سالنامات ولاية حلب — المجموعة الرقمية','1284–1326هـ (أعداد متاحة حسب الفهرس)','yearbook','original','1','مكتبة ISAM، إسطنبول','D02458','قوبلت وظائف ناحية أريحا في ١٢٨٤هـ ص٤٣، و١٢٨٥هـ ص٤٧، و١٢٩٠هـ ص٤٩. قوبلت كذلك صفحات ١٣١٣هـ ص٢١٤–٢١٦، و١٣١٤هـ ص٢٢١–٢٢٣، و١٣١٥هـ ص٢٢٥–٢٢٧، و١٣٢٦هـ ص٣٠٦ و٣٠٩ و٣١٠.','السالنامة نشرة سنوية. تحتاج تواريخ الحصر والتعيين وأسباب اختلاف عدد المحلات والقرى إلى وثائق مكملة.','قابل وصف القصبة وفهرسي المحلات والقرى في ١٣٢٦هـ. راجع قرارات التعيين لأسماء مديري الناحية، ثم طابق أسماء القرى مع النشرات والخرائط.',[(ISAM,'فهرس السالنامات'),(SAL1284+'#page=44','١٢٨٤هـ · مأمور الضبطية'),(SAL1285+'#page=48','١٢٨٥هـ · مدير الناحية'),(SAL1290+'#page=49','١٢٩٠هـ · مدير الناحية'),(SAL1314+'#page=223','١٣١٤هـ · إدارة الناحية'),(SAL1326+'#page=305','١٣٢٦هـ · وصف القصبة'),(SAL1326+'#page=308','١٣٢٦هـ · فهرس المحلات'),(SAL1326+'#page=309','١٣٢٦هـ · أسماء القرى')],'S22 S33 S35 S41 S42 S62 S63 S66 S67 S87 S88 S89',['G04','G06','G15','G16'],[('witnesses.html#W07','شواهد الإدارة المبكرة'),('late-ottoman.html#R07','سالنامة ١٣١٣'),('late-ottoman.html#R11','سالنامة ١٣١٤'),('late-ottoman.html#R09','سالنامة ١٣١٥'),('late-ottoman.html#R10','سالنامة ١٣٢٦'),('evidence.html#yearbooks','مكتبة السالنامات')]),
record('A11','سالنامات نظارة المعارف · مكتبتا أريحا','1316–1321هـ','education','original','2','مكتبة ISAM، إسطنبول','D02473؛ أعداد ١٣١٦ و١٣١٧ و١٣١٨ و١٣١٩ و١٣٢١هـ',LIBRARY_SUMMARY,'عدد ١٣٢٠هـ غير ظاهر في الفهرس. تبقى صلة الألقاب بالأسر وتاريخ إنشاء كل مكتبة بحاجة إلى وثائق أخرى.','اطلب سجل الوقف أو إنشاء المكتبة، وراجع أي جرد مستقل يعين تاريخ الحصر والموضع.',[(MAARIF,'فهرس سالنامات المعارف')]+[(url,f'{year} · ص{printed}') for _,year,printed,_,url in MAARIF_WITNESSES],MAARIF_REFS+' S20',['G05','G06','G16'],[('late-ottoman.html#J03','بطاقة المكتبتين'),('families.html','الأسر')]),
record('A12','أمر سلطاني رقم ١٩١ · عائلة الحاج حسن باشه','١٧٢٤م','petition','text','2','مركز الأبحاث التاريخية بدمشق خلال مشروع سجلات حلب، وفق الرسالة','دفتر أوامر ولاية حلب ١١٣٣–١١٣٨هـ؛ الحكم ١٩١، ص١١١؛ التفريغ ص٦٨–٦٩','تضع مقدمة رسالة داغتكين الدفتر ضمن وثائق المشروع الذي نسقته جامعة كلس ٧ أراليك. رقم الرسالة ٣١٣٣٩٥.','رقم الحفظ الحالي وصورة الأصل قيد البحث. وتحتاج مطابقة أرقام مجلدات مجموعة حلب إلى وصف الأقسام داخل كل مجلد.','اطلب من مركز الوثائق التاريخية ومواد مشروع سجلات حلب رقم حفظ دفتر الأوامر وصورة ص١١١ والصفحات المجاورة، مع عنوان الدفتر وترقيمه.',[(DAGTEKIN,'بطاقة الرسالة'),(KABACIK,'دراسة منسّق المشروع'),(KABACIK_PDF+'#page=2','وصف المشروع ومجموعة دمشق'),(KABACIK_PDF+'#page=11','مثال على تركيب مجلد من دفاتر متفرقة')],'S38 S219 S223',['G06','G17'],[('late-ottoman.html#R01','الحكم وشواهد الأجيال'),('archive-access.html#A06','دليل سجلات دمشق')]),
record('A13','دفتر تعيينات العلماء والقضاة','929هـ / 1523م','court','text','2','الأرشيف؛ نشر الأكاديمية التركية TUBA','TSMA D.8823.1؛ الورقة 7a [33]','التحقيق المنشور ص184 (PDF185) يذكر حسين چلبي قاضيًا لأريحا.','إثبات وظيفة في تحقيق منشور؛ لا يثبت مكان ميلاده أو عائلته، والصورة الأصلية لم تُقابل.','اطلب صورة الورقة 7a من الحافظ بعد تأكيد الرقم، وراجع سياق التعيين.',[('https://www.tuba.gov.tr/files/yayinlar/tibkm-serisi/Osmanl%C4%B1%20Ulema%20Defterleri.pdf#page=185','التحقيق المنشور'),(BOA,'بوابة الأرشيف')],'S04',['G06'],[('late-ottoman.html#J01','موضع ذكر القاضي')]),
record('A14','التحريرات اللاحقة والسجلات المالية','1518–القرن السابع عشر','tahrir','catalog','2','الأرشيف العثماني ومجموعات الطابو (يُتحقق من الحافظ لكل رقم)','TD 93، 454، 493، 610؛ MAD 678 و3400 و2989 و3847','أرقام ومواضع أولية في سجل الدفاتر؛ تحرير 454 ص381–384، 493 ص442–446، 610 ص440–444 وفق الخطة السابقة. وقوبل نقل ٣٤٠٠ ص١٠٢–١٠٣ في جداول سنة ١٦١٦.','الإحالات لا تؤكد وجود كل خانة اسمية؛ الوثائق المالية والعوارض لا تطابق تعداد النفوس. تحدد الفهارس الحافظ والرقم الحديث.','قابل 397 المصوّر واطلب صفحات 1040 والتحريرات التالية كما في خطة الطلب، ثم الحواشي والأوقاف والعوارض؛ لا تدمج أسماء متشابهة قبل إثبات الهوية.',[(BOA,'فهرس الأرشيف'),(AVARIZ+'#page=31','نقل جداول عوارض أريحا')],'S02 S04 S06 S07 S08 S19',['G03','G07','G08','G14'],[('archives.html','فهرس جميع الدفاتر'),('research.html#requests','خطة التحريرات')]),
record('A15','حجة وقف السلطان المؤيد شيخ · موضع أريحا المرجّح','٤ جمادى الآخرة ٨٢٣هـ بحسب ملحق الوثيقة','waqf','text','2','دفترخانة وزارة الأوقاف، القاهرة، وفق إحالة جوليان لوازو','حجة ٩٣٨ قديم؛ أملاك الشام، البند ١١، الأسطر ٤٣٠–٤٣٥؛ مدخل أمين ٣٥٢','يسمي لوازو قرية Arbiḥā في أعمال حلب. ويؤيد تعيينها بأريحا السورية قيد وقف نفس ريحا على جامع المؤيد في رأس تحرير ٣٩٧. ويطابق إيغاراشي الحجة مع مدخل ٣٥٢ في فهرست أمين.','تلزم صورة الأسطر لتدقيق الرسم العربي وما يدخل في الوقف وحدوده. حصة ريحا من إيراد الجامع تحتاج كذلك إلى حساب الأوقاف المرتبط بها.','اطلب صورة الأسطر ٤٣٠–٤٣٥ مع الأسطر الملاصقة والهوامش. قابل المدخل ٣٥٢ في طبعة ١٩٨١، واسأل عن رقم الحفظ الجاري للحجة ٩٣٨ قديم. قابل القيد بص٥٣٥ من تحرير ٣٩٧، ثم بطلب ورقة ١٤٢أ وما يجاورها وأوراق ١٣ب–١٤أ من KKA 556.',[(IGARASHI,'مطابقة الحجة مع مدخل ٣٥٢'),(AMIN_CATALOG,'بطاقة طبعة فهرست أمين'),(LOISEAU_WAQF,'ص١٧٠، البند ١١ والأسطر ٤٣٠–٤٣٥'),(WAQF+'#page=30','الإحالة الببليوغرافية للحجة'),('https://archive.org/download/fnn03/fnn260.pdf#page=116','مقدمة نشر المقتطفات (١٩٩٤)'),(TD397_TEXT+'#page=62','سطر إيراد الجامع في الجدول'),(TD397_TEXT+'#page=72','فهرس مواضع دفتر الأوقاف')],'S224 S230 S231 S83 S03 S08 S112 S135',['G07'],[('timeline.html#T170','ذكر القرية سنة ١٤٢٠'),('witnesses.html#W16','مقابلة الحجة والتحرير'),('td397.html','تحرير ٣٩٧')]),
record('A16','دفتر أحكام حلب ٢: حكمان يذكران أريحا','١١٦٩هـ / ١٧٥٥–١٧٥٦م، وحاشية ١١٧٥هـ','petition','text','2','الأرشيف العثماني، إسطنبول؛ رسالة جامعة فرات رقم 903027','A.DVNS.AHK.HL.d 2، ص١٣٠ حكم ١ وص١٦٠ حكم ٣','قُرئ في التفريغ أمر جباية إلى قاضيَي حلب وأريحا ومطالبة بقرض إعمار قرية تابعة لقضاء أريحا.','تلزم صور صفحتَي الدفتر والحاشية لتدقيق صيغ القرى والتواريخ. نتيجة التنفيذ تحتاج إلى متابعة السجلات المحلية.','اطلب الصفحتين ١٣٠ و١٦٠ مع البيانات الهامشية والصفحات الملاصقة. تحقق في فهارس قضاء حلب وإدلب من أي قيد تنفيذ أو مطالبة لاحقة.',[(GUIDE,'دليل سلسلة الدفاتر'),(AHKAM,'فهرس رسالة جامعة فرات'),(AHKAM_TEXT,'التفريغ المقروء'),(BOA,'طلب الصفحتين')],'S152 S153',['G06','G15'],[('late-ottoman.html#R18','شكوى الجباية'),('late-ottoman.html#R19','مطالبة بقرض القرية')]),
record('A17','عوارض ١٠٨٩هـ · المفصّل والمجمل','١٠٨٩هـ / ١٦٧٨م مع حواشٍ لاحقة','tahrir','catalog','2','الأرشيف العثماني، إسطنبول','MAD 678؛ Kâmil Kepeci, Mevkufat 2684','يعيّن الفهرس ص٣٠٤–٣١١ لبلدة أريحا في المفصّل. ويعرّف أنور تشاكار المجمل ٢٦٨٤ بأنه نظير المفصّل، ويقابل مثالًا من أنطاكية بينهما.','ورقة أريحا في المجمل واتصال الدفترين بتحرير حسن أفندي المذكور في الحكم ١٩١ يحتاجان إلى المقابلة.','اطلب صور MAD 678 ص٣٠٤–٣١١ والصفحات التي تعين عنوان القضاء. اطلب فهرس ٢٦٨٤ وقيد Eriha/Riha إن وجد. قابل رؤوس القيود وأسماء الفئات وأعدادها مع الحكم.',[(BOA,'فهرس الأرشيف'),(CAKAR+'#page=5','تعريف المفصّل والمجمل'),(TD397_TEXT+'#page=72','صفحات أريحا في فهرس المفصّل')],'S07 S38 S157',['G06','G14','G17'],[('archives.html#kk2684','بطاقة المجمل'),('witnesses.html#W20','الحكم ١٩١ والمفصّل والمجمل')]),
record('A18','دفتر المهمة ٧٣ ورسالة قاضي أريحا','١٠٠٣–١٠٠٤هـ / ١٥٩٤–١٥٩٥م','petition','text','2','الأرشيف العثماني، إسطنبول','A.DVNS.MHM.d 73، ص٧٨، الأمر ١٨١','نشر يونس قيرايِت تفريغ الأمر الذي يذكر رسالة قاضي أريحا وعبد الرحمن بصفة مفتٍ شافعي.','تعيين اسم القرية وتاريخ الأمر ونطاق الإفتاء يحتاج إلى مقابلة الأصل.','اطلب صورة ص٧٨ والصفحات المتصلة بها. قابل سطر اسم القرية وصفة المفتِي، وابحث عن تاريخ هامشي أو أمر تابع.',[(MHM_ORDER,'ص١٧٣ من تفريغ الناشر'),(BOA,'طلب صورة دفتر المهمة')],'S172',['G05','G06'],[('late-ottoman.html#R20','بطاقة الأمر'),('witnesses.html#W25','مقارنة شواهد الإفتاء')]),
record('A19','دفتر الأحكام المالية وقيد قرى أريحا','١٠٩٥هـ / ١٦٨٤م','petition','text','2','الأرشيف العثماني، إسطنبول','MAD 2931، ص٢٧٥ الحكم ٢، وص٣١٤ الحكمان ١ و٢','يتيح تفريغ محيتين أكباش نص ثلاثة قيود مالية تتناول قرى تابعة لأريحا ومزرعة.','قراءة Erne وMaʿarre وأسماء أخرى تحتاج إلى صورة الدفتر. ويختلف المبلغ الوارد في موضعين من حكم Erne.','اطلب صور ص٢٧٥ و٣١٤ وما يجاورهما، وقابل المبلغين في الحكم الأول وصيغ القرى وتواريخ خاتمة الأحكام.',[(MAD_CATALOG,'بطاقة الرسالة رقم 736073'),(MAD,'النص المنشور'),(BOA,'طلب الصفحات')],'S173',['G06','G14','G15'],[('late-ottoman.html#R21','قيد Erne'),('late-ottoman.html#R23','قيد المزرعة')]),
record('A20','دفترَا تعيين مفتي أريحا وإدلب','١٢٢٥–١٣٣٠هـ، نطاق الدفترين','court','text','1','أرشيف المشيخة في دار إفتاء إسطنبول؛ فهرس إسام','MŞH I 035 و036؛ أريحا ورقة ٥٦أ وص١٤٣؛ إدلب ورقة ٤٨ب وص١١٥','يقيّد فهرس إسام الدفترين. وتعين رسالة يلدز صفحات أريحا وإدلب وتورد خمسة تعيينات في أريحا.','تحتاج النسب وصيغ الأسباب وتواريخ التعيين إلى مقابلة الصفحات المصورة.','اطلب الموضعين والصفحات الملاصقة لكل قضاء. قارن رأس القيد واللقب والسبب مع الجدولين في ص١٧٨–١٧٩.',[(ISAM_MUFTIS,'فهرس المشيخة، ص٣٣ المطبوعة'),(YILDIZ,'جدولا أريحا وإدلب في دراسة يلدز')],'S189 S191',['G04','G05','G06'],[('family-mufti.html#mufti-appointments','جدول تعيينات أريحا'),('late-ottoman.html#R31','قيد تعيين إدلب')]),
record('A21','ملف أحوال محمد نوري أفندي وتذكرة ترفيعه','القرن التاسع عشر وأوائل القرن العشرين','court','text','1','أرشيف المشيخة في دار إفتاء إسطنبول؛ تذكرة الترفيع لدى الأرشيف العثماني','Meşihat Sicill-i Ahvâl 128/9؛ رقم القيد 1618؛ Y.MTV.115/86','تنقل دراسة يلدز عن ملف الأحوال. وتُقرأ رتبتا إزمير وأدرنة في صورة متن التذكرة المنشورة.','توضح إسام أن صور ملفات أحوال العلماء لا تُتاح عبر الويب. وتحتاج الموافقة السلطانية إلى صورة الهامش.','استفسر من إسام أو دار الإفتاء عن الاطلاع المأذون به على الملف الكامل. واطلب من الأرشيف العثماني صورة التذكرة بجميع الهوامش.',[(ISAM_ACCESS,'بيان إسام عن إتاحة مجموعة الأحوال'),(YILDIZ,'ترجمة ملف الأحوال، ص١٧٥–١٧٨'),(PROMOTION,'الصورة وتقديم ناشرها'),(BOA,'فهرس التذكرة')],'S189 S190',['G04','G05','G06'],[('late-ottoman.html#R29','ملف الأحوال'),('late-ottoman.html#R30','تذكرة الترفيع')]),
record('A22','نور الإنصاف في طبعته المبكرة','١٣٠٦هـ / ١٨٨٩م بحسب بطاقة الإسكندرية','education','catalog','2','مكتبة الإسكندرية؛ مكتبة أتاتورك التابعة لبلدية إسطنبول','DAF-Job:94127؛ فهرس عثمان أرغين للمطبوعات ص٢٤١، القيد ١٧٤٨','تحدد بطاقة الإسكندرية الطبعة وتاريخها، ويذكر تحقيق الكتاب تقريظ محمد نوري ولقبه مفتي أريحا.','صفحة التقريظ في الطبعة المصورة تحتاج إلى المقابلة لتعيين صيغته وتاريخه.','اطلب صفحة العنوان وصفحة التقريظ وما حولها. قارن ترتيب الأوراق والخاتمة واللقب واسم الأب بين النسخة والتحقيق.',[(BIB_ALEX,'بطاقة مكتبة الإسكندرية'),(NUR_1306,'عارض النسخة'),(ATATURK_NUR,'فهرس المطبوعات في مكتبة أتاتورك')],'S192 S130',['G04','G05'],[('family-mufti.html#mufti-nuri','ذكر لقب مفتي أريحا'),('witnesses.html#W30','مقارنة الألقاب والرتبة')]),
record('A23','وقفا زاوية أبي درجين في حلب','٩٥٣ و٩٨٩هـ','waqf','text','2','سجلات محكمة حلب الشرعية؛ يُعيّن الحافظ الحالي عند الاستعلام','يحيى بن موسى الأريحاوي ٩٥٣هـ؛ موسى بن يحيى الأريحاوي ٩٨٩هـ','عيّن الغزي اسمي الواقفَين والسنتين في الوصف العمراني وفهرس الوقفيات. وتربط ترجمة الطباخ يحيى بأبيه وبابنه.','المتاح وصفٌ وفهرس منشوران؛ رقم كل حجة وورقتها ونص حدودها يحتاج إلى الأصل.','اطلب فهرس حجج محكمة حلب للسنتين وابحث بصيغ «الريحاوي» و«الأريحاوي» و«أبي درجين» و«باب قنسرين». قابل أسماء الواقفين والشروط والعقارات الموقوفة.',[(GHAZZI_ZAWIYA,'وصف زاوية أبي درجين'),(GHAZZI_AWQAF,'مدخلا فهرس الوقفيات'),(TABBAKH_5+'352','صلة يحيى وموسى في التراجم')],'S211 S209',['G04','G06'],[('witnesses.html#W32','مقابلة التراجم والوقف'),('late-ottoman.html#R32','بطاقة التراجم')]),
record('A24','سجل محكمة حلب ٦ · كفالة في كفرلاتا وبستان في أريحا','أواخر القرن السادس عشر','court','text','2','مجموعة سجلات حلب؛ الحافظ الحالي ورقم الحفظ يحتاجان إلى تأكيد','سجل ٦؛ ص١٠١ وثيقة ٤٧٨، وص١٠٦ وثيقة ٥٠٢؛ الرسالة ٤٠٥٤٩٠','تذكر ترجمة تابان قيد كفالة في قرية Kefer Late التابعة لأريحا، وخلافًا في إيراد بستان Umra في قضائها.','تحتاج رسم الأسماء وحقوق البستان وتاريخ الوثيقة ٥٠٢ إلى المقابلة بالأصل. الأرقام كما يعرضها المترجم.','اطلب من حافظ مجموعة سجلات حلب صورة ص١٠١ و١٠٦ والصفحات الملاصقة، مع غلاف السجل وترقيمه الحالي. قابل صيغ القرية والبستان والأسماء والتواريخ.',[(TABAN,'بطاقة الرسالة ٤٠٥٤٩٠'),(REGISTER_TEXT,'الترجمة المنشورة'),(NDL,'بطاقة دليل مجموعة السجلات')],'S229 S14',['G03','G04','G06','G14','G15'],[('archives.html#halep-sicil6','بطاقة سجل حلب ٦'),('late-ottoman.html#R35','الكفالة'),('late-ottoman.html#R36','البستان')]),
record('A25','ملف عزيز عزت أفندي ووكالة مديرية أريحا','١٣١٥ رومي / ١٨٩٩م، تاريخ المراسلات','petition','text','2','الأرشيف العثماني، إسطنبول','DH.SAİDd 81/199؛ جواب حلب رقم ٧٦٧ في ١٧ تشرين الثاني ١٣١٥ رومي','يعيّن ص٣٠٠ من نشر جان باز اسم الموظف ورقم ملفه. وينقل ص٣٠٢ جواب ولاية حلب الذي يثبت وكالةً لشهرين في مديرية ناحية أريحا.','تواريخ الوكالة وصورة سجل الأحوال والمرفقات تحتاج إلى الأصل.','اطلب صورة DH.SAİDd 81/199 مع كامل صفحات الترجمة وهوامشها. وابحث عن جواب ولاية حلب رقم ٧٦٧ ومكاتبة ٢٢ آذار ١٣١٥ رومي لتعيين تاريخَي بدء الوكالة وانتهائها.',[(BOA,'فهرس الأرشيف العثماني'),(CANBAZ_RECORD,'اسم الموظف ورقم ملفه'),(CANBAZ_ARIHA,'تفريغ المراسلات')],'S252',['G04','G06'],[('archives.html#said81-199','بطاقة ملف الأحوال'),('late-ottoman.html#R39','بطاقة الوكالة')]),
record('A26','دفتر أوقاف حلب ٥٥٦ · أوراق أريحا',REGISTER_PERIOD,'waqf','catalog','2','المديرية العامة للطابو والمساحة، أرشيف قيود قديمة',KKA_CODE+'؛ الرقم القديم 564/556','يذكر فهرس الحافظ ٣٧٦ ورقة وتاريخ ٩٩٢هـ، ويرجّح نشر تحرير ٣٩٧ تاريخ ٩٥٧هـ بمقابلة تحرير ٤٥٤.','قوبل الفهرس والنشر التحقيقي. أوراق الأصل وتاريخ النسخة وتوزيع إيراد الوقف تحتاج إلى معاينة.','اطلب صدر الدفتر وخاتمته وورقة ١٤٢أ لسَرْمين وريحا وأوراق ١٣ب–١٤أ للنواحي و١٤٥ب لجبل بني عليم، مع صور الأوراق الملاصقة وفهرس الدفتر.',[(KKA,'صف الدفتر ورمزه في فهرس الحافظ'),(TD397_TEXT+'#page=60','أساس التأريخ في نشر دفتر ٣٩٧')],'S258 S08 S135',['G07'],[('archives.html#tk-kka556','بطاقة الدفتر'),('witnesses.html#W48','مقابلة التأريخ')]),
record('A27','الجريدة الرسمية · قرار نقل مدير ناحية أريحا','٢٢ آب و٩ أيلول ١٩٣٧','petition','text','2','الجريدة الرسمية للجمهورية السورية؛ تعيّن المكتبة الحافظة للعدد','العدد ٣٤، ٩ أيلول ١٩٣٧، ص٧٤٣–٧٤٤؛ القرار ٣٨٦، البند ٣','يذكر النص المنشور نقل أبي الهدى الجندي من ناحية أريحا إلى ناحية رأس العين.','قوبل نص إعادة النشر في ص١٣٦. ما زالت صورة العدد وتاريخ تعيينه الأول في أريحا مطلوبة.','اطلب صورة ص٧٤٣–٧٤٤ مع رأس العدد، وابحث عن قرار تعيين الجندي قبل ٢٢ آب ١٩٣٧.',[(DECREE_386,'النص المنشور وإحالة العدد')],'S260',['G06','G15'],[('timeline.html#T199','بطاقة القرار')]),
record('A28','النسخة الموازية لتحرير ٣٩٧ · مفصّل حلب ٣','٩٤٣هـ / ١٥٣٦م','tahrir','catalog','1','المديرية العامة للطابو والمساحة، أرشيف قيود قديمة',KKA3_CODE+'؛ الرقم القديم 568/3','يقيد الفهرس مفصّل حلب في ٣٣٣ ورقة، ويذكر ٣٣ ورقة غير مرقّمة في البداية. مواضع القيد: '+TKGM_FOLIOS,'رقم الدفتر والمواضع من الفهرسين. صور الورقات ومطابقة نظام الترقيم مطلوبة.','اطلب ص٤٨٢–٤٨٤ من القيد المفهرس عند بداية جبل السماق ٢١٠ب؛ اطلب وجهَي الورقات المتصلة ونسخة الفهرس، وقابل صفحات تحرير ٣٩٧ ص٥٣٥–٥٣٧.',[(KKA3,'قيد الدفتر لدى الحافظ'),(SUMMARY_279,'فهرس المواضع في نشر دفتر ٣٩٧')],'S262 S04 S03',['G02','G03','G08'],[('archives.html#tk-kka3','بطاقة الدفتر'),('witnesses.html#W49','مقابلة المفصّل والإجمال')]),
record('A29','إجمالات ريحا · دفاتر ٤٢٢ و٢٧٩ و٢٨٠',SUMMARY_PERIOD,'tahrir','catalog','2','الأرشيف العثماني، إسطنبول',ABBREVIATED_LOCATORS,'تعيّن مقدمة نشر تحرير ٣٩٧ مواضع ريحا في الإجمالات الثلاثة. الإجمال ٤٢٢ موازٍ لتحرير ٣٩٧ ونسخته، والإجمالان ٢٧٩ و٢٨٠ مرتبطان بقسم خواص السلطان من مفصّل ٤٥٤.','التعيين من الفهرس. تحتاج مبالغ الإيراد ووحداته إلى مقابلة صور القيود.','اطلب الصفحات المذكورة والصفحات المجاورة وحدد هل السطر للبلدة أم للناحية، وأثبت الفئة والوحدة والمبلغ.',[(SUMMARY_422,'فهرس ٤٢٢ و٢٨٠'),(SUMMARY_279,'فهرس ٢٧٩')],'S04 S262',['G03','G08'],[('archives.html#td422','بطاقة ٤٢٢'),('archives.html#td279','بطاقة ٢٧٩'),('archives.html#td280','بطاقة ٢٨٠')]),
]
add_access_cards(records)
records.append(record(
    'A32', 'الجريدة الرسمية · مدرسة إناث أريحا', '١٩٣٧م', 'education', 'catalog', '2',
    'الأرشيف العسكري الفرنسي (Service historique de la Défense)',
    GAZETTE_FILE + '؛ الجريدة الرسمية للجمهورية السورية، العدد ٤، ص٦٠–٦٢',
    'يفهرس الحافظ ملفًا للجريدة من ١ كانون الثاني إلى ٢٤ حزيران ١٩٣٧. وتسمي صفحة إعادة النشر مقبولة حلبي في سطر أريحا المخصص للإناث.',
    'يصف الفهرس نطاق الملف دون قائمة مفردة بأعداده، وصورة العدد ٤ مطلوبة.',
    'اطلب التحقق من وجود العدد ٤ وصورة الغلاف وصفحات ٦٠–٦٢ مع رأس القرار الملحق بها، ورقمه وتاريخه.',
    [(GAZETTE_CATALOG, 'فهرس الأرشيف العسكري الفرنسي، ص٣٨'), (SCHOOL, 'جدول الأسماء في إعادة النشر')],
    'S309 S307', ['G15'], [('evidence.html#D72', 'شاهد مدرسة الإناث'), ('timeline.html#T243', 'بطاقة ١٩٣٧')],
))
records.append(record(
    'A33', 'دفتر أحكام حلب ١ · عريضة أهالي أريحا', COURT_PERIOD, 'court', 'text', '2',
    'الأرشيف العثماني، إسطنبول', COURT_CODE + '، ص١٨٠',
    'ينقل نظيف جيقاي فقرة من العريضة وفيها اسم محمد زيتون أوغلو. يعيّن دليل الأرشيف نطاق الدفتر.',
    'تاريخ الحكم ومنطوقه الكامل قيد البحث.',
    'اطلب صورة ص١٨٠ وما يجاورها مع رأس الحكم وخاتمته وأي هامش يثبت تاريخ النظر أو نتيجته.',
    [(COURT+'#page=13','المقتطف المنشور'),(GUIDE,'فهرس دفاتر الأحكام'),(BOA,'طلب صورة الصفحة')],
    'S313 S153', ['G04','G06'], [('archives.html#halep-ahkam-1','بطاقة الدفتر'),('late-ottoman.html#R50','بطاقة العريضة')],
))
records.extend([
    record(
        "A34", "خرائط إدلب ومعرة النعمان وعين لاروز", "١٩٤٣–١٩٤٥م، أوراق المقارنة", "map", "catalog", "2",
        "مكتبة كلية الآداب في جامعة طوكيو، ومعهد الاقتصادات النامية في اليابان",
        "NI 37 XIX 4c (35-D-8)؛ NI 37 XIX 4a (35-C-8)؛ JETRO 5-011-AM-1",
        "تفهرس المكتبة ورقتَي إدلب لعام ١٩٤٤ ومعرة النعمان لعام ١٩٤٥. وتظهر صيغة عين لاروز في لوحة اللاذقية–حماة المتاحة لعام ١٩٤٣.",
        "معاينة الورقتين الأدق وخريطة ١٩٣٤ التي ذكرها ديشان قيد البحث.",
        "اطلب صور الورقتين كاملتين مع مفتاح الرموز ودليل الأوراق المجاورة. قابل رسم عين لاروز والبارة والطرق بلوحة ١٩٤٣، واطلب من الحافظ بيان طبعات المسح السابقة.",
        [(MAP_IDLIB,"بطاقة ورقة إدلب"),(MAP_MAARRET,"بطاقة ورقة معرة النعمان"),
         (MAP_INDEX,"فهرس أوراق السلسلة"),(HAMA_MAP,"لوحة اللاذقية–حماة ١٩٤٣")],
        "S331 S332 S325", ["G15"], [("evidence.html#D85","موضع الاسم على لوحة ١٩٤٣"),
                                    ("witnesses.html#W56","مقابلة الخريطة بالنص")],
    ),
    record(
        "A35", "قرارا انتقال مديرَي أريحا في ١٩٠٨ و١٩١٧", "١٩٠٨ و١٩١٧م", "petition", "text", "2",
        "الأرشيف العثماني في إسطنبول، وفق إحالات أيدن إفه",
        "BOA DH.MKT 1297/31؛ BOA İ.DUİT 45/108",
        "تعيّن رقم ملف تبادل الوظيفة بين المديرين في ١٩٠٨، ورقم ملف انتقال نافع أفندي من أريحا في ١٩١٧.",
        "مضمون القرارين مستفاد من الدراسة. تاريخ المباشرة وبيانات كل مدير تحتاج إلى صور الأصول.",
        "اطلب صورة القرارين وأي معاملة مرفقة عن مباشرة الوظيفة. ابحث عن دفتر أحوال يميز الرجلين المسمَّيَين إبراهيم أدهم.",
        [(EFE+"#page=19","الدراسة وحواشي الأرشيف"),(BOA,"طلب صور القرارين")],
        "S333 S334", ["G06"], [("late-ottoman.html#R55","تبادل المديرين"),
                              ("late-ottoman.html#R56","انتقال نافع أفندي")],
    ),
])
yearbook_access = next(entry for entry in records if entry["id"] == "A10")
yearbook_access["known"] += " " + DEPUTY
yearbook_access["links"].append((SAL1299_IDLIB, "١٢٩٩هـ · نائب قضاء إدلب"))
yearbook_access["refs"] += " S383"
yearbook_access["related"].append(("late-ottoman.html#R62", "قيد النائب من صورة سالنامة ١٢٩٩هـ"))
yearbook_access["known"] += " قُرئ اسم مدير أريحا في ١٣٠٢هـ وقيد إفتاء إدلب في ١٣٠٥هـ. وفي ذيل قيد ١٣٠٥هـ ظهر الرسم المرجّح «حسن تحسين أفندي» في خانة المدير، وورد مختار أفندي مديرًا في ١٣٠٦هـ."
yearbook_access["known"] += " وسُمّي يحيى أفندي مديرًا لريحا في ص٦٩ من سالنامة ١٣٠٠هـ."
yearbook_access["refs"] += " S388 S389 S396 S401 S411"
yearbook_access["links"].extend([
    (SAL1300_IDLIB, "١٣٠٠هـ · مدير ريحا وقضاء إدلب"),
    (SAL1302_IDLIB, "١٣٠٢هـ · مدير أريحا"),
    (SAL1305_IDLIB, "١٣٠٥هـ · إفتاء إدلب"),
    (SAL1305_ARIHA, "١٣٠٥هـ · خانة مدير أريحا"),
    (SAL1306_ARIHA, "١٣٠٦هـ · مدير أريحا"),
])
yearbook_access["related"].append(("witnesses.html#W68", "قيد الإدارة والإفتاء في ١٣٠٢–١٣٠٦هـ"))
yearbook_access["known"] += " تثبت صفحة العنوان أن ذكر موسى فهمي أفندي في العدد ٢٧ سنة ١٣١٧هـ. تطابق صفحاته المقروءة في قسم إدلب الصفحات المقابلة في ملفين موسومين ١٣١٢ و١٣١٦هـ. ويرد عز الدين أفندي مديرًا في ١٣١٨ و١٣٢٠هـ، وحسن حسني أفندي في ١٣٢١هـ."
yearbook_access["known"] += " يستمر ذكر حسن حسني أفندي في ١٣٢٢ و١٣٢٣هـ، ويظهر إبراهيم أدهم أفندي في ١٣٢٤هـ. وتبيّن جداول مجلس إدلب في الأعداد الثلاثة قيدي النيابة والإفتاء لمحمد نوري أفندي."
yearbook_access["links"].extend([
    (SAL1317 + "#page=1", "١٣١٧هـ · صفحة العنوان"),
    (SAL1317 + "#page=245", "١٣١٧هـ · قيد الناحية"),
    (SAL1318 + "#page=270", "١٣١٨هـ · قيد الناحية"),
    (SAL1320 + "#page=289", "١٣٢٠هـ · قيد الناحية"),
    (SAL1321 + "#page=307", "١٣٢١هـ · قيد الناحية"),
    (SAL1321 + "#page=311", "١٣٢١هـ · فهرس المحلات"),
    (SAL1322 + "#page=291", "١٣٢٢هـ · مجلس قضاء إدلب"),
    (SAL1323 + "#page=313", "١٣٢٣هـ · مجلس قضاء إدلب"),
    (SAL1324 + "#page=288", "١٣٢٤هـ · مجلس قضاء إدلب"),
])
yearbook_access["related"].extend([
    ("witnesses.html#W54", "مقابلة صور العدد ٢٧"),
    ("late-ottoman.html#R54", "قيد الناحية في العدد ٢٨"),
    ("witnesses.html#W05", "مقابلة قوائم محلات أريحا"),
    ("witnesses.html#W58", "مقابلة وظائف الناحية والقضاء"),
])
yearbook_access["refs"] += " S314 S319 S320 S321 S338 S339 S347 S348 S349"
yearbook_access["gaps"].append("G05")
yearbook_access["statusDate"] = REVIEW_DATE
yearbook_access["refs"] += " S361"
yearbook_access["related"].append(("archive-access.html#A36", "العدد ٢٩ من المكتبة الوطنية التركية"))
records.append(record(
    "A36", "سالنامة حلب ١٣١٩هـ · العدد ٢٩", "١٣١٩هـ / ١٩٠١–١٩٠٢م",
    "yearbook", "catalog", "2", "المكتبة الوطنية التركية؛ مكتبة ريجنشتاين بجامعة شيكاغو",
    "1960 SA 135 · 3713؛ OFC252",
    YEARBOOK_LOCATOR + " وتفهرس جامعة شيكاغو العدد ٢٩ على خمس بطاقات ميكروفيش تحت OFC252، والعدد ٢٦ لسنة ١٣١٦هـ تحت OFC250.",
    "قُرئت بطاقتا الحفظ وفهرس الأعداد. يعرض الحافظ التركي شاشة تسجيل الدخول عند فتح الصور.",
    "اطلب الغلاف وفهرس إدلب وصفحات محكمتَي البداية والشرعية وملحقاتهما وقيد مدير ناحية أريحا ووصف القصبة.",
    [(YEARBOOK_29, "بطاقة العدد ٢٩"), (YEARBOOK_29_NOTE, "تعيين سنة النشرة في فهرس الأعداد"),
     (SAL1319_CHICAGO, "فهرس ميكروفيش جامعة شيكاغو OFC252 وOFC250")],
    "S361 S321 S338 S1013 S1015", ["G04", "G05", "G06", "G15"],
    [("timeline.html#T289", "قيد الوصول"), ("archive-access.html#A10", "أعداد إسام المقابلة"),
     ("witnesses.html#W318", "وظائف المحكمة في الأعداد الأقدم")],
))
records[-1]["statusDate"] = REVIEW_DATE

records.append(record(
    "A37", TALAT_TITLE, "تاريخ النسخة قيد التحقيق", "education", "lead", "2",
    "دار الكتب المصرية، مجموعة أحمد طلعت بحسب الإحالة", TALAT_CODE + " · الورقة ٧/ب",
    TALAT, "المتاح إحالة منشورة ووصف عام للمجموعة. صورة الورقة والبطاقة المفردة قيد الوصول.",
    "طابق رقم الحفظ ببطاقة المخطوط. اطلب أول النسخة وآخرها والورقة ٧/ب لتدقيق اسم المؤلف والعنوان والتاريخ.",
    [(TALAT_POST, "الإحالة إلى الورقة ٧/ب"), (TALAT_HOLDER, "وصف مجموعات المخطوطات لدى دار الكتب")],
    "S432 S130", ["G05"], [("witnesses.html#W30", "شواهد محمد نوري"), ("archive-access.html#A22", "طبعة نور الإنصاف")],
))
records[-1]["statusDate"] = REVIEW_DATE
next(entry for entry in records if entry["id"] == "A22")["related"].append(
    ("archive-access.html#A37", "إحالة تعطير النادي إلى مجموعة طلعت"),
)
records.append(record(
    "A38", "الورقة المنقولة لمقابلة خريطة دروموند", "القرن ١٨م، زمن اللوحة المقابلة",
    "map", "catalog", "2", "مصلحة التاريخ الدفاعي الفرنسية، مكتبة فانسن", FRENCH_MAP_CODE,
    MAP_CATALOG, "الورقة غير مؤرخة في الفهرس. يشير دليل المجموعة إلى إتاحة النسخ الرقمية في فانسن.",
    f"اطلب مشاهدة الورقة «{FRENCH_MAP_TITLE}» برقمها. قارن عنوانها واتجاه الشمال ورسم المسلكين من ريحا إلى البارة.",
    [(FRENCH_MAP_CATALOG, "فهرس المجموعة ٦٠، القيد ٧٦"), (FRENCH_MAP_ACCESS, "طريقة معاينة خرائط فانسن")],
    "S440 S439 S32", ["G15"], [("evidence.html#D01", "لوحة دروموند المنشورة"), ("witnesses.html#W11", "مقارنة الطرق")],
))
records[-1]["statusDate"] = REVIEW_DATE
records.append(record(
    "A39", "مراسلات تعيين مديرَي أريحا في سنة ١٨٦٠", DIRECTORS_PERIOD, "petition", "text", "2",
    "الأرشيف العثماني، إسطنبول، بحسب إحالات أوركمز وإفه", APPOINTMENT_CODES,
    "تسمّي الدراستان سعد الله بك وسعد الدين أفندي وتعيّنان إحالات الانتقال بين المديريات ومراسلة الوكالة.",
    "ترد أوصاف الوثائق في الدراستين. صور الأصول وتاريخ المباشرة وصفة كل تكليف بحاجة إلى مقابلة.",
    "قابل إرادة 431/18989 بمراسلات 757/48 و120/77 وما يجاورها، وميّز تاريخ التوصية من تاريخ نفاذ التكليف.",
    [(URKMEZ + "#page=64", "إحالات أوركمز، ص٣٩"), (EFE_PAGE, "إحالات إفه، ص٨٠")],
    "S460 S461 S39", ["G06"],
    [("late-ottoman.html#R69", "مديرا أريحا سنة ١٨٦٠"), ("witnesses.html#W21", "عريضة سنة ١٨٦٧")],
))
records[-1]["statusDate"] = REVIEW_DATE
nufus_summary = next(entry for entry in records if entry["id"] == "A02")
nufus_summary.update(title="مجمل نفوس حلب ٣٧٢٧", period="١٢٦٥هـ / ١٨٤٩م", statusDate=REVIEW_DATE)
nufus_summary["known"] += " " + REGISTER_SUMMARY
nufus_summary["links"].extend([(KURT_CATALOG, "بطاقة دراسة يلماز قورت"), (KURT_PAGE, "إحالة ص٢٢١ إلى المجمل")])
nufus_summary["related"].extend([("archive-access.html#A01", "طلب دفتر ٣٧٢٤"), ("archives.html#nfs3727", "سجل المجمل")])
nufus_summary["refs"] += " S447"
records.append(record(
    "A40", "عوارض ولاية حلب سنة ١٨١١ · قضاء أريحا", "١٢٢٦هـ / ١٨١١م", "tahrir", "catalog", "2",
    "الأرشيف العثماني، إسطنبول، بحسب الإحالة المنشورة", AVARIZ_NUMBER + "؛ " + AVARIZ_PAGES,
    AVARIZ_FINDING,
    "قوبل جدول الدراسة بالإحالة المالية. صورة الصفحات وموضع سطر أريحا فيها قيد البحث.",
    "اطلب صدر الدفتر وص١٤٥–١٤٧ مع عناوين الأعمدة، وعيّن صف أريحا ووحدة القيد قبل مقارنة أعداد العوارض.",
    [(BOA, "فهرس الأرشيف العثماني"), (METU_PAGE, "صف أريحا في الجدول المنقول"),
     (BAYRAKTAR + "#page=7", "الإحالة المالية وتفسير خانة العوارض")],
    "S491 S492", ["G06", "G14", "G15"],
    [("archives.html#mad2985", "بطاقة دفتر ٢٩٨٥"), ("witnesses.html#W81", "مقارنة دفتر العوارض ووصف ريحا")],
))
records[-1]["statusDate"] = REVIEW_DATE
records.append(record(
    "A41", "تيمارات حلب في فهرس ١٢٠٨هـ · مسار البحث عن أريحا", "١٧٩٣–١٧٩٤م، تاريخ الدفتر", "tahrir", "catalog", "2",
    "الأرشيف العثماني، إسطنبول، وفق دليل الأرشيف", TIMAR_CODE,
    GUIDE_FINDING,
    "يثبت العنوان نطاق حلب إجمالًا، ويستلزم تعيين قيد أريحا فحص صفحات الدفتر.",
    "اطلب معرّف الفهرس الحالي وصور العنوان والفهرس الداخلي. وافحص نص الحاشية ٣١٤ لتحديد أصل خبر سنة ١٧٩٢.",
    [(BOA, "فهرس الأرشيف العثماني"), (TIMAR_GUIDE, "سطر الدفتر ٦١٦ في الدليل، الملف ص١٦٠"),
     (TIMAR_THESIS, "رسالة العبدالله · إحالة خبر ١٧٩٢")],
    "S500 S499", ["G06"],
    [("archives.html#halep-timar-616", "بطاقة التيمارات المفهرسة"), ("witnesses.html#W84", "المقارنة بين الإحالتين")],
))
records[-1]["statusDate"] = REVIEW_DATE
records.append(record(
    "A42", "أحكام حلب ٥ وسجل الأوامر ١٠ · التفريغات المفهرسة", "١٧٧١–١٧٩٧م، نطاقا السجلين", "court", "catalog", "2",
    "الأرشيف العثماني وفهرس رسائل جامعة كلس", AHKAM5 + "؛ رسالتا ٢٩٧٩٤٧ و٨٧٣٤٤٧",
    KARASU_FINDING,
    "تحدد البطاقتان أعمال التفريغ ونطاقاتها. تعيين أحكام أريحا يحتاج إلى فحص النصوص.",
    "افحص ص١–٩٩ من تفريغ أحكام حلب ٥ وفهرس سجل الأوامر ١٠. تابع بقية صفحات الدفتر ٥ إذا وقع القيد خارج نطاق التفريغ.",
    [(KARASU, "أحكام حلب ٥ · فهرس التفريغ"), (YUNSU, "سجل أوامر حلب ١٠ · فهرس التفريغ"),
     (AKTURK + "#page=3", "وصف السلسلة ودراسة أحكام حلب ٩")],
    "S506 S507 S511", ["G06"],
    [("archives.html#halep-ahkam-5", "بطاقة الدفتر"), ("witnesses.html#W86", "نطاق كل تفريغ ودراسة")],
))
records[-1]["statusDate"] = REVIEW_DATE
records.append(record(
    "A43", "دليل التقسيمات الإدارية السورية لسنة ١٩٦٨", "١٩٦٨م، تاريخ النشر", "yearbook", "catalog", "2",
    "مكتبة تويو بونكو وفهرس المكتبات الجامعية اليابانية", "A-G-228؛ BA72302235",
    CATALOGUE,
    "قُرئت بطاقتا النسخة المطبوعة. تحديد تبعية القرى يحتاج إلى صور صفحات إدلب.",
    "استعلم عن فهرس الأجزاء وصفحات أريحا وإحسم ومحمبل ومركز إدلب، مع صور رأس الجدول والصفحات المجاورة.",
    [(TOYO, "تويو بونكو · رقم الحفظ"), (CINII, "CiNii · بطاقة الطبعة وحامل النسخة")],
    "S527 S508 S518", ["G15"],
    [("map.html#ariha-1952-2004", "مقابلة دليل ١٩٥٢ وتعداد ٢٠٠٤"),
     ("witnesses.html#W92", "تعداد ١٩٧٠ المنشور")],
))
records[-1]["statusDate"] = REVIEW_DATE
records.append(record(
    "A44", "تعداد سكان محافظة إدلب لعام ١٩٦٠", "١٩٦٠م، سنة التعداد", "population", "catalog", "2",
    "فهرس International Population Census Publications، ومجموعة الميكروفيلم في مكتبة ستوكس ببرنستون",
    "المجلد ١٠؛ البند 1960.7؛ البكرة ١؛ ٢٨١ صفحة",
    "تسمي بطاقة الطبعة إدلب في المجلد العاشر. ويحدد فهرس الميكروفيلم رقم البند وحجم المجلد والبكرة.",
    "أرقام السكان وتبعية القرى في أريحا تحتاج إلى صور الجداول الأصلية.",
    "اعثر على الجزء العاشر في الطبعة أو على البند 1960.7 في البكرة السورية الأولى. افحص الفهرس ثم صفحات أريحا وإحسم ومحمبل وعناوين وحدات العد.",
    [(CENSUS_INDEX, "فهرس الميكروفيلم · ص٣٢٥"), (CENSUS_PRINT, "بطاقة الطبعة · المجلد العاشر"),
     (CENSUS_LIBRARY, "مكتبة برنستون · سبل الوصول للمجموعة")],
    "S555 S525 S527", ["G15"], [("witnesses.html#W92", "الجداول المقروءة لتعداد ١٩٧٠")],
))
records[-1]["statusDate"] = REVIEW_DATE
records.append(record(
    "A45", "جداول قضاء إدلب في مذكرات سعيد باشا الإغينلي", "١٨٨٠م، تاريخ المذكرات", "population", "catalog", "2",
    "مكتبة المجمع التاريخي التركي، أنقرة", "A.IX/5649؛ المجلد الثالث؛ ISBN 9789751753670",
    "يضم قسم التقسيمات الوضع القائم ص٣٦–٣٨ وصف أريحا وإحسم في جدول التقسيم المزمع ص٤٣.",
    "عناوين الأعمدة والأرقام تحتاج إلى صورة مطبوعة واضحة، وكذلك العلاقة بمذكرة الخريطة رقم ٣٥ المذكورة في وثيقة ١٨٨١.",
    "قابل ص٣٦–٣٨ وص٤٣ والصفحتين الملاصقتين بالمجلد الثالث. تتبّع خريطة ولاية حلب من إحالة وثيقة A.VKN. 2/18 إلى المذكرة ٣٥.",
    [(MEMOIR_CATALOG, "بطاقة مكتبة المجمع التاريخي التركي"), (CEVDET_LETTER, "إحالة خريطة الولاية في تقرير ١٨٨١")],
    "S553 S554 S546 S557", ["G04", "G06", "G15"], [("late-ottoman.html#R72", "بطاقة التقسيمين")],
))
records[-1]["statusDate"] = REVIEW_DATE

records.append(record(
    "A46", "قيود القرى والمزارع في فهارس تحرير حلب وصوره", "١٥٣٠–١٥٥٦م، نطاق فهرس المواضع",
    "tahrir", "catalog", "2", "الأرشيف العثماني، إسطنبول",
    "TD 1040 ص٨٤٥ و٨٦٢ و٨٦٦ و٩٠١–٩٠٢ و٩٧٠؛ TD 93 ص٥٦٥؛ TD 397 ص١٣٥ و٥٤٤ و٥٧٦ و٥٧٨ و٦٠٦ و٧١٨–٧١٩ و٧٢٩",
    REGISTER_FINDING + " قوبلت صور ص١٣٥ لكفرلاتا في مطَخ وص٥٤٤ لقيدَي Kefr-Zibv[a] وKefr-Enced وص٦٠٦ لتل مروان وص٧١٨–٧١٩ لقرية أقميناس وص٧٢٩ لمزرعتي البريج وتل اللوف بالتفريغ الرسمي.",
    "مطابقة تل مروان بقيد سرمين وتعيين بقية إحالات TD 1040 يحتاجان إلى صور صفحات الدفتر.",
    "اطلب صور TD 1040 ص٨٤٥ و٨٦٢ و٨٦٦ و٩٠١–٩٠٢ و٩٧٠ مع عناوين النواحي، وTD 93 ص٥٦٥. "
    "قابل ص٩٠١–٩٠٢ بقيدَي جبل السماق في TD 397 ص٥٤٤، وص٩٧٠ بقيد تل مروان في ص٦٠٦ وتل اللوف في ص٧٢٩. وراجع رسم كفر أنجد في ص٥٦٥.",
    [(KAFR_LATA_INDEX, "مواضع باسم كفرلاتا · ص٨٣٩"), *INDEX_1040,
     (MATAH_PHOTO, "صورة أصل كفرلاتا في مطَخ"), (TELMARWAN_PHOTO, "صورة أصل تل مروان في الروج"),
     (ZIBA_ORIGINAL, "صورة أصل قيدَي جبل السماق"), (ZIBA_TEXT, "التفريغ الرسمي والحاشيتان ١٠٠٣ و١٠٠٤"),
     (ENCED_INDEX, "فهرس كفر أنجد، ص٨٣٧"), (FARMS, "صورة ص٧٢٩ للبريج وتل اللوف"),
     (FARMS_TEXT, "تفريغ ص٧٢٩، قيد البريج"), (QMINAS_REGISTER, "صورة قيد قرية أقميناس"),
     (QMINAS_TRANSCRIPT, "تفريغ أقميناس والحصص")],
    "S563 S359 S360 S04 S569 S570 S575 S580 S587 S594", ["G02", "G03", "G15"],
    [("witnesses.html#W102", "تمييز القيود المتشابهة"), ("witnesses.html#W105", "مقابلة كفر زيبا"),
     ("witnesses.html#W107", "مقابلة كفر نجد"), ("witnesses.html#W110", "مقابلة قيدَي البريج وتل اللوف"),
     ("archive-access.html#A02", "طلب صفحات أريحا")],
))
records[-1]["statusDate"] = REVIEW_DATE
records.append(record(
    "A47", "تقرير مسح التلال السكنية حول المسطومة", "١٩٩٣م، تاريخ المسح؛ ٢٠٠٩م، نشر التقرير",
    "archaeology", "catalog", "2", "فهرس CiNii ومكتبات يابانية منها جامعة دوشيشا ومعهد طوكيو لأبحاث الممتلكات الثقافية",
    "NCID BB01359455؛ ISBN 9784906127030؛ نسخة معهد طوكيو 4001004060؛ فصل تسونيكي، ص١٣–٥٢",
    "يصف مارتن فيبر مسح ٢٢ تلًا ضمن ١٥ كم من المسطومة، ويذكر أن تقريره يضم قياسات وخرائط للمواقع.",
    "الكتاب مثبت في الفهرس. بطاقة تل كفر نجد ومخططه وفهرس فخاره في التقرير قيد التحقق.",
    "راجع فصل Tell-type settlements around Tell Mastuma (ص١٣–٥٢) وحدد جدول المواقع وصفحة تل كفر نجد. "
    "قابل الخريطة وصور اللقى بموضع رمز التل في الشكل ١٠ لنيشياما.",
    [(MASTUMA_BOOK, "بطاقة الكتاب والمكتبات الحافظة"), (WEBER, "بطاقة أطروحة بيركلي"),
     (WEBER_TEXT, "النص المتاح، ص٨٣")],
    "S578 S573", ["G15"], [("witnesses.html#W106", "مقارنة خرائط تل كفر نجد")],
))
records[-1]["statusDate"] = REVIEW_DATE
records.append(record(
    "A48", "حجة وقف قانباي قرا الرماح ومدرسته", "٩٠٨ و٩١٠ و٩٢٠هـ بحسب الشواهد",
    "waqf", "catalog", "1", "وزارة الأوقاف المصرية في القاهرة، بحسب إحالة دايسوكي إيغاراشي",
    "وزارة الأوقاف، قديم ١٠١٩؛ فهرست أمين ص٢٤٢، المدخل ٦٤١؛ وملاحق رسالة سامي أحمد عبد الحليم",
    WAQF + " " + QANIBAY_CATALOGUE + " " + QANIBAY_THESIS,
    "موضع الإحالة موثّق في الدراسة. تحتاج تسمية أعيان الشام ومصارف كل حصة إلى صور صفحات الحجة.",
    "اطلب وثيقة ١٠١٩ قديم وملاحق رسالة آثار الأمير قاني قرا الرماح بالقاهرة لسنة ١٩٧٥. عيّن أعيان الشام وشروط الإيراد، وقابل أسماء القرى وحصصها بقيود أقميناس وكفر أنجد وفقرو.",
    [(AMIN_641, "صورة قيد ٦٤١ وحاشيته"), (THESIS, "عنوان الرسالة في ثبت الدراسات"),
     (IGARASHI_NEW, "تاريخ الوقف في دراسة إيغاراشي لسنة ٢٠٢٦"),
     (WAQF_DEED_REF, "إحالة قديم ١٠١٩"), (WAQF_SYRIA, "وصف الحصة السورية في الدراسة"),
     (WAQF_PLAN, "مسقط المدرسة وفهرس الرسم SL.1987.03.135"),
     (QMINAS_REGISTER, "حصة المدرسة في قيد أقميناس"), (FAKRU_ORIGINAL, "قيد وقف فقرو")],
    "S599 S594 S600 S580 S694 S695 S696", ["G07"], [("witnesses.html#W117", "مقارنة الحجة والتحرير"),
    ("witnesses.html#W143", "تواريخ الحجة في الفهرس والدراسات")],
))
records[-1]["statusDate"] = REVIEW_DATE

records.append(record(
    "A49", "مخطوط مراسلات الأديرة السريانية", "القرن السادس، تاريخ المراسلات",
    "manuscript", "catalog", "2", "المكتبة البريطانية، لندن؛ تفريغ فهرس رايت في مشروع BL Syriac",
    "Add MS 14602؛ Wright DCCLIV؛ البنود الرقمية ٢٦ و٣٠ و٣٢ و٣٦؛ البندان المطبوعان ٢٩ و٣١ للاتفاقين؛ "
    "بدايات ٥٩ظ و٦٤ظ و٦٦و و٧٠ظ",
    SYRIAC_NAMES + " " + SYRIAC_DATES,
    "موضع النصوص ثابت بالفهرس. صور الورقات وموضع كل توقيع في الأصل يحتاجان إلى مقابلة.",
    "قابل الورقات ابتداءً من ٥٩ظ و٦٤ظ و٦٦و و٧٠ظ بقوائم التوقيعات في فهرس رايت ونشر شابو. "
    "راجع قراءة تاريخ الاتفاق الثاني في الأصل.",
    [(BRITISH_LIBRARY, "بطاقة رقم الحفظ"), (SYRIAC_CATALOGUE, "تفريغ رايت وفهرسة البنود"),
     (WRIGHT_PAGE, "صورة فهرس رايت المطبوع"), (CHABOT_INDEX, "إحالة نشر الاتفاق الأول")],
    "S610 S603 S604 S591", ["G10", "G15"], [("witnesses.html#W119", "مقارنة التفريغ والتأريخ")],
))
records[-1]["statusDate"] = REVIEW_DATE

records.append(record(
    "A50", "الجريدة الرسمية · تصنيف طريق معرة النعمان وأريحا", "١٢ حزيران ١٩٤٧م، إحالة عدد النشر",
    "yearbook", "catalog", "2", "المكتبة الشرقية، طوكيو؛ مشروع الميكروفيلم العربي، شيكاغو",
    "BA77829898؛ A-NE-18 / 385561؛ مجلد أعداد ١٨–٣٧ لسنة ١٩٤٧",
    "يحيل نص القانون ٣٥٥ إلى العدد ٢٧. يقع هذا العدد ضمن نطاق المجلد في فهرس المكتبة الشرقية، "
    "ويغطي فهرس مشروع الميكروفيلم العربي سنة ١٩٤٧ مع استثناء الأعداد ١–٢٠.",
    "عُيّن نطاق الحفظ من الفهارس. صورة العدد وصفحة القانون قيد الوصول.",
    "اطلب العدد ٢٧ المؤرخ في ١٢ حزيران ١٩٤٧، وصفحة المادة السادسة مع ترويسة العدد؛ قابل اسم الطريق وطوله.",
    [(ROAD_GAZETTE, "بطاقة مجلد الأعداد"), (ROAD_MICROFILM, "فهرس الميكروفيلم"),
     (ROAD_LAW, "نص القانون المنشور")],
    "S622 S614", ["G15"], [("witnesses.html#W123", "مقابلة نص القانون ووصف الطريق")],
))
records[-1]["statusDate"] = REVIEW_DATE

records.append(record(
    "A51", "رسالة متسلّم حلب وفيها ذكر قضاء ريحا", "٨ تشرين الأول ١٨٢٩م، تاريخ الرسالة في الدراسة",
    "petition", "text", "2", "الأرشيف العثماني، إسطنبول",
    "BOA HAT 1232/48006-G؛ أيدن أفه، ص١٢٧ الحاشية ٤٦٧",
    "يضع التفريغُ ريحا مع الشغور وإدلب في آخر ص١٢٥، ويستمر النص حتى ص١٢٧، حيث عيّن الباحث رقم الحفظ.",
    "قُرئ المقتطف والحاشية في الدراسة. صورة الأصل مطلوبة لضبط تسمية القضاء والسياق الكامل.",
    "اطلب صورة HAT 1232/48006-G بوجهيها، وقابل قراءة ريحا وصفتها وتاريخ المراسلة.",
    [(BOA, "فهرس الأرشيف العثماني"), (EFE_RIHA, "ذكر ريحا في المقتطف"),
     (EFE_REFERENCE, "موضع رقم الحفظ في الحاشية ٤٦٧")],
    "S627 S491 S546", ["G04", "G06", "G15"], [("evidence.html#D173", "بطاقة المقتطف المنشور")],
))
records[-1]["statusDate"] = REVIEW_DATE

records.extend([
    record(
        "A52", "نسخة باريس من الإشارات للهروي · بئر كفر نجد", "٦٩٧هـ / ١٢٩٧–١٢٩٨م، تاريخ النسخ",
        "manuscript", "catalog", "2", "المكتبة الوطنية الفرنسية، قسم المخطوطات",
        "Arabe 5975؛ ٩٥ ورقة؛ Gallica btv1b10031268r",
        "تعيّن النسخة في بطاقة بيبلِسيما. يقع خبر كفر نجد في قسم زيارات حلب، ص١٧ من تحقيق علي عمر عن النسخة الظاهرية.",
        "الفهرس يعين النسخة وتاريخها. ورقة خبر كفر نجد في نسخة باريس قيد التعيين والمقابلة.",
        "حدد قسم زيارات حلب في الصور، وعيّن الورقة والسطر لمدخل كفر نجد وقابل اللفظ بطبعتي ١٩٥٣ و٢٠٠٢.",
        [(HARAWI_CATALOGUE, "بطاقة الحفظ والوصف"), (HARAWI_DIGITAL, "إحالة صور غاليكا"),
         (HARAWI_1953, "بيانات طبعة المعهد الفرنسي بدمشق"),
         (SCHEFER_PREFACE, "اسم الناسخ وتاريخ النسخ في مقدمة شِفِر"),
         (SCHEFER_CATALOGUE, "وصف ديرنبورغ لرقم الحفظ")],
        "S633 S561 S638", ["G10", "G15"], [("witnesses.html#W27", "مقابلة أوصاف بئر كفر نجد")],
    ),
    record(
        "A53", "دفتر المهمة المكتومة · ذكر ريحا والقلعة", "أوائل جمادى الأولى ١٢٠٨هـ",
        "petition", "text", "2", "الأرشيف العثماني، إسطنبول",
        "دفتر المهمة المكتومة ٢، ص٩، الحكم ٢٠؛ تفريغ هاجر يلماز ص٥٥–٥٦",
        "ينقل الحكم خبرًا عن إنشاء قلعة في موضع ريحا من إيالة حلب بحسب تفريغ الرسالة الجامعية.",
        "قُرئ التفريغ، وصورة صفحة الدفتر مطلوبة لمقابلة اسم الموضع والعبارة.",
        "اطلب صورة ص٩ من الدفتر، بما فيها صدر الحكم ٢٠ وخاتمته؛ قابل رسم ريحا وتاريخ الحكم.",
        [(BOA, "فهرس الأرشيف العثماني"), (MEKTUME_STUDY, "التفريغ العلني للرسالة"),
         (MEKTUME_AUTHOR, "بيانات الرسالة في سجل الباحثة")],
        "S634 S627", ["G06", "G15"], [("evidence.html#D176", "موضع ريحا في التفريغ")],
    ),
    record(
        "A54", "بلاغ وضع قانون إحداث محافظة إدلب موضع التنفيذ", "٥ نيسان ١٩٦١م، تاريخ البلاغ المنقول",
        "yearbook", "lead", "2", "مجموعات بلاغات رئاسة مجلس الوزراء؛ موضع حفظ أصل البلاغ قيد التعيين",
        "١٢/ب/٣٤/١٥، بحسب المرويات ص٢٩٣ حاشية ٣١٠",
        "تذكر ملاحظة خالد سلام البلاغ على أنه متعلق بتنفيذ قانون ٤٦٨ لسنة ١٩٥٧.",
        "الرقم والتاريخ من الرواية المنشورة. يُطلب أصل البلاغ لتأكيدهما وقراءة قائمة الوحدات.",
        "ابحث في بلاغات رئاسة مجلس الوزراء حول ٥ نيسان ١٩٦١؛ اطلب صورة البلاغ وأي جداول مرفقة، وقابلها بقانون ٤٦٨.",
        [(HANNA_P293, "صورة الحاشية التي تحيل إلى البلاغ")],
        "S635 S517 S601", ["G15"], [("witnesses.html#W126", "مقابلة قانون الإحداث وإحالة البلاغ")],
    ),
])
records.append(record(
    "A55", "دفتر أوامر حلب ٢٣ · حساب مقاطعة أريحا وكفر نجد", "أواخر جمادى الأولى ١٢٠٧هـ",
    "petition", "text", "2", "مركز الأبحاث الإسلامية İSAM، مجموعة سجلات أوامر حلب",
    "Halep Evâmir-i Sultâniye 23؛ المجموعة İKA ŞS-228؛ الوثيقتان ٧١ و٧٢، ص١٢٥–١٢٨ في التفريغ",
    "تفيد مقدمة رسالة تكين أن الدفتر طُلب من إسام على ميكروفيلم. يظهر حساب أريحا وكفر نجد في الوثيقة ٧٢.",
    "التفريغ متاح في عرض الرسالة. يحتاج توزيع مبالغ الحساب وقراءة القناطر إلى صورة الجدول.",
    "اطلب لقطة الوثيقتين ٧١ و٧٢ من ميكروفيلم دفتر أوامر حلب ٢٣، مع حواف الجدول وخاتمته وصفحة الفهرسة.",
    [(HALEP_LEDGER, "عرض الرسالة والتفريغ"), (HALEP_FONDS, "فهرس المجموعة في إسام")],
    "S639 S634", ["G06", "G10", "G15"],
    [("evidence.html#D180", "موضع قيد أريحا وكفر نجد"), ("witnesses.html#W127", "مقابلة الحساب وخبر القلعة")],
))
records.extend([
    record(
        "A56", "نسخة فيينا من الإشارات للهروي · موضع النص في المجموع",
        "القرن التاسع عشر، تقدير خط النسخة", "manuscript", "catalog", "2",
        "المكتبة الوطنية النمساوية، قسم المخطوطات",
        "Cod. Mixt. 946,2؛ البند ٢٤٠٥؛ من ٢٩ظ إلى ٦٤و مع الملحقات",
        "يحدد فهرس لوبنشتاين بداية النص عند ٢٩ظ وخاتمته عند ٦٢ظ. وترد بعده ملحقات مرتبطة بضريح المؤلف.",
        "قُرئت صفحتا الفهرس ١٩٨ و٢٧٣. ورقة كفر نجد في النسخة قيد التعيين.",
        "اطلب صور الأوراق الأولى من القسم، بدءًا من ٢٩ظ، حتى نهاية زيارات حلب وأعمالها؛ قابل رسم كفر نجد ولفظ البئر.",
        [(VIENNA_P198, "وصف نص الهروي في الفهرس"), (VIENNA_P273, "وصف المجموع وتأريخ خطه")],
        "S643 S633 S638 S561", ["G10"], [("witnesses.html#W27", "مقارنة أوصاف بئر كفر نجد")],
    ),
    record(
        "A57", "النشرة الرسمية للمفوضية العليا · أريحا في جدول ١٩٣٦",
        "١٥ كانون الثاني ١٩٣٦م، تاريخ نشر القرار", "yearbook", "original", "2",
        "المكتبة الرقمية الدبلوماسية الفرنسية",
        "bpt6k6471001t؛ القرار ٥ ص١٣ (f17)؛ الملحق الأول ص٣٢ (f36)",
        "في صف قضاء إدلب بمحافظة حلب وردت Eriha في عمود النواحي.",
        "قُرئت الصورتان وتطابق صف إدلب مع التفريغ العربي. ظهر اختلاف بين الجدولين في تبعية دركوش.",
        "راجع ص٣٢ لتوثيق التبعية، ثم اطلب جداول القرى أو سجل الحدود لتعيين امتداد الناحية في هذه الفترة.",
        [(BULLETIN_ORDER, "صورة صدر القرار"), (BULLETIN_TABLE, "صورة الملحق وصفّ إدلب")],
        "S645 S640 S44", ["G15"], [("witnesses.html#W128", "مقابلة الجداول الإدارية")],
    ),
])
records.extend([
    record(
        "A58", "مجلس المشايخ · عريضة شيخ زاوية في قضاء إدلب", "٢١ كانون الأول ١٩١٠م",
        "petition", "text", "1", "أرشيف المشيخة في إسطنبول؛ تفريغ إسام",
        "دفتر الوارد ١٧٦٧، القيد ٢٥٢، الاستدعاء ٦٤٨٨؛ مرجع صورة القيد IST_MFT_MSH_DFT02_1767_01_22.",
        "قُرئ في ص٣٤٢ من التفريغ طلب شيخ يدعى محمد نوري لإعادة مخصّص طعام لزاويته في قضاء إدلب.",
        "قيد الوارد يلخص العريضة. هوية صاحب الختم واسم الزاوية ونتيجة الطلب قيد التحقق.",
        "يُطلب أصل الاستدعاء المختوم وصورة قيده ونص المذكرة الهامشية ١٦٠ بتاريخ ٢٩ كانون الأول ١٣٢٦ رومي. ويُذكر في الطلب رقم القيد والتاريخ معًا، إذ يرد رقم ١٦٠ لقيد آخر مؤرخ في ٢٥ كانون الأول.",
        [(MECLIS_1767 + "#page=48", "صفحة تفريغ قيد محمد نوري"), (MECLIS_1767 + "#page=50", "القيد الآخر وتاريخ مذكرته"),
         (MECLIS_EDITION, "بيانات نشر مجلد إسام"),
         (FURQAN_ARIHA, "ص٨٣، صورة خبر الزاوية في الفرقان الدامغ")],
        "S650 S651 S189 S979", ["G05", "G06"],
        [("evidence.html#D189", "بطاقة قيد العريضة"), ("witnesses.html#W130", "مقابلة خبر زاوية أريحا")],
    ),
    record(
        "A59", "النفحات الهدائية لمحمد نوري · نسخة مكتبة أتاتورك", "١٣١٦هـ، سنة الطبعة الواردة في الإحالة",
        "education", "catalog", "2", "مكتبة أتاتورك، بلدية إسطنبول",
        "OE_Arp_0018 · 297.73 NUR · 1316 H.",
        "ورد هذا الرقم في حاشية يلدز ٢٥٤ وإيشيق ٨٠، في ترجمة مفتي إدلب محمد نوري.",
        "تحتاج صفحة العنوان وخاتمة الطبعة إلى المعاينة المباشرة.",
        "اطلب صفحة العنوان والخاتمة وص٢٠ من نسخة أتاتورك وصور الصفحات المناظرة من هارفارد 990028225990203941. أعاد رابط الصور ٤٠٣ عند الفحص.",
        [("https://unis.karabuk.edu.tr/app_files/2026/01/Yayin_Pdf_2079_049ccae1.pdf#page=14", "حاشية إيشيق ورقم النسخة"),
         (YILDIZ, "قائمة مؤلفات محمد نوري عند يلدز"),
         (NAFAHAT_HARVARD_RECORD, "سجل هارفارد لطبعة الإسكندرية"),
         (NAFAHAT_HARVARD_IMAGES, "رابط صور نسخة هارفارد كما في الفهرس"),
         (HARVARD_MARC, "بيانات MARC العامة")],
        "S652 S253 S189 S459 S813 S988", ["G05"], [("family-mufti.html#mufti-books", "قائمة المؤلفات"),
         ("family-mufti.html#mufti-nafahat-dates", "مقارنة تاريخ التأليف والطبعات")],
    ),
])
for access_record in records[-8:]:
    access_record["statusDate"] = REVIEW_DATE

furqan_access = record(
    "A60", "الفرقان الدامغ لأبي الهدى الصيادي · صورة النسخة ٦٠٨", "١٩٠٦م، سنة طبعة الهلال",
    "education", "original", "1", "مكتبة أتاتورك، بلدية إسطنبول، مجموعة عثمان أرغين",
    "النسخة ٦٠٨؛ مدخل الفهرس ١١٨٧، ص١٦٤ (الملف ص١٩٠)؛ نص أريحا ص٨٣ (صورة ٤٦).",
    "يصف الفهرس نسختين لطبعة الهلال بمصر سنة ١٩٠٦. تحمل صورة النسخة المعاينة رقم ٦٠٨ على العنوان والغلاف.",
    "قُرئ نص عمارة زاوية أريحا ووقفها على محمد نوري في ص٨٣. تاريخ الوقف وشروطه ومطابقة عريضة ١٩١٠ تحتاج إلى الأصلين.",
    "اطلب حجة وقف زاوية أريحا، وأصل الاستدعاء ٦٤٨٨ وإحالته ١٦٠. وقابل اسم الشيخ وحدود العقار والمخصّصات في الوثيقتين.",
    [(FURQAN_COVER, "صفحة العنوان ووسم النسخة"), (FURQAN_ARIHA, "ص٨٣، نص زاوية أريحا والمعرة"),
     (FURQAN_ISTANBUL, "مدخل النسختين في الفهرس"), (FURQAN_EXCERPT, "المقتطف المنشور")],
    "S979 S700 S651 S650", ["G05", "G06"],
    [("evidence.html#D372", "بطاقة الصورة والصفحة"), ("family-mufti.html#mufti-lodge", "الزاوية في ملف الأسرة")],
)
furqan_access["statusDate"] = REVIEW_DATE
records.append(furqan_access)
petition_access = next(entry for entry in records if entry["id"] == "A58")
petition_access["related"].append(("archive-access.html#A60", "صورة نص الزاوية في الفرقان الدامغ"))

avariz_access = next(entry for entry in records if entry["id"] == "A17")
avariz_access["known"] += " ويغطي قيد قضاء أريحا في الفهرس ص٣٠٤–٣٤٧."
avariz_access["request"] += " وللريف اطلب عناوين الأقسام ومواضع القرى بعد ص٣١١ حتى ص٣٤٧."
avariz_access["known"] += " توثّق دراسة غوندوز أنواع الحقول والحواشي في قسم أنطاكية من الدفتر نفسه."
avariz_access["links"].append((GUNDUZ, "دراسة قسم أنطاكية من دفتر ٦٧٨"))
avariz_access["related"].append(("witnesses.html#W148", "حقول الأسماء في التحرير والعوارض"))
avariz_access["refs"] += " S707"
avariz_access["statusDate"] = REVIEW_DATE

waqf_access = next(entry for entry in records if entry["id"] == "A26")
waqf_access["known"] += " وتحيل حاشية ١٠٢٥ من تحرير ٣٩٧ إلى الورقة ١٠٧أ لوقف خانقاه نور الدين."
waqf_access["request"] += " ولوقف بديتا اطلب الورقة ١٠٧أ وما يجاورها."
waqf_access["links"].append((BEDITA_WAQF_TEXT, "قيد بديتا وإحالة الورقة ١٠٧أ"))
waqf_access["refs"] += " S532"
waqf_access["statusDate"] = REVIEW_DATE
map_access = next(entry for entry in records if entry["id"] == "A34")
map_access["known"] += " يعيّن فهرس Maison des Sciences de l’Homme Mondes ورقة معرة النعمان CA281 لعام ١٩٤٥ بمقياس ١:٥٠٬٠٠٠ ولغة عربية."
map_access["limit"] += " تغطية عين لاروز في CA281 تحتاج إلى معاينة الورقة."
map_access["links"].append((CNRS_MAP, "ورقة معرة النعمان CA281 · ص١٥٥"))
map_access["refs"] += " S362"
map_access["statusDate"] = REVIEW_DATE
map_access["period"] = "١٩٤٣–١٩٨٤م، أوراق المقارنة"
map_access["code"] += "؛ CA281؛ I-37-001؛ I-37-002"
map_access["known"] += " تظهر عين لاروز في ورقة I-37-001 لسنة ١٩٨٠، وأريحا في ورقة I-37-002 لسنة ١٩٨٤."
map_access["links"].extend([(MAP_LARUZ, "ورقة عين لاروز ١٩٨٠"), (IDLIB_SHEET, "ورقة إدلب ١٩٨٤")])
map_access["refs"] += " S375 S376"
map_access["related"].append(("witnesses.html#W64", "مقابلة أوراق ١٩٤٣ و١٩٨٠ و١٩٨٤"))
map_access["holder"] += "؛ مكتبة كلية الآداب، جامعة طوكيو"
map_access["code"] += "؛ " + TOKYO_MAP_CODES
map_access["known"] += " " + IDLIB_FINDING + " " + MAARRA_FINDING
map_access["request"] += " ابحث في فهرس جامعة طوكيو برقم المقتنى، واطلب صورة كاملة تشمل عنوان الورقة وهوامشها وشبكتها."
map_access["links"].extend([
    (IDLIB_MAP, "ورقة إدلب ١٩٤٤، جامعة طوكيو"),
    (MAARRA_MAP, "ورقة معرة النعمان ١٩٤٥، جامعة طوكيو"),
])
map_access["refs"] += " S476 S477"
map_access["code"] += "؛ سراقب 35-D-9"
map_access["known"] += " " + SARAQEB_FINDING
map_access["request"] += " قابل عنوان ورقة سراقب وشبكتها بورقة إدلب كما في دراسة تل آفس."
map_access["links"].extend([(SARAQEB, "ورقة سراقب ١٩٤٣، جامعة طوكيو"), (MONTIS, "وصف الشبكة في دراسة تل آفس")])
map_access["refs"] += " S564 S565"
map_access["related"].append(("witnesses.html#W103", "مقابلة بطاقتي إدلب وسراقب"))
nufus_access = next(entry for entry in records if entry["id"] == "A01")
nufus_access["known"] += " " + POPULATION
nufus_access["known"] += (
    " توجد نسخة ورقية من المجلد الذي يشمل سجل عينتاب ١٤٤ في مكتبة بلدية قاضي كوي، "
    "رقم المقتنى T59668. يفيد الرقم في طلب مقابلة نص أمر التعداد."
)
nufus_access["code"] += "؛ سجل عينتاب ١٤٤ ص١٢٦؛ " + SICIL_CODE
nufus_access["request"] += " عيّن موضع أمر التعداد في المجلد المطبوع أو اطلب صورة ص١٢٦ من أصل السجل ١٤٤."
nufus_access["links"].append((SICIL_CATALOG, "بطاقة مجلد سجلات عينتاب ١٤٤–١٥٢ · T59668"))
nufus_access["refs"] += " S484"
nufus_access["links"].append((NUFUS + "#page=4", "نطاق سجل مركز حلب ٣٧٢٦"))
nufus_access["refs"] += " S372"
nufus_access["statusDate"] = REVIEW_DATE
nufus_access["related"].append(("archive-access.html#A02", "مجمل نفوس حلب ٣٧٢٧"))
tahrir_access = next(entry for entry in records if entry["id"] == "A14")
tahrir_access["known"] += " يعيّن تفريغ إجمال حلب ١٢٥ ص١٠٢–١٠٣ لقيدي تيمار جبل بني عليم."
tahrir_access["known"] += " تحيل حاشية بسرفوث إلى ص٨٧٥ من ١٠٤٠، وتحيل حاشية انتاف إلى ص٤١١ من ٤٥٤ وص٤٧٧ من ٤٩٣."
tahrir_access["known"] += " وتحيل حاشية قيد أشنان إلى ص٥٧٨ من تحرير ٩٣."
tahrir_access["links"].extend([
    (TD125 + "#page=126", "إجمال حلب ١٢٥ · التفريغ"),
    (TD397 + "#page=351", "تحرير ٣٩٧ · حاشية قيد أشنان"),
    (TD397 + "#page=352", "تحرير ٣٩٧ · حاشيتا بسرفوث وانتاف"),
])
tahrir_access["related"].append(("archives.html#td125", "بطاقة إجمال ١٢٥"))
tahrir_access["refs"] += " S312 S324 S330"
records[0]["links"].append((YILDIRIM_CATALOG, "رقم الرسالة وفهرسها 460618"))
records[0]["known"] += " وتحيل الأطروحة إلى ص١٢٦ من سجل عينتاب الشرعي ١٤٤ لأمر بدء تعداد حلب وتوابعها."
records[0]["known"] += " ويقابل نقل قازجي ص١٠٧ و١٠٨ من دفتر ٣٧٢٤ في قسم عينتاب؛ صفحات أريحا تحتاج تعيينًا."
records[0]["refs"] += " S263"
records[0]["links"].append((KAZCI, "إحالتا ص١٠٧ و١٠٨ لقسم عينتاب"))
order_access = next(entry for entry in records if entry["id"] == "A12")
order_access["known"] += " " + ORDER_DATES
order_access["request"] += " قابل في خاتمة النص صيغة التحرير المؤرخة في ٢٠ رجب والقيد التالي المؤرخ في ١٢ شوال."
order_access["known"] += " " + HARRAN_FINDING
order_access["links"].append((HARRAN, "بطاقة النسخة الورقية في جامعة حرّان"))
order_access["refs"] += " S298"
mufti_access = next(entry for entry in records if entry["id"] == "A20")
mufti_access["known"] += " وتسمّي سالنامة ١٣٠٦هـ محمد طاهر أفندي مفتيًا لقضاء إدلب في ص١٤٩."
mufti_access["related"].append(("late-ottoman.html#R49", "السالنامة التي تسمّي مفتي إدلب"))
mufti_access["refs"] += " S306"
waqf_access = next(entry for entry in records if entry["id"] == "A15")
waqf_access["known"] += " " + WAQF_CATALOGUE
waqf_access["request"] = waqf_access["request"].replace(
    "قابل المدخل ٣٥٢ في طبعة ١٩٨١، واسأل عن رقم الحفظ الجاري للحجة ٩٣٨ قديم.",
    "عيّن رقم الحفظ الجاري للحجة ٩٣٨ قديم وللنسخة الخطية المؤرخة في ٨ تموز ١٩٠٩.",
)
waqf_access["links"].append((AMIN_ENTRY, "ص٩٦ · صورة مدخل ٣٥٢ وهامشه"))
waqf_access["refs"] += " S408"
waqf_access["refs"] += " S258"
waqf_access["related"].append(("archive-access.html#A26", "رقم دفتر الأوقاف لدى الحافظ"))
waqf_register_access = next(entry for entry in records if entry["id"] == "A26")
waqf_register_access["holder"] += "؛ الأرشيف العثماني، إسطنبول"
waqf_register_access["code"] += "؛ " + COPY_CODES
waqf_register_access["known"] += " " + COPIES
waqf_register_access["request"] += (
    " اطلب فهارس النسخ الموازية بأرقامها الجديدة، وعيّن موضع قضاء سرمين وريحا ومدخل ريحا في كل نسخة "
    "قبل طلب الصور. قابل الأوراق بحسب عناوين القيود ومضمونها."
)
waqf_register_access["links"].extend([
    (CAKAR_PAGE, "دراسة تشاكار، ص٢١٨ · ثلاثة أرقام حفظ"),
    (REGISTER_INDEX, "نقل الوصف الفهرسي للنظير الرقمي"),
])
waqf_register_access["refs"] += " S465 S466"
waqf_register_access["known"] += " " + QADIRI_FINDING
waqf_register_access["request"] += " اطلب الورقة ١٤٧ب لقيد زاوية الشيخ عيسى القادري قرب سرجة."
waqf_register_access["links"].append((QADIRI_INDEX, "زاوية الشيخ عيسى القادري · الحاشية ١٠٤٥"))
waqf_register_access["refs"] += " S482"
waqf_access["refs"] += " S289"
waqf_access["links"].append((SUYUTI, "شرط فائض الوقف في سؤال السيوطي"))
waqf_access["known"] += " " + MUBARAK_FINDING
waqf_access["links"].append((MUBARAK_SCAN, "ملخّص الخطط التوفيقية، ج٥ ص١٢٥–١٢٨"))
waqf_access["refs"] += " S378"
waqf_access["known"] += " " + WAQF_OMISSION
waqf_access["links"].extend([
    (WAQF_EDITION, "مكتبة الإسكندرية، البطاقة الببليوغرافية للطبعة"),
    (WAQF_TEXT, "طبعة ٢٠٠٣، ص١٣٦ · موضع الانتقال من ٣٤٤ إلى ٤٨١"),
    (WAQF_NOTE, "طبعة ٢٠٠٣، ص٢٤٦ · التعليق على أسطر أوقاف الشام"),
])
waqf_access["known"] += " " + WAQF_PHOTO_FINDING
waqf_access["links"].extend([
    (WAQF_PLATES, "طبعة ١٩٩٤، آخر الأسطر الأولى في الشكل ١٢٩"),
    (WAQF_BOOK + "#page=254", "طبعة ١٩٩٤، استئناف الصور عند السطر ٤٨٠"),
])
waqf_access["refs"] += " S415 S421 S452"
waqf_access["statusDate"] = "2026-12-26"
nur_access=next(entry for entry in records if entry["id"]=="A22")
nur_access.update(
    state="original", statusDate=REVIEW_DATE,
    code="DAF-Job:94127؛ " + NUR_LOCATOR,
    known=NURI_FACSIMILE + " وتقيد مكتبة الملّة نسختَي علي أميري عربي ١١٥٢ و١١٦٠ من الطبعة.",
    limit="يثبت التقريظ اللقب وسنة خاتمته. يظل منشور التعيين في إفتاء أريحا بحاجة إلى مصدر مستقل.",
    request="قابل ص٣٩–٤٠ من النسخ الثلاث بملف الأحوال رقم ١٢٨/٩ لتثبيت تسلسل الوظائف، وتابع منشور التولية.",
)
nur_access["links"][:0] = NUR_IMAGES
nur_access["refs"] += " S459"
nur_access["related"].append(("late-ottoman.html#R70", "التقريظ في صور الطبعة"))
nur_access["links"].append((NUR_YEK, "فهرس نسختَي مكتبة الملّة"))
nur_access["refs"] += " S254"
# Selected years in the ISAM catalog; Gregorian year not supplied where catalog discrepancy exists.
years=[('1284','—','1','تحقق من الغلاف؛ السنة الميلادية في الفهرس غير منسجمة'),('1285','1868','2','12.69'),('1286','1869','3','58.79'),('1287','1870','4','25.28'),('1288','1871','5','9.18'),('1289','1872','6','8.28'),('1290','1873','7','8.80'),('1295','1878','10','15.05'),('1299','1882','12','22.05'),('1300','1883','13','33.76'),('1302','1885','14','14.17'),('1303','1886','15','10.72'),('1305','1888','16','8.86'),('1306','1889','17','9.82'),('1307','1890','18','11.60'),('1308','1891','19','19.76'),('1309','1892','20','17.77'),('1310','1893','21','18.37'),('1312','1894','22','38.97'),('1313','1895','23','36.03'),('1314','1896','24','10.76'),('1315','1897','25','14.63'),('1316','1898','26','42.20'),('1317','1899','27','12.18'),('1318','1900','28','15.78'),('1320','1902','30','44.35'),('1321','1903','31','29.04'),('1322','1904','32','22.87'),('1323','1905','33','28.36'),('1324','1906','34','34.24'),('1326','1908','35','21.77')]
TR="""Sayın Yetkili,
Bugünkü Suriye'nin İdlib bölgesinde bulunan Eriha (Riha) kasabasının Osmanlı dönemindeki nüfusu, aileleri ve tarihi hakkında bir araştırma yürütmekteyim.
Aşağıdaki belgelerin dijital görüntülerine ulaşmak istiyorum:
1. BOA, NFS.d, 3724 (1265/1849), Eriha'ya ait nüfus kayıtları ve fihrist.
2. BOA, NFS.d, 3727, Eriha kayıtları mevcut ise ilgili sayfalar.
3. BOA, TT.d, 1040 (933/1526), s. 887–892.
4. BOA, TT.d, 454 s. 381–384; TT.d, 493 s. 442–446; TT.d, 610 s. 440–444; TT.d, 544, Riha s. 33 (s. 32–35 ile).
5. BOA, MVL, 1060/8 ve 1060/9, mühürleriyle birlikte.
Belgelerin doğru arşiv numaralarını, dijital kopya temin yöntemini, varsa ücretleri ve yayın/alıntı koşullarını bildirmenizi rica ederim.
Teşekkür ederim. Saygılarımla."""
EN="""Dear Middle Eastern Studies Library,
I am researching Ottoman-era Ariha (Riha/Eriha), present-day Idlib, Syria. Your catalogue lists Aleppo court registers under microfm DS39 A370 and microfm DS39 A3702. Could you confirm the volumes, dates and indexes, and whether any entries concern Ariha or Idlib? If relevant items exist, please advise on the request process, digitization, fees and permission to cite or reproduce images. Thank you."""
AR="""السلام عليكم ورحمة الله وبركاته،
أبحث في تاريخ أريحا السورية (ريحا، إدلب، لواء حلب) وأسماء سكانها وعائلاتها في العهد العثماني. أرجو الإفادة عن دليل سجلات المحاكم الشرعية العثمانية المحفوظة بمركز الوثائق التاريخية بدمشق (1999)، وخصوصًا السجلات التي تخص أريحا وإدلب وحلب، وأرقام حفظها وتواريخها وفهارسها، وإمكان الحصول على صور الوثائق المتعلقة بالمواريث والأوقاف والبيوع والزواج، وشروط الاطلاع والنسخ والنشر والرسوم إن وجدت. مع الشكر والتقدير."""
def render(ctx):
 e,section,notice,table,link,ext,grid,card,refs,gaplinks,heading,select,searchbox=[ctx[k] for k in ['e','section','notice','table','link','ext','grid','card','refs','gaplinks','heading','select','searchbox']]
 body=heading('دليل الوصول إلى الوثائق والأرشيفات','خريطة عمل للباحث عن أريحا: ماذا نحتاج، أين يوجد، ما رقم الحفظ، وكيف نحصل عليه. تحديث دليل الوصول ٢٦ كانون الأول ٢٠٢٦.','أدوات الباحث · دليل الوصول')
 body+=notice('الوصول والتحقق','تبيّن كل بطاقة ما أمكن فحصه من الصور، كصفحات دفتر ٣٩٧ والسالنامات، وما توفر له فهرس أو إحالة. يُذكر نطاق الفحص بجانب رابط الجهة الحافظة.')
 body+='<div class="metrics">'+''.join(f'<a href="#access-list"><strong>{sum(r["state"]==k for r in records)}</strong><span>{e(v)}</span></a>' for k,v in states.items())+'</div>'
 body+=section('ابدأ بهذه الوثائق',grid([card(link('#A01','1849م · دفتر النفوس 3724'),'<p>الأولوية لسجل أسماء السكان في القرن التاسع عشر، إذا ثبتت صفحاته المختصة بأريحا.</p>'+link('#A01','رقم الحفظ وطريقة الطلب','primary')),card(link('#A03','1526م · تحرير 1040'),'<p>تحقيق اسم عليم بن صباح وعبد الرحيم ومقابلة صفحات المحلة.</p>'+link('#A03','نطاق الصفحات ومصدر الإحالة','button')),card(link('#A04','1536م · تحرير 397 المصور'),'<p>مقابلة أسماء المحلتين وتفاصيل جبل بني عليم بالصورة الأصلية.</p>'+link('#A04','أماكن الحفظ والبدائل','button')),card(link('#A06','المحاكم الشرعية'),'<p>مسار لتعيين الأنساب والمواريث والأوقاف والأجيال اللاحقة.</p>'+link('#A06','دليل السجلات وأماكنه','button'))]),'priority')
 body+='<div class="action-row">'+link('#repositories','أماكن الحفظ والتواصل','button')+link('#yearbooks','جدول سنوات السالنامات','button')+link('#request-templates','نماذج الطلب','button')+link('archive-access.csv','تنزيل الدليل CSV','button')+link('research.html','الفجوات البحثية','button')+'</div>'
 filterui='<form class="filters" id="accessFilter">'+searchbox('accessQ','بحث برقم الحفظ أو المؤسسة أو الاسم','3724، 1040، محاكم، ISAM…')+select('accessKind','نوع المادة',list(types.items()))+select('accessState','حالة الإتاحة',list(states.items()))+select('accessPriority','الأولوية',list(priorities.items()))+'<div class="buttons"><button type="submit" class="primary">بحث</button><button type="reset">مسح</button></div></form><p id="accessCount" class="status" role="status">'+str(len(records))+' بطاقة وصول</p>'
 cards=[]
 for r in records:
  status={'original':'partial','text':'verified','catalog':'indirect','lead':'pending'}[r['state']]
  meta=f'<p><span class="badge {status}">{e(states[r["state"]])}</span> <span class="badge priority">{e(priorities[r["priority"]])}</span></p><dl><dt>الفترة / النوع</dt><dd>{e(r["period"])} · {e(types[r["kind"]])}</dd><dt>مكان الحفظ / الإتاحة</dt><dd>{e(r["holder"])}</dd><dt>رقم الحفظ أو موضع الإحالة</dt><dd><bdi>{e(r["code"])}</bdi></dd><dt>ما نعرفه من المصدر</dt><dd>{e(r["known"])}</dd><dt>سبب القيد وحدود الإثبات</dt><dd>{e(r["limit"])}</dd><dt>الطلب المحدد</dt><dd>{e(r["request"])}</dd></dl><div class="action-row">'+''.join(ext(u,l) for u,l in r['links'])+'</div><p class="muted">مراجع وسجلات مرتبطة في المنصة</p>'+refs(r['refs'])+gaplinks(r['gaps'])+'<div class="refs">'+''.join(link(u,l,'ref') for u,l in r['related'])+'</div><div class="action-row"><button type="button" data-copy="'+e(r['code']+' | '+r['holder']+' | '+r['request'])+'">نسخ معلومات الطلب</button>'+link('#'+r['id'],'رابط ثابت','quiet')+'</div>'
  at=f'data-access-card data-kind="{r["kind"]}" data-state="{r["state"]}" data-priority="{r["priority"]}" data-search="{e(" ".join(str(x) for x in r.values()))}"'
  cards.append(card(e(r['title']),meta,r['id'],at,r['id']+' · '+types[r['kind']]))
 body+=section('جميع الوثائق المطلوبة والمسارات',filterui+grid(cards),'access-list','تصفية مباشرة حسب نوع المادة والأولوية وحالة الإتاحة؛ لكل بطاقة رابط ثابت ومصدر وقيد وطلب.')
 institutions=[
 ('I01','الأرشيف العثماني — إسطنبول','İmrahor Cad., Sadabad Mevkii, Kağıthane, İstanbul','+90 212 314 9000','bilgiedinme@devletarsivleri.gov.tr','ابحث في BETSİS بعد إنشاء حساب باحث (Üye Olun) بالهوية/جواز السفر حسب متطلبات الخدمة. ابحث بالرمز والرقم، تحقق من الوصف، أضف الصور المتاحة للطلب واسأل عن التكلفة وحقوق النشر.',[(BOA,'بوابة الفهرس'),(BOA_INFO,'معلومات وتواصل رسمي'),(BETSIS,'إجراءات البحث والطلب')],['A01','A02','A03','A04','A08','A09','A12','A13','A14','A16','A17','A18','A19']),
 ('I02','مكتبة المجمع التاريخي التركي TTK — أنقرة','Hacettepe Mahallesi, Kızılay Caddesi No:1, 06230 Altındağ, Ankara','','kutuphane@ttk.gov.tr','الجزء الثاني المصور B.I/5890-2 للاطلاع بالمكتبة؛ اسأل عن إمكانية تصوير الصفحات المطلوبة عن بعد وشروطه.',[('https://ttk.gov.tr/en/kutuphane/','المكتبة'),(TTK,'فهرس الجزء المصور')],['A04','A05']),
 ('I03','مكتبة ISAM — إسطنبول','İcadiye Bağlarbaşı Caddesi No:38, 34662 Üsküdar, İstanbul','+90 216 474 08 50','','تضم فهارس السالنامات D02458 وD02473. وتتيح إسام فهرس دفاتر المشيخة وبيان الوصول إلى ملفات الأحوال.',[('https://www.isam.org.tr/en/contact','التواصل'),('https://kutuphane.isam.org.tr','فهرس المكتبة'),(ISAM,'سالنامات حلب'),(MAARIF,'سالنامات المعارف'),(ISAM_MUFTIS,'فهرس دفاتر المشيخة'),(ISAM_ACCESS,'الوصول إلى ملفات الأحوال')],['A10','A11','A20','A21']),
 ('I04','مركز الوثائق التاريخية بدمشق / مسار استعلام IFPO','مكتبة IFPO: Rue Choukri Al Assali, Abu Rummaneh, Damascus','','contact.mediatheque@ifporient.org','لم يُثبت وجود الدليل أو السجلات ذات الصلة بأريحا حاليًا في IFPO؛ المكتبة مسار استعلام عن دليل 1999 بصفته منشورًا مشتركًا. اسأل عن الحافظ الفعلي الحالي والتصوير.',[(IFPO,'مكتبة دمشق'),('https://mediatheque.ifporient.org/','فهرس المعهد'),('https://www.archnet.org/collections/3087','وصف سجلات حلب')],['A06']),
 ('I05','جامعة شيكاغو — الولايات المتحدة','Regenstein Library, Middle East office JRL 560, Chicago','','msaleh@uchicago.edu','استعلم عن أجزاء ميكروفيلم سجلات حلب ونطاقها وفهارسها وإتاحة نسخ عن بُعد قبل ترتيب زيارة.',[(CHICAGO,'فهرس الميكروفيلم'),('https://www.lib.uchicago.edu/e/collections/mideast/microformat/','المجموعات')],['A07']),
 ('I06','المكتبتان الوطنيتان في اليابان وتونس','طوكيو / تونس','','','حاملان مثبتان لفهرس دليل سجلات 1999؛ اسأل عن إجراءات الإعارة أو النسخ من الدليل لا عن امتلاك أصول سجلات أريحا.',[(NDL,'NDL: Y775-M113'),(TUNIS,'المكتبة التونسية: A-4-16137')],['A06']),
 ('I07','اتحاد بلديات العالم التركي TDBB','كتالوج إلكتروني للمنشورات','','','استخدم صفحة الكتاب Osmanlı Belgelerinde Halep ثم Read Online أو Download إن ظهرت. عند تعذرها ارجع إلى الفهرس أو الأرشيف واطلب MVL.',[(TDBB,'كتالوج الكتاب')],['A08'])
 ]
 body+=section('أماكن الحفظ وطرق التواصل',grid([card(e(t),f'<dl><dt>الموقع</dt><dd><bdi>{e(addr)}</bdi></dd>'+ (f'<dt>الهاتف</dt><dd><bdi>{e(tel)}</bdi></dd>' if tel else '')+(f'<dt>بريد الاستعلام</dt><dd><bdi>{e(mail)}</bdi> <button type="button" data-copy="{e(mail)}" class="quiet">نسخ</button></dd>' if mail else '')+f'<dt>طريقة الوصول</dt><dd>{e(how)}</dd></dl><div class="action-row">'+''.join(ext(u,l) for u,l in links)+'</div><div class="refs">'+''.join(link('#'+id,id+' · '+next(r['title'] for r in records if r['id']==id),'ref') for id in ids)+'</div>',i) for i,t,addr,tel,mail,how,links,ids in institutions]),'repositories','بيانات اتصال من الصفحات المؤسسية؛ تحقق من دوامها وشروطها قبل المراسلة أو الزيارة. لا رسوم ثابتة مؤكدة.')
 rows=[]
 compared_years={'1322':(SAL1322+'#page=291','قوبلت صفحات المجلس والناحية والمحلات'),
                 '1323':(SAL1323+'#page=313','قوبلت صفحات المجلس والناحية والمحلات'),
                 '1324':(SAL1324+'#page=288','قوبلت صفحات المجلس والناحية والمحلات وتقويم السنة على ص٩')}
 for h,m,n,size in years:
  tip={'1312':'تطابق صفحات إدلب المقروءة ملف ١٣١٧هـ','1313':'قوبلت ص٢١٤–٢١٦ من صورة الطبعة','1314':'قوبلت ص٢٢١–٢٢٣ من صورة الطبعة','1315':'قوبلت ص٢٢٥–٢٢٧ من صورة الطبعة','1316':'تطابق صفحات إدلب المقروءة ملف ١٣١٧هـ','1317':'صفحة العنوان وقيد الناحية، ص٢٤٢','1318':'صفحة العنوان وقيد الناحية، ص٢٦٣','1320':'صفحة العنوان وقيد الناحية، ص٢٧٩','1321':'صفحة العنوان وقيد الناحية وفهرس المحلات، ص٢٩٣ و٢٩٧','1326':'قوبلت ص٣٠٦ و٣٠٩ و٣١٠'}.get(h,'مقارنة السنوات')
  url,description=compared_years.get(h,(ISAM,tip))
  rows.append([e(h),e(m),e(n),e(size),e(description),ext(url,'صورة قيد المجلس' if h in compared_years else 'الفهرس')])
 body+=section('جدول سنوات سالنامة حلب',notice('مفتاح الاستخدام','الأحجام بالميغابايت كما وردت في الفهرس. يفتح رابط الفهرس قائمة الأعداد، وتفتح روابط صور القيود صفحة المجلس في ملف العدد. السنوات الميلادية تقريبية، وتُراجع سنة العدد من صفحة العنوان أو صفحة التقويم.')+table(['هجري','ميلادي تقريبي','العدد','الحجم MB / ملاحظة','هدف الفحص','الإتاحة'],rows,'D02458 — الأعداد المسجلة في بحث الوصول')+table(['سالنامة المعارف (هـ)','الحجم MB','أولوية البحث','الرابط'],[[e(h),e(s),e('قارن جدول المكتبتين' if h in ('1316','1321') else 'استكمال') ,ext(MAARIF,'الفهرس')] for h,s in [('1316','57.21'),('1317','49.86'),('1318','41.69'),('1319','57.32'),('1321','27.69')]],'D02473 — سالنامات المعارف؛ 1320 لم يعثر عليه في الفهرس'),'yearbooks')
 body+=section('خطوات الحصول على الوثائق', '<ol><li>ابدأ بالرقم أو العنوان كما في البطاقة. جرّب Eriha / Riha / Ariha / Erîha / İdlib / Halep وريحا / أريحا / إدلب / حلب؛ تحقق أن المقصود أريحا السورية لا أريحا فلسطين.</li><li>احفظ رقم الحفظ كما يظهر في الفهرس، وتاريخ القيد والصفحة/الورقة وعنوان الوحدة الإدارية. اسأل عن فهرس الدفتر إن لم تعرف الصفحات.</li><li>اطلب صورة عالية الدقة مع الغلاف والصفحات الملاصقة والأختام، ثم استفسر عن الرسوم والترخيص؛ لا تنشر صورة دون التحقق من الإذن.</li><li>وثّق نتيجة الطلب: تم العثور، رابط/فهرس فقط، لم يوجد، تعذر فتح، أو رد الجهة بموعد/رسوم. لا تخلط عدم العثور بعدم الوجود.</li><li>فرّغ الاسمين والأب والموضع والصفة كما في الأصل بمراجعتين مستقلتين؛ اربط القيود زمنيًا بأدلة صريحة لا بمجرد تشابه الاسم.</li></ol>'+link('contribute.html','اقتراح مصدر أو تصحيح موثق','button'),'procedure')
 templates=[]
 for id,t,txt,dr in [('request-tr','الأرشيف العثماني — التركية',TR,'ltr'),('request-en','جامعة شيكاغو — الإنجليزية',EN,'ltr'),('request-ar','دليل سجلات المحاكم — العربية',AR,'rtl')]:
  templates.append(card(e(t),f'<pre id="{id}" dir="{dr}" style="white-space:pre-wrap;overflow-wrap:anywhere">{e(txt)}</pre><button data-copy-target="{id}" type="button">نسخ نص الطلب</button>'))
 body+=section('نماذج مراسلات جاهزة للنسخ',notice('قبل الإرسال','هذه مسودات قابلة للتعديل. لا تُرسل تلقائيًا ولا تطلب شراءً أو التزامًا ماليًا. أضف اسمك ووسيلة الرد عند الإرسال بنفسك.')+grid(templates),'request-templates')
 body+=notice('ما الذي لا يزال متوقفًا؟','دخول حساب الأرشيف وفق شروطه، الحصول على صفحات النفوس والتحرير وصور الأختام، تحديد سجلات المحاكم المحلية، توثيق رسوم وحقوق النسخ، قراءة الخط الأصلي والتحقق المستقل. '+link('research.html','متابعة الفجوات')+' · '+link('updates.html','سجل التغييرات'))
 body+='<script defer src="archive-access.js?v=1"></script>'
 return body

def export():
 import csv
 with open('archive-access.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f,lineterminator='\n')
  w.writerow(['معرف','العنوان','الفترة','نوع المادة','حالة الوصول','الأولوية','الحافظ / المسار','رقم الحفظ','المعروف','القيد','الطلب','الروابط','المصادر','الفجوات','تاريخ التحديث'])
  for r in records:w.writerow([r['id'],r['title'],r['period'],types[r['kind']],states[r['state']],priorities[r['priority']],r['holder'],r['code'],r['known'],r['limit'],r['request'],' | '.join(l+': '+u for u,l in r['links']),r['refs'],' '.join(r['gaps']),r.get('statusDate','2026-12-25' if r['id'] in ('A01','A02','A04','A05','A08','A11','A12','A14','A15','A16','A17','A18','A19','A20','A21','A22','A23','A24','A30','A31','A32','A33','A34','A35') else '2026-12-23')])


records.extend([
    record(
        "A61", "القول الأعدل · شهادة الأهدلي عن محمد ديب ومظهر", "١٣٥٩هـ / ١٩٤٠م، سنة الطبعة الأولى",
        "education", "original", "1", "أرشيف الإنترنت؛ فهرس الجامعة المستنصرية",
        "مطبعة الشرق بحمص، ص٧٨ و٨٢ و٩٥؛ الملف ص١٤٢ و١٤٨ و١٦٣",
        "تصرح الصفحات بأبوة محمد ديب الريحاوي لمظهر، وتصف مساره من القضاء في صهيون إلى إفتاء إدلب.",
        "تختلف صيغة الاسم في ص٨٢ عن ص٧٨. تحتاج صلته باسم محمد نوري وضبط الاسم الأول لمظهر إلى قيد كامل.",
        "ابدأ بصور الصفحات الثلاث. قابل صيغة كل اسم مع أوامر التعيين ومراسلات محاكم صهيون والجسر والمعرة.",
        [(AHDALI_ITEM, "بيانات النسخة العامة"), (AHDALI_SAHYUN, "ص٧٨ · صهيون وإدلب"),
         (AHDALI_VARIANT, "ص٨٢ · محمد أديب"), (AHDALI_STUDENTS, "ص٩٥ · مظهر ووالده"),
         ("https://uomustansiriyah.edu.iq/books/84113.html", "فهرس المستنصرية")],
        "S710 S20 S189 S654 S697", ["G05", "G06"],
        [("family-mufti.html#mufti-ahdali", "قراءة شهادة الأهدلي"), ("witnesses.html#W150", "مقابلة الشواهد")],
    ),
    record(
        "A62", "شرح الدرة الدرية لعبد الرحمن العاري · النسخ الخطية", "١١١٤–١١٤٣هـ، تواريخ النسخ الموصوفة",
        "manuscript", "original", "2", "مكتبة الدولة ببرلين والأزهر وجامعة الإمام وأوقاف حلب",
        "برلين ٦٤٩٧؛ الأزهر ١٠١٣ و٨٢٩٠؛ جامعة الإمام ٣٤٩٤/خ؛ أوقاف حلب ١٦٣٢٧",
        AARI_COPIES,
        "تضم المجلة صور أوراق مختارة من ثلاث نسخ. نسخة حلب موصوفة في الدراسة.",
        "قابل خاتمتي برلين والأزهر وقيود التملك، ثم اطلب صورة نسخة حلب إن أُتيح الوصول إليها.",
        [(JUNDI_PDF + "#page=59", "وصف النسخ"), (JUNDI_PDF + "#page=65", "خاتمة نسخة برلين"),
         (JUNDI_PDF + "#page=69", "خاتمة نسخة الأزهر")],
        "S711 S174 S181", ["G05"],
        [("family-mufti.html#mufti-aari-manuscripts", "بيت العاري وذيب الأريحاوي")],
    ),
])
for access_record in records[-2:]:
    access_record["statusDate"] = REVIEW_DATE


park_access = record(
    "A63", "الرسم الرقمي لمتنزه الرويحة وجرادة لدى اليونسكو", "٢٠١١م، الإدراج، ومعاينة الطبقة سنة ٢٠٢٦",
    "map", "original", "1", "مركز التراث العالمي ومنصة UNESCO Sites Navigator",
    "المكوّن 1348-005؛ طبقة الحدود 1؛ السجل 14039",
    "يعرض الحافظ رسم المكوّن. مساحة الإدراج ٥٣٠ هكتارًا، وقياس الرسم العام نحو ٤٨٢ هكتارًا.",
    "فرق المساحة والحدود الداخلية يحتاجان إلى خريطة الإدراج الأصلية وملاحق القرار ٥٥/أ.",
    "اعرض المتنزه في خريطة الحافظ، واقرأ حقل المساحة في سجل المكوّن. قابل الرسم بخريطة الملف المعتمدة.",
    [(PARK_MAP, "الخريطة العامة للمتنزه"), (PARK_RECORD, "سجل 1348-005"),
     (LAYER_ITEM, "وصف الطبقة وشروط الاستعمال"), (NAVIGATOR, "منصة مركز التراث العالمي")],
    "S714 S26 S660 S715", ["G15"],
    [("map.html#" + PARK_SECTION, "المتنزه في الأطلس"), ("witnesses.html#W152", "مقابلة المساحات")],
)
park_access["statusDate"] = REVIEW_DATE
records.append(park_access)


ilmiye_access = record(
    "A64", "سالنامة المشيخة · قاضي جسر الشغور ومفتي إدلب", "١٣٣٤هـ / ١٩١٦م، سنة النشرة",
    "yearbook", "original", "1", "مكتبة إسام، فهرس السالنامات",
    "D03828، العدد ١؛ ص٢٢٧–٢٢٨ المطبوعة، الملف ص٢٥٢–٢٥٣",
    "تسمي محمد برهان الدين مفتي إدلب وأحمد مظهر أفندي قاضي جسر الشغور في خانتين من صفحتين متتاليتين.",
    "يظهر الاسم والوظيفة عند نشر العدد. اسم الأب وتاريخ مباشرة القاضي خارج الجدول.",
    "ابدأ بصف الجسر في ص٢٢٨، ثم اطلب أمر تعيين أحمد مظهر أو سجل مباشرته وحكمًا موقّعًا باسمه من محكمة الجسر.",
    [(ILMIYE_CATALOG, "فهرس سالنامة المشيخة"), (JISR_1916, "ص٢٢٨ · قضاء الجسر"),
     (IDLIB_1916, "ص٢٢٧ · إفتاء إدلب")],
    "S720 S721 S697 S710", ["G05", "G06"],
    [("family-mufti.html#mufti-jisr-1916", "أحمد مظهر في ملف الأسرة"),
     ("witnesses.html#W155", "مقابلة الاسم في الشواهد")],
)
ilmiye_access["statusDate"] = REVIEW_DATE
records.append(ilmiye_access)


map_access["links"].extend([
    (MAP_COMMONS, "نسخة لوحة اللاذقية–حماة ومفتاح لامبرت"),
    (AWM_SARAQEB, "ورقة سراقب ١٩٤٣، النصب التذكاري الحربي الأسترالي"),
])
map_access["refs"] += " S734 S735 S739"
map_access["code"] += "؛ AWM LIB100042459‏"
map_access["request"] += " اطلب فهرس التقسيم لاختيار ورقتَي معلتاية 239–449 ومعيان 223–432 من سلسلة ١:٥٠٬٠٠٠."
map_access["related"].append(("witnesses.html#W159", "مقابلة مرجعي معلتاية ومعيان"))
map_access["statusDate"] = REVIEW_DATE

afis_access = record(
    "A65", "تل آفس · المسلة والمجموعة المستعادة وأصول وثائق البعثة", "١٩٠٣–٢٠٢٤م، شواهد العثور والحفظ",
    "archaeology", "text", "2", "متحف اللوفر؛ متحف حماة؛ أرشيف بعثة جامعة فلورنسا",
    "AO 8185 / KAI 202؛ بوغنون، البند ٨٦، اللوحتان ٣٥–٣٦؛ فيلي، ص٧٧–٧٩",
    "اللوفر يحفظ مسلّة زكّور. وتصف فيلي حفظ المجموعة المستعادة في متحف حماة، وأصول وثائق البعثة في فلورنسا.",
    "الإحالة إلى المجموعة المستعادة عامة. يحتاج تعيين القطع وحالتها إلى الجرد التفصيلي وملفات القطاعات.",
    "اطلب ملخص جرد المواد المستعادة، وأرقام العلب والقطع، ومخططات القطاعات B وE وN وأماكن حفظ دفاترها.",
    [(LOUVRE, "بطاقة مسلّة زكّور وصورها"), (POGNON + "&pg=PA156", "نشر النقش سنة ١٩٠٧"),
     (FELLI_PDF + "#page=5", "تقرير فرز المجموعة والنقل"), (FELLI_UPDATE + "#page=1", "خلاصة حملات ٢٠٢١–٢٠٢٤")],
    "S728 S729 S736 S737 S738", ["G15"],
    [("map.html#L70", "تل آفس في الأطلس"), ("witnesses.html#W160", "مسار اللقى والأرشيف")],
)
afis_access["statusDate"] = REVIEW_DATE
records.append(afis_access)


beylan_access = record(
    "A66", "بيلان · النيابة والإفتاء في أربعة أعداد من سالنامة حلب", "١٣٠٠–١٣٠٥هـ، سنوات النشرات المقابلة",
    "yearbook", "original", "1", "مكتبة إسام، سلسلة سالنامة ولاية حلب",
    "D02458؛ أعداد ١٣٠٠، ١٣٠٢، ١٣٠٣، ١٣٠٥هـ؛ ص٧١، ص١٤٩، ص١٥٠، ص١٥٠ على التوالي",
    "تظهر خانتا النيابة والإفتاء في صور الأعداد. ويسمي عدد ١٣٠٢هـ نوري أفندي نائبًا.",
    "الاسم مختصر في السالنامة. يحدّد أصل ورقة التولية أو المباشرة اسم النائب الكامل.",
    "ابدأ بصورة العدد ١٣٠٢هـ ثم قابل خانتَي النيابة والإفتاء في بقية الأعداد. ابحث عن أمر التعيين أو سجل المباشرة ببيلان، وقابله بملف الأحوال ١٢٨/٩.",
    [(BEYLAN_1300, "سنة ١٣٠٠هـ · ص٧١"), (BEYLAN_1302, "سنة ١٣٠٢هـ · ص١٤٩"),
     (BEYLAN_1303, "سنة ١٣٠٣هـ · ص١٥٠"), (BEYLAN_1305, "سنة ١٣٠٥هـ · ص١٥٠")],
    "S740 S741 S742 S743 S189 S698", ["G05", "G06"],
    [("family-mufti.html#mufti-beylan", "قيد بيلان في ملف الأسرة"), ("witnesses.html#W161", "مقابلة الأعداد والمصادر")],
)
beylan_access["statusDate"] = REVIEW_DATE
records.append(beylan_access)


cadastre_access = record(
    "A67", "أرشيف المسح الفرنسي · أوراق سورية ومعالم قضاء معرة النعمان", "١٩٢١–١٩٤١م، فترة الخرائط المفهرسة",
    "map", "catalog", "1", "الأرشيف الدبلوماسي الفرنسي، رصيد كميل دورافور",
    "FR MAE 1AE/118، البند ٤١٢ للخرائط والبند ٤٠٠ لمعالم قضاء المعرة",
    "يفهرس الجرد ٤٣ ورقة بمقياس ١:٥٠٬٠٠٠، وحسابات معالم المسح في قضاء معرة النعمان ١٩٣٧–١٩٤٠.",
    "الصفحة تصف الرصيد. تحديد الورقة المطابقة وحدود كل مزرعة يحتاج إلى فهرس التقسيم والصور.",
    "اطلب فهرس تقسيم البند ٤١٢ أولًا، ثم اطلب صور ما يغطي معترم وكفريا وسفوهن. راجع البند ٤٠٠ لتحديد ملفات المعالم التي تتصل بجبل الزاوية.",
    [(FRENCH_INVENTORY, "ص٣٣ · جرد البندين ٤٠٠ و٤١٢"), (MAATREM_GAZ, "وصف معترم للتعيين المبدئي")],
    "S754 S753 S739", ["G10", "G15"], [("witnesses.html#W165", "معلتاية بين المعجم ودليل ١٩٤٥")],
)
cadastre_access["statusDate"] = REVIEW_DATE
records.append(cadastre_access)

gazetteer_access = record(
    "A68", "المعجم الجغرافي السوري · أريحا وأسفونا وسفوهن ومعترم", "١٩٩٢م، تاريخ الطبعة المفهرسة",
    "map", "text", "1", "المعجم الجغرافي للقطر العربي السوري، النسخة الرقمية في أرشيف الإنترنت",
    "ج٢ ص٨٠ وص٨٥؛ ج٣ ص٦٣٠؛ ج٥ ص٢٩٥–٢٩٦",
    "تفصل الصفحات بين المراكز والتوابع، وتصف تل أسفونا والقرية المجاورة له وخرائب معلتاية قرب معترم.",
    "مواقع السور والخرائب وحدودها التفصيلية تحتاج خريطة أو مسحًا موضعيًا إضافيًا.",
    "قابل رسم حدود أريحا في ص٨٠ بمدخل معترم، واتجاه التل من سفوهن بالارتفاع المنشور في ص٨٥ وص٦٣٠.",
    [(ARIHA_GAZ, "ج٢ ص٨٠ · ناحية أريحا"), (ASFOUNA_GAZ, "ج٢ ص٨٥ · أسفونا"),
     (SFOUHEN_GAZ, "ج٣ ص٦٣٠ · سفوهن"), (MAATREM_GAZ, "ج٥ ص٢٩٦ · معترم وتوابعها")],
    "S750 S751 S752 S753", ["G04", "G10", "G15"],
    [("witnesses.html#W164", "أسفونا وسفوهن"), ("witnesses.html#W165", "معيان ومعلتاية")],
)
gazetteer_access["statusDate"] = REVIEW_DATE
records.append(gazetteer_access)


from mufti_sahyun_ajlun_and_verse import AJLUN_REGISTERS, QILADA_PDF, QILADA_TITLE, QILADA_VERSE, SCANS

ajlun_access = record(
    "A69", "صهيون وعجلون · سالنامات ولاية سورية ومواضع قيود النواب",
    "١٨٨٦–١٨٩٥م، الدفعات المقابلة", "yearbook", "original", "1",
    "مكتبة إسام، سلسلة ولاية سورية؛ أرشيف المشيخة في إسطنبول لأصول التعيين",
    "D02452؛ الدفعات ١٨ و١٩ لصهيون، و٢٠–٢٥ و٢٧ لعجلون",
    "تسمّي السالنامات محمد نوري أفندي في نيابة صهيون في الدفعة ١٩، وفي نيابة عجلون في الدفعتين ٢٢ و٢٣.",
    "يُقرأ تاريخ كل دفعة في صفحة العنوان. تمتد مجموعة محكمة عجلون التي تصفها وزارة الثقافة الأردنية من ١٩١٠، بعد فترة محمد نوري.",
    "اطلب سندَي التولية أو المباشرة من المشيخة، مع ملف أحوال ١٢٨/٩. ابدأ بالدفعة ١٩ لصهيون والدفعتين ٢٢ و٢٣ لعجلون.",
    [(SCANS[source], label) for source, label in (
         ("S757", "صهيون · الدفعة ١٨، ص١٦٦"), ("S758", "صهيون · الدفعة ١٩، ص١٨٥"),
         ("S759", "عجلون · الدفعة ٢٠، ص١٢٢"), ("S760", "عجلون · الدفعة ٢١، ص١١٨"),
         ("S761", "عجلون · الدفعة ٢٢، ص١٢٦"), ("S762", "عجلون · الدفعة ٢٣، ص١٢٨"),
         ("S763", "عجلون · الدفعة ٢٤، ص١٨٨"), ("S764", "عجلون · الدفعة ٢٥، ص٢٢٦"),
         ("S765", "عجلون · الدفعة ٢٧، ص٢١٠"))] +
    [(SCANS["S764"].split("#")[0] + "#page=211", "الدفعة ٢٥ · قيد قائمقام القنيطرة في ص٢٣٠"),
     (AJLUN_REGISTERS, "وصف مجموعة عجلون لدى وزارة الثقافة الأردنية")],
    "S757 S758 S759 S760 S761 S762 S763 S764 S765 S189 S710", ["G05", "G06"],
    [("witnesses.html#W168", "مقابلة صهيون"), ("witnesses.html#W169", "مقابلة عجلون")],
)
ajlun_access["statusDate"] = REVIEW_DATE
records.append(ajlun_access)

qilada_access = record(
    "A70", "قلادة النحر · تقريظا محمد نوري وأحمد مظهر", "١٣٠٩هـ للتأريخ و١٣١٥هـ للطبعة",
    "education", "original", "1", "مكتبات جامعة نيويورك، المجموعات العربية على الإنترنت",
    "nyu_aco000774؛ ص٦٦–٦٨ (الملف ص٧٦–٧٨)، وصفحة العنوان في الملف ص١١",
    "تظهر خاتمة تقريظ محمد نوري الريحاوي واسم أحمد مظهر أريحاوي وتاريخ ١٣٠٩هـ في ص٦٧. تثبت صفحة العنوان طبعة المطبعة العمومية بمصر.",
    "الصفحة شاهد على الاسمين والتقريظين. تحقيق صلة الأبوة يستند أيضًا إلى شهادة الأهدلي.",
    "قابل ص٦٧ بقيد قاضي الجسر سنة ١٩١٦ وبقائمة تلاميذ الزرقا. ابحث عن نسخة أقدم أو إجازة أو ترجمة مؤرخة تحمل الاسمين.",
    [(QILADA_TITLE, "صفحة عنوان طبعة ١٣١٥هـ"), (QILADA_PDF + "#page=76", "فاتحة تقريظ محمد نوري"),
     (QILADA_VERSE, "الاسمان وتأريخ مظهر في ص٦٧"), (QILADA_PDF + "#page=78", "تقريظ أمين الفتوى بمعرة النعمان")],
    "S766 S459 S697 S710 S720", ["G05"],
    [("family-mufti.html#mufti-qilada", "تقريظا محمد نوري وأحمد مظهر"), ("witnesses.html#W170", "صيغ اسم مظهر")],
)
qilada_access["statusDate"] = REVIEW_DATE
records.append(qilada_access)


from mufti_insaf_and_local_witnesses import ATATURK, BRITISH, INSAF_END, INSAF_INTRO, INSAF_SIGN, MILLET

insaf_access = record(
    "A71", "نور الإنصاف · طبعات التقريظ الموقّع باسم محمد نوري", "١٣٠٦هـ للتقريظ و١٣٠٦–١٣٠٧هـ في الفهارس",
    "education", "catalog", "1", "مكتبة ملّت ومجموعة عثمان أرغين وفهرس المتحف البريطاني",
    "علي أميري العربي ١١٥٢، تسجيلة ١٤٧٧٠٨؛ عثمان أرغين ١٢٤١ و١٣٥١؛ 14516.a.14",
    "يُقرأ اسم محمد نوري وأبيه في تحقيق نور الإنصاف. قيد ملّت ومدخل مجموعة عثمان أرغين يؤرّخان إلى ١٣٠٦هـ، وقيد المتحف البريطاني إلى ١٣٠٧هـ.",
    "قُرئ التحقيق والفهارس وص٣٩–٤٠ من نسخة الإسكندرية. تبقى مقابلة نسختَي ملّت والفهرس البريطاني مطلوبة.",
    "اطلب صور الصفحات التمهيدية وصفحة العنوان والخاتمة، وابدأ بنسخة علي أميري ١١٥٢. ثم قابلها مع القيد البريطاني للتحقق من اختلاف السنة.",
    [(INSAF_INTRO, "اسم والد محمد نوري في فاتحة التقريظ"), (INSAF_SIGN, "توقيع محمد نوري وتأريخه"),
     (INSAF_END, "خاتمة الطبع في التحقيق"), (MILLET, "قيد مكتبة ملّت"),
     (ATATURK, "فهرس مجموعة عثمان أرغين"), (BRITISH, "قيد المتحف البريطاني"), NUR_IMAGES[1]],
    "S459 S767 S768 S769 S770 S189 S766", ["G05"],
    [("family-mufti.html#mufti-insaf", "بحث الأسرة"), ("witnesses.html#W171", "مقابلة الشواهد والفهارس")],
)
insaf_access["statusDate"] = REVIEW_DATE
records.append(insaf_access)


from mastuma_nahla_and_sayyaf_waqf import GAZZI_ALEPPO

sayyaf_waqf_access = record(
    "A72", "وقف إبراهيم آغا السياف · أعيان كفرلاتا في وقف المدرسة السيافية", "١٢٥٠هـ / ١٨٣٤–١٨٣٥م",
    "waqf", "text", "2", "مكتبات الجامعة الأميركية في بيروت والمجموعات العربية على الإنترنت",
    "aub_aco001892؛ طبعة حلب، نهر الذهب، ج٢ ص١٥٠–١٥٣، الملف ص١٥٦–١٥٩",
    "يذكر الغزي أنه رأى صورة الوقفية في السجل المحفوظ. يسمّي الواقف والبساتين والجفتلك والأرض في كفرلاتا ومصارف الغلة في حلب.",
    "المقروء خلاصة الغزي المصوّرة. رقم السجل الأصلي وحدود العقارات على الأرض قيد البحث.",
    "ابدأ من خاتمة الوقفية لقراءة سنة ١٢٥٠هـ، ثم اطلب من حافظ سجلات الأوقاف في حلب قيد المدرسة السيافية باسم الواقف إبراهيم آغا ابن عبد الله آغا السياف، مع شهادة القاضي المضمّنة في الخلاصة.",
    [(GAZZI_ALEPPO + "#page=156", "عنوان المدرسة وخبر معاينة صورة الوقف"),
     (GAZZI_ALEPPO + "#page=157", "حصص البساتين في كفرلاتا"),
     (GAZZI_ALEPPO + "#page=158", "الجفتلك والبياض ومصارف الريع"),
     (GAZZI_ALEPPO + "#page=159", "سنة تحرير الوقفية")],
    "S783 S359 S360", ["G06", "G08", "G15"],
    [("witnesses.html#W177", "الأعيان في الخلاصة والقيود الأقدم"), ("evidence.html#D248", "بطاقة صورة الطبعة")],
)
sayyaf_waqf_access["statusDate"] = REVIEW_DATE
records.append(sayyaf_waqf_access)



from mufti_court_and_school_research import BAHJA_PDF, KAYALI_LETTER, LAND, YEARBOOKS

mufti_court_access = record(
    "A73", "محكمة إدلب · قيد نوري الريحاوي ١١٢ وقيد صالح الصوفي ١١٧", "١٣١٦ و١٣٢١هـ للقيدين",
    "court", "text", "1", "مطبعة النهضة العربية بحلب؛ حافظ سجلات محكمة إدلب الشرعية قيد التعيين",
    "١١٢ لسنة ١٣٢١هـ في سجل نوري أفندي الريحاوي؛ ١١٧ في غرة محرم ١٣١٦هـ في سجل صالح الصوفي",
    "يحيل تصديق الدردري المؤرخ غرة ربيع الأول ١٣٢٦هـ في بهجة الحضرتين إلى السجلين، ويحدد موضوع القيد ١١٢ بتسجيل صورة إرادة سنة ١٣١٣هـ.",
    "قُرئت الطبعة الحلبية وتصديق ذو الفقار في آخرها. بقي رقم المجلد في فهرس الحفظ الحديث وصورة القيدين مطلوبين.",
    "اطلب البحث في سجلات المحكمة الشرعية بإدلب تحت اسمَي النائبين، واطلب صور القيد ١١٢ والقيد ١١٧ وأغلفة مجلديهما مع الهوامش. قابل أختام القيد ١١٢ بملف المشيخة ١٢٨/٩.",
    [(BAHJA_PDF + "#page=27", "حاشية مشجّرات ١٣١٢هـ"),
     (BAHJA_PDF + "#page=70", "القيدان في ص٦٩"), (BAHJA_PDF + "#page=71", "تأريخ تصديق الدردري"),
     (BAHJA_PDF + "#page=72", "تصديق ذو الفقار"), (KAYALI_LETTER + "#page=8", "تاريخ القيد في النقل اللاحق")],
    "S789 S790 S189 S347 S348", ["G05", "G06"],
    [("witnesses.html#W180", "مقابلة سنة القيد"), ("family-mufti.html#mufti-idlib-register", "مسار البحث في سيرة نوري")],
)

mufti_schools_access = record(
    "A74", "مدرستا الكريميّة والشيخ ديب · جداول المعارف", "١٣١٧–١٣٢١هـ، أربعة أعداد",
    "education", "original", "2", "مكتبة إسام، سالنامات نظارة المعارف",
    "D02473؛ ١٣١٧ ص١١١٨–١١١٩، ١٣١٨ ص١٢٦٢–١٢٦٣، ١٣١٩ ص٥٣٨–٥٣٩، ١٣٢١ ص٤٦٣",
    "تثبت الأعمدة أسماء المدرستين والبانيين والمدرّسين وعدد الطلبة. تذكر الأعداد الثلاثة الأخيرة قصبة ريحا.",
    "تعطي الجداول وصف الموقع بصيغه المعاصرة. موضع المبنيين وتاريخ تأسيسهما وبيانات أوقافهما بحاجة إلى وثيقة عقارية أو وقفية.",
    "اطلب فهرس حجج الوقف في أريحا باسمَي الشيخ ديب والكريميّة وصيغة الديبية في نقل مشلح، أو باسمَي الحاج محمد نوري مفتي زاده والحاج أحمد آغا عبد الكريم زاده.",
    [(f"{url}#page={page}", f"{year}هـ · {pages} · {label}")
     for year, pages, url, place_page, people_page in YEARBOOKS
     for page, label in ([(place_page, "الموقع والأسماء"), (people_page, "البناة والمدرّسون")]
                         if place_page != people_page else [(people_page, "الجدول الكامل")])],
    "S791 S647 S648 S116 S75 S932", ["G04", "G05", "G06"],
    [("family-mufti.html#mufti-school-neighbor", "مدرستا الشيخ ديب والكريميّة"), ("witnesses.html#W181", "مقابلة الصفوف"),
     ("witnesses.html#W264", "صيغة الديبية في نقل مشلح")],
)

ariha_land_access = record(
    "A75", "دائرة أريحا · سجلات العقود وانتقال الملكية", "القرن العشرون، وإعلان الأرشفة في كانون الأول ٢٠٢٦",
    "court", "lead", "2", "مديرية المصالح العقارية في إدلب ودائرة أريحا، والمحكمة المختصة لحجج الإرث",
    "رقم المنطقة العقارية والعقار وتاريخ القيد أو اسم المورّث، بحسب نوع الوثيقة",
    "يقدم إعلان المديرية وصولًا إلى وصف المشروع. ويذكر أريحا بين الدوائر التي يجري السعي لإحداث محطات أرشفة فيها.",
    "الأرقام والسنوات المنشورة تخص مدينة إدلب والريف التابع لها في الخبر. تغطية دائرة أريحا ومكان حفظ سلسلتها بحاجة إلى جواب الحافظ.",
    "استعلم عن أقدم سجل عقاري لأريحا ومكان حفظ السجلات الورقية. ابدأ برقم عقار أو اسم مورّث من ورقة عائلية مؤرخة، واطلب صورة القيد بحسب صلاحية الوصول.",
    [(LAND, "تصريح المصالح العقارية لإدلب")], "S792", ["G04", "G05", "G06"],
    [("family-mufti.html#mufti-land-records", "مسار بحث الفروع الحديثة")],
)

for mufti_access in (mufti_court_access, mufti_schools_access, ariha_land_access):
    mufti_access["statusDate"] = REVIEW_DATE
    records.append(mufti_access)



from ruweiha_and_local_research import FURQAN, RUWEIHA, ZAKKAR

ruweiha_houses_access = record(
    "A76", "الرويحة · مخطط الأبنية وصور البيوت المرقّمة", "العصر البيزنطي، دراسة ٢٠١٩",
    "archaeology", "original", "2", "مجلد SANEM 3، دراسة عبد الكريم وليلا المنشورة لدى AVASA",
    "ص٥ و٩ و١١–١٤، الأشكال ٤ و١٠ و١١ و٢١ و٢٦",
    "يعيّن المخطط أرقام مساكن الرويحة ويقابل وصف البيوت ١٧ و١٨ و١٩ وصور زخرفة بيت ٣٣ وعتبة بيت ٧.",
    "يوثق النشر وصفًا سابقًا للتقارير الحديثة. يتطلب تقييم الحالة الحالية مطابقة أرقام البيوت مع جرد الصون.",
    "ابدأ بالشكل ٤ لتعيين أرقام الأبنية ثم راجع وصف كل بيت وصورته. اطلب قائمة الأبنية في المسح الحديث لمعرفة التغيّر في كل موضع.",
    [(RUWEIHA + "#page=38", "وصف البيوت ١٧ و١٨ و١٩"), (RUWEIHA + "#page=44", "مخطط القرية، الشكل ٤"),
     (RUWEIHA + "#page=45", "مدخل ١٨ وواجهة ١٩"), (RUWEIHA + "#page=47", "حنية ٣٣ وعتبة ٧")],
    "S793 S794 S166 S398 S405", ["G15"],
    [("witnesses.html#W182", "المقابلة الأثرية"), ("map.html#L14", "الرويحة في الأطلس")],
)

kafr_lata_date_access = record(
    "A77", "حصن كفرلاتا · خبر سرمين وذكر جبل بني عليم", "القرنان الخامس والسادس الهجريان",
    "manuscript", "text", "2", "بغية الطلب · طبعة سهيل زكار وطبعة الفرقان",
    "طبعة زكار ج١ ص١٣٩ وحاشية ٣ وص٤٢٦–٤٢٧؛ الفرقان ج١ ص٢٧٣، وتعليق (a)",
    "تُظهر الطبعتان اختلاف قراءة تاريخ الخبر، ويحدد تحقيق الفرقان أن التاريخ كان ملحقًا في هامش المخطوط.",
    "قُرئت صورة طبعة زكار والنص الرقمي للفرقان مع تعليقه. بقيت صورة هامش الأصل مطلوبة.",
    "قابل باب سرمين بذكر جبل بني عليم، واطلب صورة الورقة التي تحمل ملحق التاريخ قبل ترجيح القراءة.",
    [(ZAKKAR + "#page=139", "باب سرمين وحاشية زكار"), (FURQAN, "طبعة الفرقان وتعليق الهامش"),
     (ZAKKAR + "#page=426", "ذكر جبل بني عليم"), (ZAKKAR + "#page=427", "خبر أخذ الحصن واستعادته")],
    "S795 S796 S09 S749", ["G10", "G15"],
    [("witnesses.html#W183", "مقابلة التواريخ")],
)

for local_research_access in (ruweiha_houses_access, kafr_lata_date_access):
    local_research_access["statusDate"] = REVIEW_DATE
    records.append(local_research_access)



from kafr_lata_waqf_and_court_research import AWQAF_AR, AWQAF_EN, COURT_FONDS, COURT_GUIDE, JUSTICE

kafr_lata_jerusalem_access = record(
    "A78", "كفرلاثا · سجلّا محكمة القدس ١٠٤ و١٦٠", "١٠٣٠هـ و١٠٧١هـ",
    "court", "text", "1", "سجلات محكمة القدس الشرعية؛ صور ميكروفيلم في أبو ديس ومركز الوثائق بالجامعة الأردنية",
    "السجل ١٠٤ ص١٨٥، ٩ جمادى الأولى ١٠٣٠هـ؛ السجل ١٦٠ ص١٢٣، أوائل شوّال ١٠٧١هـ",
    "تنسب دراسة أشقر وغنايم وقف كفر لاثا التابعة لحلب إلى مبنى قبة الصخرة، وتحيل إلى موضعين من سجلات القدس.",
    "المقروء هو إحالة الدراسة في ص٦٤. بقيت صور السجلين ونطاق ما تصفه كل وثيقة ومقدار الحصة فيها مطلوبًا.",
    "اطلب الفهرس العام للسجلات لتثبيت رقمَي بكرتي الميكروفيلم. ثم اطلب ص١٨٤–١٨٦ من السجل ١٠٤ وص١٢٢–١٢٤ من السجل ١٦٠. "
    "قابل اسم البلدة والمصرف بالتحرير ٣٩٧ وبقيد القرية في الدفاتر الموازية.",
    [(AWQAF_AR + "#page=65", "ص٦٤ وحاشية ١ في الطبعة العربية"), (AWQAF_EN + "#page=74", "ص٧٣ في الترجمة"),
     (COURT_FONDS, "تعريف الرصيد ومواضع حفظ الميكروفيلم"), (COURT_GUIDE, "الفهرس المطبوع لصور الجامعة الأردنية")],
    "S803 S359 S360 S783", ["G06", "G07", "G08"],
    [("witnesses.html#W187", "وقف كفرلاثا وحصة القدس"), ("evidence.html#D259", "بطاقة الصفحة")],
)

ariha_justice_access = record(
    "A79", "محكمة صلح أريحا · جدول قانون السلطة القضائية", "٨ تشرين الأول ١٩٥٣م",
    "court", "original", "2", "مطبعة الجمهورية السورية، نسخة مكتبات الجامعة الأميركية في بيروت",
    "المرسوم التشريعي ١٣٣؛ الجريدة الرسمية ٦٣؛ الجدول ١١، ص٦٠؛ aub_aco004086",
    "يعيّن الجدول مركز محكمة صلح أريحا وناحية أريحا نطاقًا لها، ويستثنيها من نطاق محكمة الصلح بإدلب.",
    "الطبعة تثبت الاختصاص المعلن في ١٩٥٣. مكان حفظ السجلات الورقية والتعديلات اللاحقة يحتاجان إلى تحقيق.",
    "ابدأ من صفحة العنوان وجدول حلب. استعلم من حافظ سجلات محكمة أريحا عن أقدم سجلات الصلح وشروط الاطلاع عليها.",
    [(JUSTICE + "#page=5", "صفحة العنوان وتاريخ المرسوم"), (JUSTICE + "#page=64", "جدول حلب، صفّا إدلب وأريحا")],
    "S804 S792", ["G04", "G15"],
    [("evidence.html#D260", "بطاقة الجدول المنشور"), ("archive-access.html#A75", "دليل مواضع طلب العقود")],
)

for court_research_access in (kafr_lata_jerusalem_access, ariha_justice_access):
    court_research_access["statusDate"] = REVIEW_DATE
    records.append(court_research_access)


from jerusalem_agencies_and_ariha_sewerage import REGISTER_69, REGISTER_149, REGISTER_155, WAQF_PAYMENTS
from jerusalem_index_and_regional_records import REGISTER_69_AGENCY, REGISTER_69_RECEIPT

kafr_lata_waqf_agencies_access = record(
    "A80", "كفرلاثا · محاسبة الوقف ووكالتا الجباية", "٩٩٧–١٠٦٨هـ / ١٥٨٨–١٦٥٨م",
    "court", "text", "1", "سجلات محكمة القدس الشرعية؛ صور ميكروفيلم في أبو ديس ومركز الوثائق بالجامعة الأردنية",
    "القدس ٦٩ ص٧٨ ح٥ وص٩٨ ح١؛ القدس ٦٧ ص١٢٦ ح١؛ القدس ١٤٩ ص١٩٥ ح٢؛ القدس ١٥٥ ص٢٣١ ح٣",
    "تذكر فهارس المحاسبة والوكالات قرية «كفر لانا» وريعها في وقف الصخرة أو الأقصى. أثبت فهرس السجل ٦٩ قبض ١٠٠ سلطاني من ريع القريتين لسنة ٩٩٥هـ في ١٢ صفر ٩٩٧هـ.",
    "المقروء خلاصات وفهارس ودراسة للمقطوع. بقي رسم الاسم ومصرف الحصص في أصول السجلات بحاجة إلى مقابلة.",
    "اطلب صور الصفحات المعيّنة وهوامشها وصفحة عنوان كل سجل. قابل اسم القرية والمصرف والأطراف بالقيدين ١٠٤ و١٦٠، "
    "وميّز المبالغ المشتركة من الحصص المحددة عند المقابلة بتحرير ٣٩٧.",
    [(REGISTER_155 + "#page=108", "جدول الوكالة في فهرس ربايعة"), (REGISTER_155 + "#page=192", "حواشي الفهرس"),
     (REGISTER_69_RECEIPT, "المبلغ في فهرس إرسيكا ص٧٦"), (REGISTER_69_AGENCY, "الوكالة في فهرس إرسيكا ص٩٠"),
     (REGISTER_69, "الفهرس الرقمي للسجل ٦٩"), (REGISTER_149, "فهرس وكالة ١٦٥٤"),
     (WAQF_PAYMENTS, "الدراسة التي تعيّن المقطوع المشترك"), (COURT_FONDS, "رصيد سجلات القدس")],
    "S823 S824 S825 S826 S803 S359 S1119", ["G06", "G07", "G08"],
    [("witnesses.html#W197", "مقابلة المحاسبة والوكالات"), ("archive-access.html#A78", "قيدا ١٠٤ و١٦٠")],
)
kafr_lata_waqf_agencies_access["statusDate"] = REVIEW_DATE
records.append(kafr_lata_waqf_agencies_access)


from mufti_nasim_manuscript import NASIM, NASIM_POST, RAWAS_PAGE

nasim_access = record(
    "A81", "نسيم الصبا لمحمد نوري الأريحاوي · صورة المخطوط", "٢٥ آب ٢٠٢٤م، تاريخ إتاحة الصورة",
    "manuscript", "original", "1", "صورة منشورة عبر قناة الإمام السيد الرواس؛ حافظ الأصل قيد التحقيق",
    "منشور ٣٨١٣؛ ملف من ٢٦ صفحة رقمية؛ الديباجة ص٣، وآخر صفحة مكتوبة ص٢٥",
    "تذكر الديباجة محمد نوري بن مصطفى بن محمد آل المفتي الأريحاوي، وتذكر تلمذته على أبي الهدى الصيادي والمثول بين يديه. وفي الصفحة المقابلة يظهر عنوان الرسالة.",
    "قُرئت الصورة المنشورة. تاريخ النسخ وهوية الناسخ ومقر الأصل بحاجة إلى توثيق.",
    "ابدأ من ص٣ يمينًا لقراءة الاسم، ومن ص١ لقراءة العنوان وعبارة التلمذة. اطلب بيانات الحفظ وصور أي أوراق تملّك أو ختم، ثم قابل اسم الجد مع ملف المشيخة.",
    [(NASIM, "فتح الصورة الخطية"), (NASIM_POST, "بيان الإتاحة المنشور"), (RAWAS_PAGE, "دراسة لقب الرواس وإجازاته")],
    "S829 S830 S831 S925 S926 S767 S189", ["G05"],
    [("family-mufti.html#mufti-nasim-lineage", "ثلاثة أجيال في نص المخطوط"),
     ("witnesses.html#W201", "مقابلة الاسم مع جدول الإفتاء"), ("archive-access.html#A20", "ملف المشيخة ودفاتر المفتين"),
     ("witnesses.html#W259", "لقاء الصيادي وقرينة تاريخ الديباجة")],
)
nasim_access["statusDate"] = REVIEW_DATE
records.append(nasim_access)


from afis_bara_and_land_registers import FIELD as ARIHA_PROPERTY_FIELD, LAND as ARIHA_PROPERTY_STUDY
from afis_bara_and_land_registers import PHILIPS, PHILIPS_DETAIL, PHILIPS_IMAGE

records.extend([
    record(
        "A82", "سجلات أريحا العقارية · الدائرة والنسخة المركزية", "قبل ٢٠١٥ إلى دراسة ٢٠٢٠م",
        "court", "text", "1", "دائرة أريحا ومديرية المصالح العقارية بإدلب؛ إحالة دراسة مجموعة HLP",
        "دراسة حالة إدلب، ص٤١–٤٣؛ تقرير المقابلات في أريحا، شباط ٢٠١٩",
        "تسمّي الدراسة أريحا ضمن مكاتب التوثيق، وتصف وجود نسخ من السجلات الفرعية في المركز. ويسمي تقرير ٢٠١٩ السجل العقاري في مدينة أريحا.",
        "الدراستان تعيّنان الجهات في وقت التوثيق. مدى السجلات وتوافر نسخ أريحا اليوم يتطلبان جوابًا من الحافظ.",
        "اطلب جرد دفاتر أريحا وفهارسها وأقدم سجل متاح وموضع نسخته المركزية. لبحث الإرث، قابل رقم العقار والسجل بحجة حصر الإرث لدى حافظها.",
        [(ARIHA_PROPERTY_STUDY + "#page=41", "مكاتب التوثيق قبل ٢٠١٥"),
         (ARIHA_PROPERTY_STUDY + "#page=43", "وصف مسار النسخ والسجلات"),
         (ARIHA_PROPERTY_FIELD, "شهادة معاملة سنة ٢٠١٩")],
        "S837 S838 S149 S804", ["G04", "G15"],
        [("witnesses.html#W208", "مقابلة الشواهد الثلاثة"), ("archive-access.html#A75", "أرشفة العقود في التصريح الرسمي")],
    ),
    record(
        "A83", "خريطة فيليبس · ريحا والمسطومة وجوار إدلب", "٢٥ تموز ١٩١٨م، ختم النسخة",
        "map", "original", "2", "مكتبة الجمعية الجغرافية الأميركية، جامعة ويسكونسن–ملووكي",
        "AGSL agdm/35006؛ Philips’ Strategical Map of Palestine, Syria and the Sinai Peninsula",
        "Riha وStuma جنوب إدلب، وسرمين إلى الشرق والبارة إلى الجنوب الغربي. تظهر أختام الاستلام والإعارة في هامش اللوحة.",
        "تُقرأ الأسماء على خريطة إقليمية. تبقى تسمية القرى الصغيرة وحدود النواحي بحاجة إلى مقياس أدق.",
        "افتح تكبير قطاع إدلب، ثم قابل اتجاهات الأسماء على لوحة حلب لكيبرت، واطلب ورقتَي إدلب والمعرة ١:٥٠٬٠٠٠ لتعقب المواضع الصغيرة.",
        [(PHILIPS, "صفحة الخريطة لدى المكتبة"), (PHILIPS_IMAGE, "اللوحة وأختامها"), (PHILIPS_DETAIL, "تكبير إدلب وريحا")],
        "S836 S827", ["G15"],
        [("evidence.html#D278", "بطاقة الخريطة"), ("witnesses.html#W207", "مقابلة الخريطتين")],
    ),
])
for new_access in records[-2:]:
    new_access["statusDate"] = REVIEW_DATE


from kafr_lata_sources_and_water_maps import GEOLYON, NAKALA

kafr_lata_cartography = record(
    "A84", "مواقع إدلب الأثرية · ورقة ليون والخرائط الطبوغرافية", "١٩٨٧م، سنة نشر الورقة المفهرسة",
    "map", "catalog", "1", "دار الشرق والمتوسط في ليون؛ النسخة الرقمية المفهرسة في ناكالا",
    "Geolyon 139293، الرف 8.3؛ Nakala 11280/4b905f81؛ مقياس الورقة ١:١٤٠٬٠٠٠",
    "تفهرس البطاقة ورقة المواقع الأثرية بإدلب وتذكر اعتمادها على خرائط طبوغرافية ١:٥٠٬٠٠٠ من سنة ١٩٣٨.",
    "تظهر بيانات الفهرس العامة. صورة الورقة مؤقتًا قيد الإتاحة لدى المستودع الرقمي، والنطاق الجغرافي في الفهرس تقريبي.",
    "افتح صورة الورقة عند عودة المستودع، واطلب من حافظها أرقام الخرائط الطبوغرافية التي استندت إليها. قابل رسم تل لاتا بكفرلاتا على ورقتَي إدلب ومعرة النعمان.",
    [(GEOLYON, "بطاقة ورقة الآثار ومراجعها"), (NAKALA, "معرّف الصورة في ناكالا"),
     (IDLIB_SHEET, "ورقة إدلب لدى جامعة طوكيو")],
    "S842 S476 S827", ["G15"],
    [("archive-access.html#A34", "ورقتا إدلب والمعرة"), ("witnesses.html#W212", "مقابلة مراجع الخرائط")],
)
kafr_lata_cartography["statusDate"] = REVIEW_DATE
records.append(kafr_lata_cartography)

from mufti_leiden_and_ridvan import KYOTO, LEIDEN, LEIDEN_ACCESS, MATLUB, MOSUL, NURANIYYA

records.extend([
    record(
        "A85", "نور الإنصاف · مخطوط لايدن Or. 18.886", "١٩٨٥م للاقتناء، ٢٠١٥م للفهرس",
        "manuscript", "catalog", "1", "مكتبة جامعة لايدن، المجموعات الخاصة",
        "Or. 18.886 (Ar. 5190)، فهرس Jan Just Witkam، المجلد ١٩",
        "يسمّي المدخل أبا الهدى الصيادي، ويسجل احتمال كون النسخة بخطه واقتناء المكتبة لها من فريدريك دي يونغ.",
        "قُرئ قيد الفهرس. محتوى الأوراق ووجود تقريظ محمد نوري فيها يحتاجان إلى صورة.",
        "اطلب صفحة العنوان، والأوراق الأولى والأخيرة، والهوامش والأوراق المضافة. قارن موضع التقاريظ بالصفحتين ٣٩–٤٠ من طبعة الإسكندرية.",
        [(LEIDEN, "مدخل فيتكام Or. 18.886"), (LEIDEN_ACCESS, "طلب الصور من مكتبة لايدن"), NUR_IMAGES[1]],
        "S856 S459 S767", ["G05"],
        [("evidence.html#D289", "بطاقة المخطوط"), ("witnesses.html#W216", "مقابلة المخطوط والمطبوع")],
    ),
    record(
        "A86", "محمد بن سليمان الريحاوي · نسخ وإجازات وآثار مطبوعة", "١١٣٤هـ للشرح في الأزهر، ٢٠٢٤م لإهداء تحقيق فرائد اللآلي",
        "manuscript", "catalog", "2", "دار الكتب المصرية، مكتبات إسطنبول وكيوتو والمكتبة المركزية بالموصل",
        "دار الكتب المصرية ٢٦٣١؛ حكيم أوغلو علي باشا ٣٤٥؛ داماد إبراهيم باشا ٥٥١ و٥٥٢؛ CiNii BA73194400؛ WorldCat 1194810903",
        "يعيّن التحقيق موضع اسم المؤلف وإجازاته وتاريخ فراغه في الأزهر، وتشير الفهارس إلى النورانية وتلخيص نخبة اللآلي.",
        "قُرئت الدراسة والفهارس. صور الإجازات والتملكات في نسخ الشرح لازمة للتحقق من الصلات الأقدم بأريحا.",
        "اطلب لوحة العنوان واللوحة التي تذكر الفراغ والإجازات في نسخة ٢٦٣١. استعلم عن نسخة تحقيق فرائد اللآلي لدى المكتبة المركزية.",
        [(MATLUB + "#page=4", "إحالات مخطوطات الشرح"), (MATLUB + "#page=8", "الفراغ والإجازات"),
         (NURANIYYA, "بطاقة مخطوط النورانية"), (KYOTO, "تلخيص نخبة اللآلي"), (MOSUL, "استلام فرائد اللآلي في الموصل")],
        "S857 S858 S859", ["G05"],
        [("family-mufti.html#mufti-earlier-rihawi", "أعمال محمد بن سليمان"), ("witnesses.html#W217", "مقابلة الأسماء الريحاوية")],
    ),
])
for new_access in records[-2:]:
    new_access["statusDate"] = REVIEW_DATE


from mastuma_korykos_and_survey import CLOUGH, CUBAS_PLAN, ROAD_MAP, SAHIN

records.extend([
    record(
        "A87", "نقوش كوريكوس · ٥٦٣ و٦٤٢ في طبعة قيليقية", "العصور القديمة المتأخرة، ١٩٣١م لسنة الطبعة",
        "archaeology", "text", "1", "Monumenta Asiae Minoris Antiqua؛ جامعة هايدلبرغ؛ Colloquium Anatolicum",
        "MAMA III ص١٨٢ رقم ٥٦٣ وص١٩٢ رقم ٦٤٢؛ Kry 29 وKry 319",
        "تنقل دراسة شاهين الرسم اليوناني من الطبعات. ويحدد مخطط كوباس دياث موضع ٥٦٣ في المدافن الشرقية.",
        "قُرئ النص المنقول والمخطط؛ صور النقشين في موضعيهما مطلوبة لمقابلة الحروف.",
        "اطلب صفحتَي ١٨٢ و١٩٢ من طبعة ١٩٣١ واسأل عن لقطتَي الحجرين. قابل الرسم اليوناني وحاشية فيسل وموقع القرية المقترح.",
        [(SAHIN + "#page=9", "حاشية النصوص اليونانية"), (CUBAS_PLAN, "مخطط موضع ٥٦٣"),
         ("https://epigraphy.packhum.org/text/286457", "قيد النقش ٥٦٣ لدى PHI")],
        "S861 S862 S839", ["G15"],
        [("witnesses.html#W218", "نصوص النسبة ومخطط المقبرة"), ("evidence.html#D284", "شرح تأريخ النقش المحلي")],
    ),
    record(
        "A88", "خرائط الأربعينيات · ورقة حلب–حمص والسلسلة الفرنسية", "١٩٣٩–١٩٤٣م",
        "map", "catalog", "1", "Australian War Memorial؛ تقرير المسح لدى مكتب الحرب البريطاني",
        "LIB54046، الورقة ١، D.R. 449؛ Clough، Army Maps and Survey، ص٨٠ و١٠٣–١٠٤",
        "تثبت البطاقة اعتماد رسم طرق ١٩٤١ على ورقة فرنسية ١٩٣٩. ويشرح تقرير المسح مراحل نشر سلسلتي ١:٥٠٬٠٠٠ و١:٢٠٠٬٠٠٠.",
        "قُرئت البطاقة وصفحات تقرير المسح. تحديد مواضع أريحا على رسم الطرق ينتظر صورته.",
        "اطلب صورة الورقة ١ ومقياسها في الهامش، واستعلم عن رسومات ١:٥٠٬٠٠٠ لشمال سورية. قابل الاسم والموقع بمراجع ورقتي إدلب والمعرة.",
        [(ROAD_MAP, "فهرس ورقة حلب–حمص"), (CLOUGH + "#page=102", "طرق إعداد الخرائط"),
         (CLOUGH + "#page=126", "مقاييس الخرائط المستخرجة من الصور الجوية")],
        "S866 S865 S849 S109 S842", ["G15"],
        [("witnesses.html#W220", "مقارنة سلاسل المسح"), ("archive-access.html#A84", "مرجع خرائط سنة ١٩٣٨")],
    ),
])
for new_access in records[-2:]:
    new_access["statusDate"] = REVIEW_DATE

from mufti_gotha_and_aari import BIBLIOGRAPHY, DE_LUCA, GOTHA_ACCESS, GOTHA_CATALOGS, MOLLER, SAKHAWI
from mufti_pertsch import PERTSCH_26, PERTSCH_317, PERTSCH_318, PERTSCH_494, PERTSCH_495

records.extend([
    record(
        "A89", "غوتا · الحدائق البديعية وناسخها إبراهيم العاري", "٢٥ جمادى الآخرة ١١٣٠هـ، تاريخ النسخ في فهرس برتش",
        "manuscript", "catalog", "1", "مكتبة أبحاث غوتا، مجموعة المخطوطات الشرقية",
        "Ms. orient. A 2792؛ مولر ٦٤٦ ص٢٥٢؛ سيتسن الحلبي ٢٩٢؛ برتش ج٤ ص٤٩٤–٤٩٥",
        "تطابق الأرقام الثلاثة في مدخل برتش. يسمّي إبراهيم العاري ويصفه بالمفتي، ويذكر ١٣٩ ورقة.",
        "قُرئت صفحات الفهرسين. تبقى صورة الخاتمة والقيود المحيطة بها مطلوبة للتحقق من صيغ الاسم والبلدة والتاريخ.",
        "اطلب ورقة العنوان والأوراق الأخيرة من النسخة ٢٧٩٢ والورقة التي تحمل الفراغ من الجزء الأول. يشير برتش إلى تمزّق نصف الورقة الأخيرة.",
        [(PERTSCH_494, "ص٤٩٤، مطابقة أرقام الحفظ"), (PERTSCH_495, "ص٤٩٥، اسم الناسخ وتاريخ النسخ"),
         (MOLLER, "صورة المدخل ٦٤٦"), (GOTHA_CATALOGS, "فهارس المكتبة الحافظة"), (GOTHA_ACCESS, "خدمة طلب الصور")],
        "S882 S868 S869 S174 S711", ["G05"],
        [("evidence.html#D303", "بطاقة مدخل برتش"), ("witnesses.html#W222", "مقابلة الاسم والوظيفة")],
    ),
    record(
        "A90", "حاشية العاري · النسخ وتملك الدجاني وإحالة فرحات", "١٧٢٠م لنسخة فرحات، و١٣٢٠هـ لقيد التملك",
        "manuscript", "text", "2", "جامعة الإمام ومركز الملك فيصل والمكتبة الأحمدية والمكتبة الملكية الدنماركية",
        "جامعة الإمام ٣٣٢٥؛ مركز الملك فيصل ١١٢٩١؛ تونس ٤٢٢٦ و١٧٥٥؛ كوبنهاغن Cod. Arab. 194، ورقتا ٧٠ظ–٧١و",
        "قُرئت بيانات النسختين ووصف التملك في تحقيق السخاوي، وإحالة دي لوكا إلى موضع ذكر الحاشية عند فرحات.",
        "صورة خاتمة ٣٣٢٥ متاحة في التحقيق. تحتاج ورقة تملك الدجاني ولفظ الإحالة في مخطوط فرحات إلى صورة واضحة.",
        "اطلب وجه ورقة العنوان والخاتمة من ٣٣٢٥. قابل موضع ذكر الحاشية في كوبنهاغن بنصها، وراجع مقدمتي تحقيقَي منية الراغب.",
        [(SAKHAWI + "#page=65", "وصف التملك والنسخة الثانية"), (SAKHAWI + "#page=69", "صورة الخاتمة"),
         (DE_LUCA, "ص٤٧٦، إحالة فرحات"), (BIBLIOGRAPHY, "تحقيقا منية الراغب")],
        "S870 S872 S871 S711", ["G05"],
        [("evidence.html#D295", "الحاشية في أصل جامعة الإمام"), ("witnesses.html#W223", "مقابلة تداول النص")],
    ),
])
for new_access in records[-2:]:
    new_access["statusDate"] = REVIEW_DATE

from mastuma_bell_and_ruj import BELL_ARCHIVE, BELL_BOOK, BELL_BOOK_IMAGE, BELL_IMAGE, THESIS_REFERENCE

records.extend([
    record(
        "A91", "حجة المؤيد شيخ · ملحق رسالة فهمي عبد العليم", "٨٢٣هـ للحجة، ١٩٨٨م للمناقشة",
        "waqf", "text", "1", "المكتبة المركزية لجامعة القاهرة بحسب الإحالة المنشورة سنة ١٩٩٨",
        "فهمي عبد العليم رمضان، العمارة الإسلامية بمصر في عصر السلطان المؤيد شيخ، دكتوراه ١٤٠٨هـ، ص١٧٣–٢٧٩",
        "تحدد مجلة سَمْت صفحات نشر الحجة ٩٣٨ في ملحق الرسالة. وتعيّن حاشية غارسيا بينيا المكتبة المركزية بجامعة القاهرة. وفي دراسة لوازو يرد بند أريحا المرجّح في الأسطر ٤٣٠–٤٣٥.",
        "قُرئت صورتا الإحالتين إلى الحفظ والنشر. وفي كتاب المؤلف لسنة ٢٠٠٣ تجاوزت ص١٣٦ الأسطر ٣٤٥–٤٨٠ الخاصة بأوقاف الشام، وفق ملاحظة ص٢٤٦. ويتطلب ملحق الرسالة فحص نسخته.",
        "ابحث في فهرس المكتبة المركزية بعنوان الرسالة واسم الباحث وسنة المناقشة. اطلب صفحات الملحق وصورة الأسطر ٤٣٠–٤٣٥ من أصل الحجة.",
        [(THESIS_REFERENCE, "ص٢٥٠ من مجلة سَمْت"),
         ("https://revistas.ucm.es/index.php/ANHA/en/article/download/ANHA9898110011A/31486/32647#page=10",
          "المكتبة المركزية في الحاشية ٢٥"),
         ("https://archive.org/download/fnn03/fnn259.pdf#page=248", "ملاحظة نطاق أوقاف الشام في طبعة ٢٠٠٣")],
        "S876 S1086 S224 S112 S1095", ["G07"],
        [("archive-access.html#A15", "حجة ٩٣٨ وإحالاتها"), ("witnesses.html#W370", "مقابلة إحالات النشر والحفظ"),
         ("evidence.html#D455", "موضع التجاوز في طبعة ٢٠٠٣")],
    ),
    record(
        "A92", "ضريح بيزوس · لقطة بيل وطبعة ١٩٠٧", "٢٣ آذار ١٩٠٥م للتصوير، ١٩٠٧م للنشر",
        "archaeology", "original", "1", "مكتبة جامعة نيوكاسل؛ نسخة غوتنبرغ من طبعة نيويورك",
        "GB/3/1/2/1/216، B_216؛ Dutton 1907، ص٢٥٢–٢٥٤؛ اللوحة ١٢١ في العرض الرقمي",
        "تتطابق القبة وفتحتها والجدار والركام والغصن في صورة الأرشيف ولوحة الكتاب.",
        "قوبلت الصورتان. تعيين زمن أي تغيّر في حالة البناء يحتاج إلى صورة لاحقة مؤرخة ومأخوذة من زاوية مماثلة.",
        "افتح الصورة الأرشيفية والصورة المطبوعة وقابل تفاصيل القبة والجدار. اطلب من الحافظ تكبير اللقطة إذا احتاج التحقيق إلى قراءة الوصلات الحجرية.",
        [(BELL_ARCHIVE, "بطاقة B_216"), (BELL_IMAGE, "صورة الحافظ"), (BELL_BOOK, "اللوحة في كتاب بيل"), (BELL_BOOK_IMAGE, "صورة الطبعة")],
        "S878 S879 S354", ["G15"],
        [("evidence.html#D300", "بطاقة لقطة الضريح"), ("witnesses.html#W228", "مقابلة الصورتين")],
    ),
])
for new_access in records[-2:]:
    new_access["statusDate"] = REVIEW_DATE

records.append(record(
    "A93", "غوتا · منية الراغب وشرح أم البراهين لعبد الرحمن العاري", "١٠٧٩ و١١٠٢هـ لمنية الراغب في الفهرس",
    "manuscript", "catalog", "2", "مكتبة أبحاث غوتا، مجموعة المخطوطات الشرقية",
    "Ms. orient. A 339 (مولر ٥٠١ و٥٢٢؛ سيتسن الحلبي ٥٢٨)؛ Ms. orient. A 679 (مولر ٩٠/١؛ سيتسن الحلبي ٢٦٦/١)",
    "قُرئ في وصف ٣٣٩ تبييض منية الراغب سنة ١٠٧٩هـ ونسخة بخط المؤلف مؤرخة بـ١١٠٢هـ. يذكر وصف ٦٧٩ نسبة المؤلف إلى أريحا وسكنه حلب.",
    "تاريخ النسخ ونسبة الخط من وصف الفهرس. صور العنوان والمقدمة والخاتمة مطلوبة.",
    "اطلب عنوان وخاتمة ٣٣٩ والورقتين ٦ و٣٢ وما بعدهما لفحص النقص، وعنوان ٦٧٩ ومقدمته وقيد التملك إن وُجد.",
    [(PERTSCH_317, "ص٣١٧، مدخل منية الراغب"), (PERTSCH_318, "ص٣١٨، وصف النسخة"), (PERTSCH_26, "ص٢٦، شرح أم البراهين"),
     (GOTHA_ACCESS, "خدمة طلب الصور")],
    "S883 S884 S870 S711", ["G05"],
    [("family-mufti.html#mufti-pertsch-aari", "القراءة في ملف الأسرة"), ("witnesses.html#W230", "مقابلة الفهرس والتحقيق")],
))
records[-1]["statusDate"] = REVIEW_DATE

from kerkh_photo_and_road import BAUDA_COMMONS, BAUDA_HAL, LARUZ_COMMONS, UNESCO_BAUDA

records.append(record(
    "A94", "المعهد الفرنسي · لقطة ١٩٣٨ المفهرسة باسمَي عين لاروز وبعودا", "٢٦ آذار ١٩٣٨م",
    "map", "original", "2", "مجموعة المعهد الفرنسي للشرق الأدنى في HAL؛ نسخة متاحة في ويكيميديا",
    "IFPO 22663؛ HAL hal-02521097 وhal-02521195",
    "قوبلت نسختا الصورة بالحجم الكامل. يظهر المشهد نفسه في البطاقتين، والإحداثية التقريبية أقرب إلى نقطة بعودا المرجعية.",
    "تمت مقابلة المشهد، وتعيين المعالم وموضع التصوير يحتاج شاهدًا مستقلًا.",
    "قابل الصورة مع مخططات بعودا واللقطات الميدانية ومع بطاقة الحافظ الأصلية. تُراجع صور ١٩٣٥ كسلسلة مستقلة.",
    [(LARUZ_COMMONS, "بطاقة عين لاروز"), (BAUDA_COMMONS, "بطاقة بعودا"), (BAUDA_HAL, "بطاقة الحافظ لبعودا"),
     (UNESCO_BAUDA, "نقطة بعودا في قائمة اليونسكو")],
    "S300 S889 S90 S26 S342", ["G15"],
    [("evidence.html#D309", "الشاهد المصوّر"), ("witnesses.html#W234", "مقابلة النسختين")],
))
records[-1]["statusDate"] = REVIEW_DATE

from bauda_register_and_road import BAUDA_MAP, BAUDA_PLAN, BAUDA_RECORD

bauda_photo_access = next(entry for entry in records if entry["id"] == "A94")
bauda_photo_access["links"].append((BAUDA_PLAN, "مخطط بعودا في ملف الترشيح، اللوحة ٨٤"))
bauda_photo_access["limit"] = "قوبل المشهد العام بالمخطط. تبقى مطابقة عناصر العمارة ونقطة التصوير بحاجة إلى معاينة أدق."
records.append(record(
    "A95", "اليونسكو · رسم المتنزّه الرابع في جبل الزاوية", "إدراج ٢٠١١؛ معاينة الرسم ٢٠٢٦",
    "map", "original", "2", "مركز التراث العالمي ومنصة UNESCO Sites Navigator",
    "1348-004؛ مضلع السجل 14038؛ ملف الترشيح ص٨٠ وص٨٣",
    "المساحة المدرجة ٣٬٢٠٠ هكتار. مساحة الرسم المحسوبة نحو ٣٬٥٥٠ هكتارًا. ينشر ملف الترشيح مخطط قرية بعودا على حدة.",
    "مساحة الرسم المنشور تخص المتنزّه كاملًا، ويحتاج اختلافها عن رقم الإدراج إلى مقابلة الخريطة المعتمدة.",
    "افتح طبقة المكوّن وحدد 1348-004. قابل حدوده بخريطة الإدراج؛ قارن مخطط قرية بعودا في ص٨٣ بصورة ١٩٣٨.",
    [(BAUDA_RECORD, "الرسم الرقمي وحقول المساحة"), (BAUDA_MAP, "خريطة اليونسكو التفاعلية"), (BAUDA_PLAN, "خطة قرية بعودا")],
    "S896 S892 S26", ["G15"],
    [("witnesses.html#W239", "مقارنة مساحتي المتنزّه"), ("archive-access.html#A94", "لقطة ١٩٣٨")],
))
records[-1]["statusDate"] = REVIEW_DATE

from mufti_copyists_and_mandate import (
    AHLWARDT, JUNDI, MANDATE_APPEALS, MANDATE_BULLETIN, MANDATE_DECREES,
    NANTES_JUSTICE, NANTES_OVERVIEW, NANTES_WAQF,
)

records.extend([
    record(
        "A96", "برلين · خاتمة شرح الدرة الدرية للعاري", "١١١٣هـ للتبييض و١١١٤هـ للنسخ",
        "manuscript", "original", "2", "مكتبة الدولة ببرلين؛ صورة في تحقيق أحمد الجندي",
        "ألوارت ٦٤٩٧؛ Pm. 256؛ ٣٧ظ؛ الجندي ص٧١–٧٢ وص٧٧",
        "قُرئ اسم الناسخ عثمان بن الحاج نعمة بن حمزة واسم من نُسخت له، السيد فتحي.",
        "تحتاج هوية السيد فتحي وموضع النسخ إلى قرائن أخرى.",
        "اطلب الورقة ٣٧ظ وأوراق التملك، وقابل رقم المدخل ٦٤٩٧ والرمز Pm. 256 برقم الحفظ المتداول اليوم.",
        [(AHLWARDT, "فهرس ألوارت ص٢٦"), (JUNDI, "التحقيق وصورة الخاتمة")],
        "S901 S711", ["G05"], [("witnesses.html#W242", "مقابلة الخاتمة بالفهرس")],
    ),
    record(
        "A97", "نانت · سجلات القضاء والأوقاف في عهد الانتداب", "١٩٢٢–١٩٤٧م، نطاق المواد المعنيّة",
        "court", "catalog", "2", "أرشيف وزارة الخارجية الفرنسية في نانت؛ المكتبة الدبلوماسية الرقمية",
        "1SL/202/8–10؛ 1SL/250/38؛ 1SL/251/1–18؛ القرار ١٨٨٣ ورسالة ٣٠٢١",
        "يقود القرار ١٨٨٣ إلى طعون الغرفة الأولى لمحكمة النقض السورية. وتدل رسالة ٣٠٢١ على مسار فرز سجلات الرقابة على الأوقاف سنة ١٩٤٤.",
        "أوراق جناردي تخص الإشراف على الأوقاف. قيد القاضي مظهر وحجة وقف المدرسة أو الزاوية بحاجة إلى معاينة.",
        "افتح نشرات ١٩٢٣ وسلسلة القرارات. ابحث في طعون المحاكم الشرعية عن جسر الشغور وإدلب والمعرة، واستعلم عن سجل نقل وثائق الأوقاف إلى سوريا.",
        [(MANDATE_BULLETIN, "فهرس النشرة لسنة ١٩٢٣"), (MANDATE_APPEALS, "صورة قرار الطعون الشرعية"),
         (MANDATE_DECREES, "أصول القرارات ١٩٢٢–١٩٢٣"), (NANTES_JUSTICE, "فهرس ملفات القضاء"),
         (NANTES_WAQF, "أوراق جناردي"), (NANTES_OVERVIEW, "دليل الترحيل والحفظ")],
        "S903 S904 S905 S720 S650", ["G05", "G06"],
        [("witnesses.html#W243", "مظهر في المصادر"), ("family-mufti.html#mufti-mazhar-mandate", "متابعة القضاء والأوقاف")],
    ),
])
for access in records[-2:]:
    access["statusDate"] = REVIEW_DATE

from diet_baths_and_land import BATH_CATALOG, BATH_BOOK, GHAZZI_DATE, GHAZZI_SECOND, GHAZZI_WAQF

records.extend([
    record(
        "A98", "المدرسة الرضائية · البستان المعروف بالريحاوي", "١١٤٢–١١٤٣هـ",
        "waqf", "text", "2", "مكتبات جامعة نيويورك والجامعة الأميركية في بيروت؛ طبعة المارونية",
        "نهر الذهب ج٢ ص١٥٩ و١٦٣–١٦٤، الملف ص١٦٥ و١٦٩–١٧٠",
        "تسمي خلاصة الغزي نعمة الله الريحاوي وتصف حدود البستان، وتؤرخ الوقفيتين بغرة ذي القعدة ١١٤٢هـ وغرة محرّم ١١٤٣هـ.",
        "المتاح صورة خلاصتَي الغزي. تسلسل الملكية وتفاصيل الحصص والنسب تحتاج إلى الأصول.",
        "اطلب حجج وقف عثمان باشا للمدرسة الرضائية في التاريخين، وراجع سجلات بيع البستان والجزيرة والطاحون قبل الوقف.",
        [(GHAZZI_WAQF, "اسم المالك السابق وحدود البستان"), (GHAZZI_DATE, "تاريخ الوقفية الأولى"),
         (GHAZZI_SECOND, "نص خلاصة الوقفية الثانية")],
        "S911 S20", ["G05", "G06"], [("witnesses.html#W248", "مقابلة الوقفيتين")],
    ),
    record(
        "A99", "حمّام البارة · أشكال التعديل ومقطع الفرن", "٢٠٠٨–٢٠١٠م لمواسم الحفر",
        "archaeology", "catalog", "2", "المعهد الفرنسي للشرق الأدنى والمعهد الفرنسي للآثار الشرقية",
        "شاربانتييه، Les bains d’al-Bāra، ص٤٦٥–٤٩٤، ولا سيما ٤٩٠–٤٩١ والأشكال ١٦ و١٧ و١٩",
        "تعيّن مقارنة دراستَي ماريشال صفحتَي المخطط ومقطع الفرن وتكشف اختلاف رقم شكل المخطط الإسلامي.",
        "قُرئت إحالتا ماريشال وفهرس الناشر. يلزم الاطلاع على أشكال الدراسة الأصلية لتحديد وجه الاختلاف.",
        "اطلب ص٤٧٥–٤٨٠ لقراءة تأريخ المراحل وص٤٩٠–٤٩١ لمقابلة الأشكال الثلاثة.",
        [(BATH_CATALOG, "فهرس الفصل لدى المعهد الفرنسي"), (BATH_BOOK, "وصف المراحل ومقطع الفرن عند ماريشال")],
        "S907 S893", ["G10", "G15"], [("witnesses.html#W245", "مقابلة الإحالات")],
    ),
])
for access in records[-2:]:
    access["statusDate"] = REVIEW_DATE

from waqf_catalogues_and_rouj import WAQF_CASES, WAQF_CATALOGUE

records.append(record(
    "A100", "المدرسة الرضائية · مجلد الوقفيات وتقرير القضايا", "١٧٢٩–١٧٣٩م للوقفيات؛ ١٩٣٩م لتقرير القضايا",
    "waqf", "catalog", "2", "دار الوثائق الرقمية التاريخية، حلب",
    "النص الكامل لمجموعة وقفيات عثمان باشا آل يكن، ١١٦ صفحة؛ فتح الله صقّال، قضايا وقف العثمانية، ١٩٣٩",
    "تصف الدار ست عشرة وقفية وتعيّن كتابًا لاحقًا عن قضايا العقارات الموقوفة أمام المحاكم السورية المختلطة.",
    "المتاح وصف المجلّدين. رقم صفحتي الحجتين وورود البستان في تقرير القضايا يحتاجان إلى فحص النص المصوّر.",
    "اطلب صور الحجتين في غرة ذي القعدة ١١٤٢هـ وغرة محرّم ١١٤٣هـ مع الغلاف والترقيم. وابحث في تقرير صقّال عن بستان الخوجكي أو الريحاوي وجسر المعزة والجزيرة والطاحون.",
    [(WAQF_CATALOGUE, "فهرس مجلد الوقفيات"), (WAQF_CASES, "فهرس تقرير صقّال")],
    "S919 S920 S911", ["G05", "G06"],
    [("archive-access.html#A98", "خلاصتا الغزي بالصفحات"), ("witnesses.html#W254", "مقابلة الفهرسين بالخلاصة")],
))
records[-1]["statusDate"] = REVIEW_DATE

from serjilla_kafartab_and_school_archives import NANTES, YALE, YALE_COLLECTION
from serjilla_yaqubi_and_mufti_books import BURHANI_FILE, BURHANI_NOTICE, SARKIS_AUTHOR, SARKIS_NOTE
from burhani_print import BURHANI_REVIEW_DATE

records.append(record(
    "A101", "ييل ونانت · الجريدة الرسمية لسنة ١٩٣٧", "١٩٣٧م، سنة العدد المطلوب",
    "petition", "catalog", "2", "مكتبة ييل؛ أرشيف نانت؛ الأرشيف العسكري الفرنسي",
    "العدد ٤، ص٦٠–٦٢؛ AMEEL؛ FR MAE 1SL/250 ص٤٣؛ GR 4 H 172/1",
    "تضم ييل سلسلة الجريدة وتعرض طلب الصور أثناء نقل المجموعة الرقمية. ويصف فهرس نانت دليل تشريعات ١٩٣٤–١٩٣٧، ويحفظ الأرشيف العسكري ملف أعداد النصف الأول من ١٩٣٧.",
    "قوبلت أوصاف الفهارس مع إحالة إعادة النشر. صورة الصفحات وتاريخ القرار وصيغة تكليف مقبولة حلبي بحاجة إلى معاينة.",
    "اطلب العدد ٤ ورأسه وص٦٠–٦٢ من الجريدة الرسمية للجمهورية السورية لسنة ١٩٣٧، وابحث في دليل نانت عن قرار المدارس الأولية. تعرض صفحة ييل عنوان مراسلة طلب الصور.",
    [(YALE, "بيان طلب مواد مجموعة ييل"), (YALE_COLLECTION, "تعريف مجموعة الجريدة لدى ييل"), (NANTES, "فهرس دليل التشريعات في نانت")],
    "S953 S954 S309 S307", ["G06", "G15"],
    [("archive-access.html#A32", "قيد الملف لدى الأرشيف العسكري"), ("witnesses.html#W280", "مقارنة الفهارس وإعادة النشر")],
))
records[-1]["statusDate"] = REVIEW_DATE

records.append(record(
    "A102", "الحكم البرهاني · صورة أصل الطبعة", "١٣١٣هـ / ١٨٩٥–١٨٩٦م، سنة الطبع",
    "education", "original", "1", "مكتبة السليمانية في إسطنبول؛ تكايا–حسيب أفندي بحسب بطاقة النسخة",
    "Tekkeler–Hasip Ef.، Eski Kayıt No. 387؛ منشور الملف ٣٣٧٥",
    "قُرئ رسم محمد مظهر آل المفتي والمطبعة العمومية بمصر سنة ١٣١٣هـ في العنوان، والاسم نفسه في ص٢. آخر صفحة مطبوعة ص٣٩.",
    "الرقم ٣٨٧ هو القيد القديم على البطاقة. هوية المؤلف في قيود القضاء وأصول الرسالتين تحتاج إلى وثائق إضافية.",
    "تظهر بطاقة المكتبة والعنوان في صورة PDF رقم ١، والتصدير في الصورة ٢، وص٨–٩ في الصورة ٥، والرسالتان وجواباهما في الصورتين ١٠ و١٣، والخاتمة في الصورة ٢٠.",
    [(BURHANI_FILE, "منشور ملف الطبعة"), (BURHANI_NOTICE, "وصف النسخة"),
     (SARKIS_AUTHOR, "مدخل المؤلف عند سركيس"), (SARKIS_NOTE, "الحاشية في ترجمة الطويراني")],
    "S991 S992 S960 S961 S720 S20", ["G05"],
    [("evidence.html#D381", "صفحة العنوان وبطاقة المكتبة"), ("evidence.html#D382", "مواضع الرسالتين والجوابين"),
     ("witnesses.html#W305", "مقابلة المطبوع بأدلة الأسرة")],
))
records[-1]["statusDate"] = BURHANI_REVIEW_DATE

from serjilla_archives_and_qawl import MOM_FIGURE, MOM_HOLDINGS, QAWL_FAMILY, QAWL_IMPRINT, QAWL_PASSAGE, QAWL_RECORD

records.extend([
    record(
        "A103", "دار الشرق والمتوسط · ملفات حفر سرجيلا ورويحة والبارة", "١٩٨٨–٢٠١١م، فترة الوثائق المذكورة",
        "archaeology", "catalog", "2", "دار الشرق والمتوسط في ليون؛ المعهد الفرنسي للشرق الأدنى؛ مختبر أرخيميد",
        "Archimède 2، ٢٠١٥، ص٢٦ و٢٨؛ رصيد البعثة الأثرية السورية الفرنسية لشمال سوريا",
        "يعيّن وصف إدارة الرصيد دار الشرق والمتوسط لحفظ وثائق العمل الميداني للقرى الثلاث، ويذكر جزءًا من أرشيف تات لدى المعهد الفرنسي للشرق الأدنى.",
        "قُرئ وصف الحفظ ورُوجع رسم منزل من سرجيلا. أرقام حفظ ملفات البيوت والمعاصر تنتظر جرد البعثة.",
        "اطلب فهرس وثائق موسم ١٩٩٢ في سرجيلا ومخطط البيت ١٨ وتحديد موقع المعصرة، ثم قارنها بمخطط المعاصر الكبيرة.",
        [(MOM_HOLDINGS, "ص٢٦، وصف الحفظ"), (MOM_FIGURE, "ص٢٨، رسم منزل في سرجيلا")],
        "S966 S967 S948 S957", ["G10", "G15"],
        [("witnesses.html#W288", "مقابلة مواضع الصور والوثائق"), ("witnesses.html#W282", "شواهد معاصر سرجيلا")],
    ),
    record(
        "A104", "القول الفصل · صورة طبعة مكتبة قطر الوطنية", "١٣١٣هـ / ١٨٩٥–١٨٩٦م، سنة الطبع",
        "education", "original", "2", "مكتبة قطر الوطنية، مجموعة التراث",
        "QNL:00018932؛ BP188.9 .T89 1895؛ صور العارض ٥ للعنوان و٣٠ لص٢٦ و٤٠ لص٣٦",
        "تحفظ المكتبة صورة طبعة المطبعة العمومية بمصر التي تسمي حسن حسني باشا الطويراني مؤلفًا.",
        "قُرئت صفحة العنوان وص٢٦ وص٣٦–٣٧، وقوبلت بص٨–٩ من الطبعة المعاينة للحكم البرهاني. أصول خطوط آل المفتي المذكورة في ص٢٦ قيد البحث.",
        "ابدأ بص٢٦ لتحديد سياق ذكر خطوط آل المفتي. ابحث عن أصل الخطوط أو نقل قديم يذكر أصحابها وتواريخها.",
        [(QAWL_RECORD, "سجل المكتبة وعارضها"), (QAWL_IMPRINT, "صورة صفحة العنوان"),
         (QAWL_FAMILY, "صورة ص٢٦، ذكر آل المفتي"), (QAWL_PASSAGE, "صورة ص٣٦")],
        "S970 S971 S974 S991 S960 S961", ["G05"],
        [("witnesses.html#W291", "مقابلة موضع النصين"), ("archive-access.html#A102", "مسار نسخة الحكم البرهاني")],
    ),
])
for archive_record in records[-2:]:
    archive_record["statusDate"] = REVIEW_DATE

from serjilla_latmin_and_post import ACSAD_LIBRARY, FOX_CHERRIES, REVIEW_DATE as POST_REVIEW_DATE, STATISTICS
from nafahat_and_press_collations import ACSAD_TABLE
from idlib_court_and_national_cherries import CBS2018, CBS2019

records[-1]["statusDate"] = POST_REVIEW_DATE

records.append(record(
    "A105", "أكساد · المجموعة الإحصائية الزراعية السورية", "٢٠١٧م، السنة في عنوان المجموعة",
    "population", "catalog", "2", "مكتبة أكساد؛ وزارة الزراعة والإصلاح الزراعي السورية", "GE34",
    STATISTICS,
    "قُرئ الفهرس. صفحة الكرز في النسخة وأساس إحالة التقرير إلى ٢٠١٧–٢٠١٨ قيد البحث.",
    "اطلب الغلاف وصفحة بيانات النشر وجدول مساحة الكرز والأشجار والإنتاج لمحافظة إدلب. قابل سنة البيانات ووحدات القياس بجدول الخارطة الاستثمارية.",
    [(ACSAD_LIBRARY, "فهرس أكساد، رقم GE34"), (FOX_CHERRIES, "التقرير الذي أشار إلى المجموعة"),
     (ACSAD_TABLE, "صف إدلب في الخارطة الاستثمارية")],
    "S998 S997 S990", ["G15"],
    [("witnesses.html#W310", "مقارنة رقم المساحة ومصادره")],
))
records[-1]["statusDate"] = POST_REVIEW_DATE

records.append(record(
    "A106", "المكتب المركزي للإحصاء · بيانات الكرز في سورية", "٢٠١٧–٢٠١٨م، سنوات البيانات المقابلة",
    "population", "original", "2", "المكتب المركزي للإحصاء؛ لقطات الأرشيف الشبكي",
    "فصل ٤؛ TAB23-4.XLS وTAB24-4.XLS وTAB25-4.XLS في مجموعتَي ٢٠١٨ و٢٠١٩",
    "قُرئت صفوف الكرز في جداول مساحة الأشجار وعددها وإنتاجها، وتطابقت القيم المنشورة لسنة ٢٠١٧ بين المجموعتين.",
    "تغطي الجداول إجمالي سورية. مصدر صف محافظة إدلب يُتابع في قيد أكساد GE34.",
    "افتح حزمة الإصدار المطلوب، ثم فصل الزراعة، وابحث عن صف Cherries في الأوراق الثلاث. لاحظ أن الوحدات مقدّرة بالآلاف.",
    [(CBS2018, "حزمة المجموعة الإحصائية ٢٠١٨"), (CBS2019, "حزمة المجموعة الإحصائية ٢٠١٩")],
    "S1007 S1008 S990 S998", ["G15"],
    [("witnesses.html#W315", "مقابلة الأرقام والنطاق"), ("archive-access.html#A105", "قيد طلب جدول المحافظة")],
))
records[-1]["statusDate"] = POST_REVIEW_DATE


from press_covers_and_mandate_records import FR_DISTRICTS, FR_PHONE, REVIEW_DATE as MANDATE_REVIEW_DATE

nuri_personnel = next(item for item in records if item["id"] == "A21")
nuri_personnel["request"] = (
    "تذكر إسام في إعلان ١٨ كانون الأول ٢٠٢٦ إمكان طلب نسخ رقمية للبحث الأكاديمي بعد تحديد الرموز المرجعية. "
    "يُذكر الملف 128/9 ورقم القيد 1618، وتُطلب ورقة الأحوال وأوراق التولية المتصلة به. "
    "تُطلب صورة تذكرة الترفيع بجميع الهوامش من الأرشيف العثماني."
)
nuri_personnel["links"].append((
    "https://www.isam.org.tr/haberler/aile-tarihi-ve-soy-arastirmalari-hakkinda-bilgilendirme",
    "بيان إسام عن طلب نسخ الوثائق للبحث الأكاديمي",
))
nuri_personnel["statusDate"] = MANDATE_REVIEW_DATE

records.append(record(
    "A107", "الانتداب الفرنسي · المعرة وإدلب والهاتف", "١٩٢٨–١٩٣٠م، نطاق علبتين؛ فهرس المواضع بلا تاريخ",
    "petition", "catalog", "2", "الأرشيف الدبلوماسي الفرنسي، رصيد الانتداب السوري اللبناني",
    "FR MAE 1SL/1V/1593/I، 1593/J، 1588",
    "يفهرس 1593/I أقضية سنجق حلب ومنها المعرة وإدلب، و1593/J فهرس مواضع حلب بالعربية، و1588 مشروع اتفاقية الهاتف.",
    "تُقرأ الإحالات من الفهرس. يحتاج تعيين أريحا وخدماتها إلى أصل ملفات القضاءين ومشروع الاتفاقية.",
    "اطلب ملفات المعرة وإدلب في 1593/I، وفهرس حلب العربي في 1593/J، ومشروع الهاتف في 1588 وملاحقه التي تسمي المراكز إن وجدت.",
    [(FR_DISTRICTS, "ص٤–٥، ملفات القضاءين وفهارس المواضع"), (FR_PHONE, "ص٣، مشروع الهاتف"),
     (FRENCH_INVENTORY, "فهرس خرائط الانتداب وسجلات المسح")],
    "S1039 S1040 S1032 S1025 S996", ["G06", "G15"],
    [("witnesses.html#W335", "مقابلة الإحالات"), ("witnesses.html#W329", "تأريخ طريق المعرة وأريحا")],
))
records[-1]["statusDate"] = MANDATE_REVIEW_DATE
