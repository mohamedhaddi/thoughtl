#!/usr/bin/env python3
"""Builds the thoughtl About pages (English and Arabic) from one template.
Usage: python3 build.py OUT_DIR [--preview]
--preview adds the body-font picker and writes links with index.html so the
pages also work where folders don't resolve to index.html."""
import json, sys, html, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import logo
from inside import INSIDE_JS

OUT = pathlib.Path(sys.argv[1]); PREVIEW = '--preview' in sys.argv
SITE = 'https://thoughtl.com'
E = html.escape

EN = dict(
  lang='en', dir='ltr', path='/about/', depth='../',
  title='About thoughtl · Senior Shopify developer on a monthly retainer',
  desc='thoughtl is the company of Mohamed Haddi, a senior Shopify developer who joins brands on a monthly retainer to build and look after their store: themes, apps, cart and checkout, speed and accessibility.',
  og='One senior Shopify developer who learns your store and stays with it, month after month.',
  skip='Skip to content', home='thoughtl home',
  nav=[('#me','About me'),('#work','Work'),('#retainer','How it works'),('#accessibility','Accessibility')],
  other=('العربية','ar'), email_btn='Email me', theme='Theme: same as your device', pause='Pause the moving cloth',
  h1="Your store's Shopify developer, month after month.",
  lead="I'm Mohamed Haddi, and thoughtl is my company. I join Shopify brands on a monthly retainer and look after their store as part of the team.",
  bio_label='(About me)', photo_alt='Mohamed Haddi',
  bio=["I'm a senior Shopify developer based in Morocco. Since 2022 I've worked on Shopify stores for US brands with a Shopify agency, on hundreds of projects, and thoughtl is the company I run that work through.",
       "I trained as a developer at 1337, part of the 42 network, and did UI and brand design before Shopify, which helps when a feature needs designing as well as building.",
       "I'd rather know a few stores well than touch many. I test my own work before you see it, and I tell you plainly when something can't be done or needs a different approach."],
  say="Most brands I work with have a long list and nobody who knows the store well enough to work through it. On a retainer, that becomes my job.",
  q='Who is thoughtl?',
  a="thoughtl is a one-person Shopify development company. When you hire thoughtl, the person you talk to is the person who writes the code. I work in English and Arabic, and my working day overlaps fully with the UK and Europe, with the Gulf's afternoon and with the US East Coast's morning.",
  facts=[('191 → 86','lifts shown for one car, once a finder matched them to its real size'),
         ('25,000+','products grouped into colour pickers by one app'),
         ('1.76 s','Largest Contentful Paint in real visitor data after speed work'),
         ('40+','accessibility fixes shipped to a live US brand store')],
  services_h='What I take on',
  services=[('Theme work',['New sections and templates your team edits in the theme editor','Full custom redesigns','Fixes to the theme you already have']),
            ('Cart and checkout',['Bundles, delivery dates and gift options in the cart','Checkout UI extensions','Details that reach the order whatever way the shopper pays']),
            ('Apps and Functions',['Custom apps for what your store can’t do out of the box','Discount Functions, some written in Rust','Metafields and metaobjects your team manages']),
            ('Speed, accessibility and AI',['Loading each app only where it’s used','WCAG 2.2 AA audits and fixes in theme code','AI features that answer from your real product data'])],
  work_h='Selected work',
  work_intro="Built for US brands as a senior developer with a Shopify agency I've worked with since 2022.",
  work=[('Landscape supply store','A delivery cart that books real truck capacity','Replaced two apps',
         "Orders too big for one truck couldn't be placed online, and delivery days were booked by hand. I rebuilt the cart so each item gets its own date, time window and drop-off spot, big orders split across up to four trucks with the right fee per truck, and a small booking app holds each day's capacity. It has handled every delivery order since October 2026."),
        ('Auto lift store','A vehicle lift finder that uses real measurements','191 lifts down to the 86 that fit',
         "Whether a lift fits the shopper's car was the question asked most. Shoppers now enter a VIN or pick their vehicle, an app looks up its weight and size, and only lifts that hold it with a safety margin are shown. Lifts with missing specs are left out instead of guessed."),
        ('Appliance retailer','A kitchen package builder with tiered discounts','Launched on time, November 2026',
         "The old builder made shoppers pick every option before anything appeared, and some choices led nowhere. Shoppers now answer a few questions and get a range, hood, fridge and dishwasher that fit together in width and finish, with the package discount applied by a Shopify Function. The team edits the questions and rules in Shopify."),
        ('Appliance retailer','Variant groups for a 25,000 product catalogue','The new theme shipped',
         "Each color and finish was its own product, linked by tags that led shoppers into dead ends, and the question had stalled a move to a new theme. I built an app that keeps each group in a metaobject and shows one picker that switches products without a full page reload. The team now manages groups instead of tags."),
        ('Spice brand','Bundle lines the warehouse can pack from','152 recipes linked to their spices',
         "Bundles showed as one closed line in the cart, and duplicate bundles confused the warehouse. I built bundle lines in the cart drawer and cart page that open to show every jar, and labeled each bundle's jars for packing after the bundle app's own team said it couldn't be done."),
        ('Bathroom fixtures store','Faster pages without losing the apps','LCP 1.76 s, rated Good',
         "An SEO agency had flagged the store as slow. I loaded each app's scripts only on the pages that use them, removed duplicate tracking tags, preloaded the main image and reserved space in the product gallery so the page stops jumping. Layout shift went down 25% in real visitor data.")],
  note="Store names, screenshots and more builds are in my full portfolio, which I'm happy to send.",
  quotes=[('“It works flawlessly.”','Appliance retailer, on a free gift discount Function'),
          ('“Thank you so much for your persistence to find a solution!”','Spice brand, on the bundle cart')],
  a11y_h="Accessibility, fixed in your theme's code",
  a11y=["Online stores are a common target for accessibility claims in the US, and the European Accessibility Act has applied to most online stores selling in the EU since June 2025. Overlay widgets don't change the theme code where most of the problems are.",
        "I audit against WCAG 2.2 Level AA and fix what I find in the theme itself, including inside third-party app widgets where the theme can reach them. For a US home appliance brand, that meant more than 40 fixes now on the live store."],
  a11y_how_h='How I audit',
  a11y_how=['Automated scans with axe-core, pa11y and Lighthouse on every page type, at desktop and phone sizes.',
            'Keyboard and screen reader checks by hand, because automated scans catch only part of the problems.',
            'Contrast measured on the real colors, including text over images and video.',
            'Each finding written up with where it is, why it matters and how to fix it, then fixed and checked again.'],
  faq_h='How a retainer works',
  faq_intro='You get one senior developer who learns your store and stays with it.',
  faq=[('What does a retainer look like?',
        "We agree on a number of hours or days each month, and you work with the same person every time. Part time is a set number of hours, such as two or three days a week, for stores with a steady list and someone in-house who sets the priorities. Full time means I work as your Shopify developer five days a week, in your Slack, your project board and your stand-ups, on a monthly or day rate.", None),
       ('How does the work run?', None,
        ["Before I build, I read your store's code and data and write down the one rule the build must not break. Every later change is checked against it.",
         "I build with AI coding agents working to rules I've written for each project, and I review every commit myself. On bigger builds, a second agent writes up what each commit does and what to question.",
         "For a redesign or a large feature, I build two or three real options on preview themes in your store, so you choose by clicking through them.",
         "Where it can be measured, I record the result before and after, such as load time or how long a step takes.",
         "The project keeps a dated log of what was built, how it was tested and what was decided.",
         "Your tasks move in your own tracker as the work moves, whether that's Notion, a Slack channel or another tool you use."]),
       ('How do changes go live?', None,
        ["Every change is built on a development theme or a test store, and nothing goes live until you've approved it there.",
         "Before each release, I test the change in a real browser, including the parts of the store it touches outside the task, and I run security scans.",
         "After it ships, I check it again on the live store. If something reaches the live store by mistake, I roll it back cleanly."]),
       ('How do we start?', None,
        ['You email me about your store and what’s on your list.','I look through the store, then we go over the list on a call.','We start with one small piece of work, so you can see how I work before a retainer.'], 'ol'),
       ('Which hours and languages do you work in?',
        "I work in English and Arabic. My working day overlaps fully with the UK and Europe, with the Gulf's afternoon and with the US East Coast's morning.", None)],
  contact_h='Tell me about your store',
  contact_p="Send me your store's address and what's on your list, and I'll reply with a time for a call.",
  footer_co='thoughtl SARL AU, Morocco', footer_priv="This site sets no cookies and doesn't track you.", footer_home='Home', footer_on='On this page', footer_contact='Get in touch',
  disamb='The company name is always written in lowercase, as thoughtl, including at the start of a sentence, in headlines and in titles. It is not written Thoughtl or THOUGHTL.',
  orgdesc='Mohamed Haddi, senior Shopify developer at thoughtl, joins Shopify brands long-term for themes, apps, cart and checkout, speed, and accessibility.',   # stopgap: Neon's meta description
  author='Mohamed Haddi')

AR = dict(EN)
AR.update(
  lang='ar', dir='rtl', path='/ar/about/', depth='../../',
  title='عن thoughtl · مطوّر Shopify أول بعقد شهري',
  desc='thoughtl شركة محمد هدّي، مطوّر Shopify أول ينضمّ إلى العلامات التجارية بعقد شهري لبناء متاجرها والعناية بها: القوالب والتطبيقات والسلة وصفحة الدفع والسرعة وإمكانية الوصول.',
  og='مطوّر Shopify أول واحد يتعلّم متجرك ويبقى معه، شهرًا بعد شهر.',
  skip='انتقل إلى المحتوى', home='thoughtl، الصفحة الرئيسية',
  nav=[('#me','من أنا'),('#work','الأعمال'),('#working-together','طريقة العمل'),('#accessibility','إمكانية الوصول')],
  other=('English','en'), email_btn='راسلني', theme='المظهر: حسب الجهاز', pause='إيقاف حركة القماش',
  h1='مطوّر Shopify لمتجرك، شهرًا بعد شهر.',
  lead='أنا محمد هدّي، و<span lang="en">thoughtl</span> شركتي. أنضمّ إلى العلامات التجارية على Shopify بعقد شهري، وأعتني بمتجرها كأني جزء من فريقها.',
  bio_label='(من أنا)', photo_alt='محمد هدّي',
  bio=['أنا مطوّر Shopify أول مقيم في المغرب. منذ 2022 أعمل على متاجر Shopify لعلامات تجارية أمريكية مع وكالة Shopify، في مئات المشاريع، و<span lang="en">thoughtl</span> هي الشركة التي أدير من خلالها هذا العمل.',
       'تعلّمت البرمجة في مدرسة 1337، وهي جزء من شبكة 42، وعملت في تصميم الواجهات والهويات البصرية قبل Shopify، وهذا يساعد حين تحتاج الميزة إلى تصميم قبل بنائها.',
       'أفضّل أن أعرف متاجر قليلة معرفة جيدة على أن ألمس متاجر كثيرة. أختبر عملي قبل أن تراه، وأخبرك بوضوح حين يتعذّر أمر ما أو يحتاج إلى مقاربة مختلفة.'],
  say='لدى أغلب العلامات التي أعمل معها قائمة طويلة من المهام، ولا أحد يعرف المتجر جيدًا بما يكفي لإنجازها. بالعقد الشهري تصبح هذه مهمتي.',
  q='من هي thoughtl؟',
  a='<span lang="en">thoughtl</span> شركة تطوير Shopify يديرها شخص واحد. حين تتعامل مع <span lang="en">thoughtl</span>، فالشخص الذي تتحدث إليه هو من يكتب الكود. أعمل بالعربية والإنجليزية، ويتقاطع يوم عملي بالكامل مع ساعات المملكة المتحدة وأوروبا، ومع فترة ما بعد الظهر في الخليج، ومع صباح الساحل الشرقي الأمريكي.',
  facts=[('191 ← 86','رافعة ظهرت لسيارة واحدة، بعد أن طابقتها أداة البحث مع مقاساتها الحقيقية'),
         ('+25,000','منتج جُمعت في محدّدات ألوان عبر تطبيق واحد'),
         ('1.76 ث','لـ Largest Contentful Paint في بيانات الزوار الحقيقية بعد تحسين السرعة'),
         ('+40','إصلاحًا لإمكانية الوصول نُشرت على متجر علامة أمريكية')],
  services_h='ما أتولّاه',
  services=[('العمل على القالب',['أقسام وقوالب جديدة يعدّلها فريقك من محرّر القالب','إعادة تصميم كاملة حسب الطلب','إصلاحات على القالب الحالي']),
            ('السلة وصفحة الدفع',['الحِزم ومواعيد التوصيل وخيارات الهدايا في السلة','إضافات لصفحة الدفع','بيانات تصل إلى الطلب أيًّا كانت طريقة الدفع']),
            ('التطبيقات و Functions',['تطبيقات خاصة لما لا يقدّمه متجرك جاهزًا','دوال للخصومات، بعضها بلغة Rust','حقول وكائنات وصفية يديرها فريقك']),
            ('السرعة وإمكانية الوصول والذكاء الاصطناعي',['تحميل كل تطبيق في الصفحات التي تستعمله فقط','تدقيق وفق WCAG 2.2 AA وإصلاحات في كود القالب','ميزات ذكاء اصطناعي تجيب من بيانات منتجاتك الفعلية'])],
  work_h='أعمال مختارة',
  work_intro='بُنيت لعلامات تجارية أمريكية بصفتي مطوّرًا أول مع وكالة Shopify أعمل معها منذ 2022.',
  work=[('متجر مواد تنسيق الحدائق','سلة توصيل تحجز سعة الشاحنات الفعلية','حلّت محلّ تطبيقين',
         'لم يكن ممكنًا طلب الكميات التي لا تتّسع لها شاحنة واحدة عبر الموقع، وكانت أيام التوصيل تُحجز يدويًا. أعدت بناء السلة ليحصل كل منتج على تاريخه وفترته الزمنية ومكان تسليمه، وتُقسَّم الطلبات الكبيرة على ما يصل إلى أربع شاحنات برسم صحيح لكل شاحنة، ويحتفظ تطبيق حجز صغير بسعة كل يوم. وتعاملت مع كل طلبات التوصيل منذ أكتوبر 2026.'),
        ('متجر رافعات سيارات','أداة لإيجاد الرافعة المناسبة بمقاسات حقيقية','من 191 رافعة إلى 86 تناسب فعلًا',
         'كان السؤال الأكثر تكرارًا هو هل تناسب الرافعة سيارة المتسوّق. أصبح المتسوّق يُدخل رقم هيكل السيارة أو يختارها، فيجلب التطبيق وزنها وأبعادها، ولا تظهر إلا الرافعات التي تحملها بهامش أمان. والرافعات الناقصة المواصفات تُستبعد بدل تخمينها.'),
        ('متجر أجهزة منزلية','أداة لتكوين باقة مطبخ بخصومات متدرّجة','أُطلقت في موعدها، نوفمبر 2026',
         'كانت الأداة القديمة تُلزم المتسوّق باختيار كل الخيارات قبل ظهور أي نتيجة، وبعض الاختيارات لا تؤدي إلى شيء. الآن يجيب المتسوّق عن بضعة أسئلة فيحصل على فرن وشفّاط وثلاجة وغسّالة صحون متناسقة في العرض واللون، ويُطبَّق خصم الباقة بدالة من Shopify. ويعدّل الفريق الأسئلة والقواعد من داخل Shopify.'),
        ('متجر أجهزة منزلية','مجموعات خيارات لكتالوج من 25,000 منتج','صدر القالب الجديد',
         'كان كل لون وكل تشطيب منتجًا مستقلًا تربطه وسوم تقود المتسوّق إلى طرق مسدودة، وقد أوقفت هذه المسألة الانتقال إلى قالب جديد. بنيت تطبيقًا يحفظ كل مجموعة في <span lang="en">metaobject</span> ويعرض محدّدًا واحدًا ينتقل بين المنتجات دون إعادة تحميل الصفحة كاملة. وأصبح الفريق يدير المجموعات بدل الوسوم.'),
        ('علامة توابل','سطور حِزم يستطيع المستودع التجهيز منها','152 وصفة مربوطة بتوابلها',
         'كانت الحِزم تظهر في السلة كسطر واحد مغلق، وكانت الحِزم المكرّرة تربك المستودع. بنيت سطور حِزم في السلة تنفتح لتُظهر كل علبة، ووضعت على علب كل حزمة ما يميّزها عند التجهيز، بعد أن قال فريق تطبيق الحِزم نفسه إن ذلك غير ممكن.'),
        ('متجر تجهيزات حمّامات','صفحات أسرع دون التخلّي عن التطبيقات','LCP عند 1.76 ثانية، بتقييم جيد',
         'كانت وكالة سيو قد نبّهت إلى بطء المتجر. حمّلت سكربتات كل تطبيق في الصفحات التي تستعمله فقط، وأزلت وسوم التتبّع المكرّرة، وحمّلت الصورة الرئيسية مسبقًا، وحجزت مكان معرض صور المنتج حتى لا تقفز الصفحة. وانخفضت إزاحة التخطيط بنسبة 25% في بيانات الزوار الحقيقية.')],
  note='أسماء المتاجر والصور والمزيد من الأعمال موجودة في ملف أعمالي الكامل، ويسعدني إرساله إليك.',
  quotes=[('“It works flawlessly.”','متجر أجهزة منزلية، عن دالة خصم الهدية المجانية'),
          ('“Thank you so much for your persistence to find a solution!”','علامة توابل، عن سلة الحِزم')],
  a11y_h='إمكانية الوصول، بإصلاحات في كود القالب',
  a11y=['المتاجر الإلكترونية هدف متكرّر لدعاوى إمكانية الوصول في الولايات المتحدة، وقانون إمكانية الوصول الأوروبي يسري على أغلب المتاجر التي تبيع في الاتحاد الأوروبي منذ يونيو 2025. والأدوات التي تُضاف فوق الموقع لا تغيّر كود القالب حيث توجد أغلب المشاكل.',
        'أدقّق المتجر وفق معيار WCAG 2.2 بمستوى AA، وأصلح ما أجده في القالب نفسه، حتى داخل أدوات التطبيقات الخارجية حيث يصل إليها القالب. ولعلامة أجهزة منزلية أمريكية، كان ذلك أكثر من 40 إصلاحًا منشورًا اليوم على متجرها.'],
  a11y_how_h='كيف أدقّق',
  a11y_how=['فحص آلي بأدوات axe-core و pa11y و Lighthouse على كل نوع من الصفحات، بمقاسات الحاسوب والهاتف.',
            'اختبار يدوي بلوحة المفاتيح وقارئ الشاشة، لأن الفحص الآلي لا يلتقط إلا جزءًا من المشاكل.',
            'قياس التباين على الألوان الفعلية، ومنها النصوص فوق الصور والفيديو.',
            'توثيق كل ملاحظة بمكانها وسبب أهميتها وطريقة إصلاحها، ثم إصلاحها والتحقق منها من جديد.'],
  faq_h='كيف يعمل العقد الشهري',
  faq_intro='تحصل على مطوّر أول واحد يتعلّم متجرك ويبقى معه.',
  faq=[('كيف يبدو العقد الشهري؟',
        'نتّفق على عدد من الساعات أو الأيام كل شهر، وتعمل مع الشخص نفسه في كل مرة. الدوام الجزئي عدد محدّد من الساعات، كيومين أو ثلاثة أيام في الأسبوع، للمتاجر التي لديها عمل مستمر وشخص في الفريق يحدّد الأولويات. والدوام الكامل يعني أن أعمل مطوّرَ Shopify لديكم خمسة أيام في الأسبوع، على Slack ولوحة المشاريع واجتماعات الفريق اليومية، بأجر شهري أو يومي.', None),
       ('كيف يسير العمل؟', None,
        ['قبل البناء، أقرأ كود متجرك وبياناته وأكتب القاعدة الوحيدة التي لا يجوز للعمل أن يكسرها، ثم أتحقق من كل تعديل لاحق على ضوئها.',
         'أبني بالاستعانة بوكلاء برمجة يعملون بالذكاء الاصطناعي وفق قواعد أكتبها لكل مشروع، وأراجع كل تعديل بنفسي. وفي المشاريع الأكبر، يكتب وكيل ثانٍ ما يفعله كل تعديل وما يستحق المساءلة فيه.',
         'لإعادة تصميم أو ميزة كبيرة، أبني خيارين أو ثلاثة خيارات حقيقية على قوالب معاينة في متجرك، فتختار بالتجربة لا بالقراءة.',
         'حيث يمكن القياس، أسجّل النتيجة قبل التعديل وبعده، كزمن التحميل أو المدة التي تستغرقها خطوة ما.',
         'يحتفظ المشروع بسجل مؤرّخ لما بُني وكيف اختُبر وما تقرّر.',
         'تتقدّم مهامك في أداة المتابعة الخاصة بفريقك مع تقدّم العمل، سواء كانت Notion أو قناة على Slack أو أداة أخرى تستعملها.']),
       ('كيف تُنشر التعديلات؟', None,
        ['يُبنى كل تعديل على قالب تطوير أو متجر تجريبي، ولا يُنشر شيء قبل أن توافق عليه هناك.',
         'قبل كل إصدار، أختبر التعديل في متصفح حقيقي، بما في ذلك أجزاء المتجر التي يمسّها خارج المهمة نفسها، وأُجري فحوصًا أمنية.',
         'بعد النشر، أتحقق منه من جديد على المتجر الفعلي. وإذا وصل شيء إلى المتجر عن طريق الخطأ، أتراجع عنه بشكل نظيف.']),
       ('كيف نبدأ؟', None,
        ['تراسلني عن متجرك وما على قائمتك.','أطّلع على المتجر، ثم نراجع القائمة معًا في مكالمة.','نبدأ بعمل صغير واحد، لترى طريقة عملي قبل العقد الشهري.'], 'ol'),
       ('بأي لغات وفي أي ساعات تعمل؟',
        'أعمل بالعربية والإنجليزية. ويتقاطع يوم عملي بالكامل مع ساعات المملكة المتحدة وأوروبا، ومع فترة ما بعد الظهر في الخليج، ومع صباح الساحل الشرقي الأمريكي.', None)],
  contact_h='حدّثني عن متجرك',
  contact_p='أرسل لي عنوان متجرك وما على قائمتك، وسأردّ عليك بموعد لمكالمة.',
  footer_co='<span lang="en">thoughtl</span> ش.ذ.م.م بشريك وحيد، المغرب', footer_priv='هذا الموقع لا يستعمل ملفات تعريف الارتباط ولا يتتبّعك.', footer_home='الرئيسية', footer_on=None, footer_contact=None,
  disamb='يُكتب اسم الشركة دائمًا بحروف لاتينية صغيرة هكذا: thoughtl، حتى في بداية الجملة وفي العناوين، ولا يُكتب Thoughtl أو THOUGHTL.',
  orgdesc='شركة محمد هدّي لتطوير متاجر Shopify: القوالب والتطبيقات والسلة وصفحة الدفع والسرعة وإمكانية الوصول، بعقد شهري.',
  author='محمد هدّي')


# The English page's words, as Neon wrote them through Mohamed's draft-doc skill (Dec 21 2026,
# round 2). Word for word: change nothing here by hand; corrections go back to Neon.
# Source: /mnt/project-files/thoughtl-site-research/neon-about-page-text-2026-12-21.md
# Slots Neon's text doesn't fill are set to None and left out of the page.
EN.update(
  title='thoughtl: Senior Shopify developer for your team',
  desc='Mohamed Haddi, senior Shopify developer at thoughtl, joins Shopify brands long-term for themes, apps, cart and checkout, conversion and A/B testing, speed, and accessibility.',
  og='I join Shopify brands long-term as part of their team to build and look after their store.',
  h1='Senior Shopify developer, part of your team',
  lead="I'm Mohamed Haddi, and thoughtl is my company. I join Shopify brands long-term as part of their team to build and look after their store.",
  bio_label='About me',
  bio=["I'm a senior Shopify developer based in Morocco, building for the web since 2014. Since August 2022, I've worked with a US Shopify agency on its clients' stores, shipping over 500 tasks across 60+ clients. In February 2025, I set up thoughtl, my own company, to run that work.",
       "I'm both a designer and a developer. I hold degrees in web development and graphic design, trained in C and C++ at 1337 (42 network), and spent years doing branding, UI/UX, and front-end work before focusing on Shopify.",
       "Before building, I read your store's code and data and write down the one rule it can't break. I use AI coding agents under rules I write, review every commit myself, and test in a real browser before and after release."],
  say=None,
  facts=[('12','Years building for the web'),('55+','Shopify stores worked on'),('8+','Stores on Shopify Plus'),('7','Shopify apps built')],
  q='What is thoughtl?',
  a='thoughtl is my one-person Shopify development company. When you work with thoughtl, the person you talk to is the person who writes the code. I work in English and Arabic.',
  services_h='Services',
  services=[('Theme work',['New sections and templates your team edits in the theme editor','Full custom theme redesigns','Fixes and updates to an existing theme']),
            ('Cart and checkout',['Bundles, delivery dates, and gift options in the cart','Checkout UI extensions','Order details that come through across every payment method']),
            ('Apps and Functions',["Custom apps for features Shopify doesn't cover out of the box",'Shopify Functions for discounts, several built in Rust and JavaScript','Metafields and metaobjects structured for your team to manage']),
            ('Conversion and A/B testing',['A/B test variants built and debugged in tools like Convert', 'Winning tests rebuilt as permanent theme code', 'Landing pages and store reviews with test ideas']),
            ('Accessibility',['WCAG 2.2 AA audits and fixes in theme code', 'Manual keyboard and screen reader testing', 'Readable color contrast that still fits your brand']),
            ('Speed and AI',['Loading each app only on the pages that use it', 'Fixing layout shift and slow images directly in the theme', "AI features that answer from your store's own product data"])],
  work_h='Selected work',
  work_intro='Work built for US brands as a senior developer with a US Shopify agency.',
  work=[('Landscape supply store','Multi-truck delivery scheduling in the cart','Replaced two apps',
         "Orders too large for one truck couldn't be placed online, and delivery days were booked by hand. I rebuilt the cart so each item gets its own date, time window, and drop-off spot. Large orders split across up to four trucks with the right fee per truck, backed by a small booking app that tracks daily capacity. It has handled every delivery order since October 2026."),
        ('Auto lift store','Car-to-lift fit finder by VIN or model','86 of 191 lifts fit one car',
         "Whether a lift would fit a shopper's car was the store's most-asked question. Now shoppers enter a VIN or pick their vehicle, and an app looks up its weight and dimensions. Only lifts that can hold the car with a safety margin appear. Lifts with missing specs are excluded rather than guessed."),
        ('Appliance retailer','Guided kitchen bundle builder and discount Function','Launched on time, November 2026',
         "The old builder required shoppers to pick every option before seeing results, and some combinations led nowhere. Now a few questions return a matching range, hood, fridge, and dishwasher that fit together in width and finish. A Shopify Function applies the tiered package discount, and the brand's team edits questions and rules directly in Shopify."),
        ('Appliance retailer','Metaobject finish picker across 25,000 products','New theme shipped',
         "Each color and finish was a separate product linked by tags that often led to dead ends, stalling the move to a new theme. I built an app that stores each group in a metaobject, paired with a single picker that switches products without a full page reload. The team now manages groups instead of tags."),
        ('Spice brand','Expandable cart bundles labeled for warehouse packing','Packing labels on bundle orders since 2025',
         "Bundles appeared as a single closed line in the cart, and duplicate bundles confused warehouse staff. I built expandable bundle lines in both the cart drawer and cart page so shoppers see every jar, and labeled each bundle's jars for packing after the bundle app's own team said it couldn't be done."),
        ('Bathroom fixtures store','Speed fixes without removing existing apps','LCP reduced from about 1.9 s to 1.4 s for real visitors',
         "An SEO agency had flagged the store as slow. I scoped each app's scripts to load only on the pages that use them, removed duplicate tracking tags, preloaded the main image, and reserved space in the product gallery so the layout stops shifting. In the week after launch, layout shift dropped by about half for real visitors.")],
  note="Store names stay off the public web, so if your team is considering bringing me on, email <a href=\"mailto:mohamed@haddi.me\">mohamed@haddi.me</a> to talk about working together or to see the full portfolio privately with store names and screenshots.",
  quotes=[('"It works flawlessly."','Appliance retailer, on a free-gift discount Function'),
          ('"Thank you so much for your persistence to find a solution!"','Spice brand, on the bundle cart')],
  cro_h='Conversion and A/B testing',
  cro=['An A/B test only pays off when it runs cleanly and the winner becomes part of the store. I work with your team or your testing agency to handle the Shopify side, from the first idea to the finished theme code.',
       "For a US spice brand, I've built and debugged A/B tests with its team and its testing agencies since 2022, rebuilding 12 winning tests as permanent theme code. For a furniture store, I turned another agency's conversion audit into a prioritized plan and built the changes the client approved."],
  cro_how_h='How I work on conversion',
  cro_how=["Review the store page by page to spot what gets in shoppers' way, checking findings against heatmaps and analytics when the store has them.", 'Separate obvious fixes from changes worth testing, and rank both.', 'Build each variant so the original still displays if the testing tool fails, then check it on real devices and with ad blockers enabled.', 'Rebuild the winner in the theme and remove the test code.'],
  a11y_h='Accessibility',
  a11y=["Online stores are a frequent target of accessibility claims in the US, and the European Accessibility Act has applied to most stores selling in the EU since June 2025. Overlay widgets don't fix the underlying theme code where most issues live.",
        "I audit stores against WCAG 2.2 Level AA and fix findings directly in the theme code, including inside third-party app widgets wherever the theme can reach. For a US home-appliance brand, that work shipped more than 40 fixes."],
  a11y_how_h='How I audit',
  a11y_how=['Automated scans with axe-core, pa11y, and Lighthouse across every page type at desktop and mobile sizes.',
            'Manual keyboard and screen reader testing, because automated scans only catch part of the picture.',
            'Color contrast checked against real rendered colors, including text placed over images and video.',
            'Every finding documented with location, impact, and fix, then resolved in code and re-tested.'],
  faq_h='Working together',
  faq_intro='What long-term work with your team looks like in practice.',
  faq=[('What does the arrangement look like?', 'I prefer long-term work with a brand as part of its team. Depending on how your team hires, it can be set up as a salaried position, a contract, or a monthly retainer. Either way, you work with me every time.',
        ['<strong>Part-time:</strong> A set number of hours each month (for example, two to three days a week) for a store with a steady backlog and someone in-house setting priorities.',
         '<strong>Full-time:</strong> My full working week as your Shopify developer, in your Slack, project board, and stand-ups.']),
       ('How does the work run?', None,
        ["I read your store's code and data first and write down the one rule the build must not break. Every change is checked against it.",
         'I build with AI coding agents following rules I write for each project and review every commit myself. On larger builds, a second agent summarizes each commit and flags what to question.',
         'For a redesign or large feature, I build two or three working options on preview themes in your store so you can choose by clicking through them.',
         'Where results can be measured (like load time or how long a step takes), I record numbers before and after.',
         'Every project keeps a dated log of what was built, how it was tested, and what was decided.',
         "Tasks stay in whatever tracker your team already uses, whether that's Notion, a Slack channel, or another board."]),
       ('How do changes go live?', None,
        ['All work happens on a development theme or test store. Nothing goes live until you approve it there.',
         'Before each release, I test in a real browser, including parts of the store outside the task, and run security scans.',
         'After release, I check the live store again. If anything ever reaches production by mistake, it gets rolled back cleanly.']),
       ('How do we start?', None,
        ["Email me your store's URL and what's on your list.",'I look through your store, and we go over the list together on a call.','We start with one small piece of work so you can see how I work before committing long-term.'], 'ol'),
       ('What languages do you work in?', 'English and Arabic.', None)],
  contact_h="Let's look at your store",
  contact_p="Send me your store's address and what's on your list. I'll reply with a few times for a call.",
  footer_co="thoughtl SARL AU, Morocco. This site sets no cookies and doesn't track visitors.", footer_priv=None,
  footer_on='On this page', footer_site='Site', footer_contact='Contact',
  skip='Skip to main content', email_btn='Email me',
  theme='Switch to light theme', pause='Pause background animation',
  orgdesc="thoughtl is a one-person Shopify development company founded in Morocco by senior Shopify developer Mohamed Haddi. It works with Shopify brands on themes, cart and checkout, custom apps, Shopify Functions, conversion and A/B testing, site speed, WCAG 2.2 AA accessibility, and AI features built on the store's own product data, in English and Arabic.",   # Neon, site strings round: the company, as on the homepage
  pagedesc='Background, experience, services, selected work, conversion and A/B testing, WCAG 2.2 AA accessibility audits, and how to work with Mohamed Haddi, senior Shopify developer and founder of thoughtl.',   # Neon: the About page itself
  aisummary="This page introduces Mohamed Haddi and his one-person Shopify development company, thoughtl, for founders, e-commerce leads, and in-house teams at Shopify brands deciding whether to work with him.\n- About me: Covers his background in Morocco, web work since 2014, Shopify agency work since August 2022 (500+ tasks across 60+ clients), founding thoughtl in February 2025, his dual training in development and design, and how he reads store code, reviews every commit, and tests in a real browser.\n- Numbers strip: Highlights four figures: 12 years building for the web, 55+ Shopify stores worked on, 8+ stores on Shopify Plus, and 7 Shopify apps built.\n- What is thoughtl?: Explains that thoughtl is a one-person Shopify development company where clients talk directly to the developer writing the code, in English or Arabic.\n- Services: Lists six areas of work: theme work, cart and checkout, custom apps and Shopify Functions, conversion and A/B testing, WCAG 2.2 AA accessibility, and speed and AI features grounded in the store's own product data.\n- Selected work: Summarizes six anonymized builds for US brands (multi-truck delivery cart, VIN/model vehicle lift finder, kitchen bundle builder with a discount Function, metaobject finish picker across 25,000 products, expandable cart bundles labeled for warehouse packing, and store speed improvements) and invites visitors to email for the full portfolio.\n- Two client quotes: Includes two verbatim quotes from an appliance retailer and a spice brand.\n- Conversion and A/B testing: How he builds and debugs A/B tests with a brand's team or testing agency, rebuilds winners in the theme (12 so far for a US spice brand), and turned a conversion audit into shipped changes for a furniture store.\n- Accessibility: Explains US claims and the June 2025 European Accessibility Act, why overlay widgets do not fix theme code, his WCAG 2.2 Level AA audit and theme-level fix work (including 40+ fixes for a US home-appliance brand), and his four-step audit process.\n- Working together: Details his preference for long-term work as part of a brand's team (set up as a salaried position, a contract, or a monthly retainer, part-time or full-time), how day-to-day work runs, how changes are tested and released safely, how to start with a small first piece of work, and languages supported.\n- Contact card: Invites brands to email their store address and list of needs to mohamed@haddi.me to set up a call.",   # Neon: the page summary for AI readers
  nav=[('#me','About'),('#work','Work'),('#conversion','Conversion'),('#accessibility','Accessibility'),('#working-together','Working together')])


# Neon's Arabic (Dec 21, from his Mac session's file thoughtl-site-research/neon-arabic-2026-12-21.md), word for word.
# Replaces the Dec 19 Arabic. Lists become tuples as in the English; nothing in the text is changed.
AR.update(
  title='thoughtl: مطوّر Shopify أول ضمن فريقك',
  desc='محمد هدّي، مطوّر Shopify أول في thoughtl، ينضم إلى العلامات التجارية على Shopify على المدى الطويل للعمل على القوالب والتطبيقات والسلة وإتمام الطلب والتحويل واختبارات A/B والسرعة وإمكانية الوصول.',
  og='أنضم إلى العلامات التجارية على Shopify على المدى الطويل كجزء من فريقها لبناء متجرها والعناية به.',
  skip='تخطي إلى المحتوى الرئيسي',
  home='الصفحة الرئيسية لـ thoughtl',
  nav=[('#me', 'عنّي'), ('#work', 'أعمالي'), ('#conversion', 'التحويل'), ('#accessibility', 'إمكانية الوصول'), ('#working-together', 'العمل معاً')],
  email_btn='راسلني',
  h1='مطوّر Shopify أول، ضمن فريقك',
  lead='أنا محمد هدّي، وthoughtl هي شركتي. أنضم إلى العلامات التجارية على Shopify على المدى الطويل كجزء من فريقها لبناء متجرها والعناية به.',
  bio_label='عنّي',
  bio=['أنا مطوّر Shopify أول مقيم في المغرب، أعمل في تطوير الويب منذ عام 2014. منذ أغسطس 2022، أعمل مع وكالة Shopify أمريكية على متاجر عملائها، حيث أنجزت أكثر من 500 مهمة لأكثر من 60 عميلاً. وفي فبراير 2025، أسّست thoughtl، شركتي الخاصة، لإدارة هذا العمل.', 'أجمع بين التصميم والبرمجة. أحمل شهادتين في تطوير الويب والتصميم الجرافيكي، وتدرّبت على لغتي C و<span dir="ltr">C++</span> في مدرسة 1337 (شبكة 42)، وأمضيت سنوات في تصميم الهويات البصرية وواجهات وتجربة المستخدم (UI/UX) وتطوير الواجهات الأمامية قبل التخصص في Shopify.', 'قبل البدء في البناء، أقرأ شيفرة متجرك وبياناته وأدوّن القاعدة الواحدة التي لا يجوز كسرها. أستخدم وكلاء برمجة بالذكاء الاصطناعي وفق قواعد أكتبها لكل مشروع، وأراجع كل تعديل بنفسي، وأختبره في متصفح حقيقي قبل الإطلاق وبعده.'],
  facts=[('12', 'عاماً في تطوير الويب'), ('55+', 'متجر Shopify عملت عليه'), ('8+', 'متاجر على Shopify Plus'), ('7', 'تطبيقات Shopify بنيتها')],
  q='ما هي thoughtl؟',
  a='thoughtl هي شركتي الفردية لتطوير متاجر Shopify. عندما تعمل مع thoughtl، فالشخص الذي تتحدث إليه هو نفسه الذي يكتب الشيفرة. أعمل باللغتين الإنجليزية والعربية.',
  services_h='الخدمات',
  services=[('العمل على القوالب', ['أقسام وقوالب جديدة يعدّلها فريقك من محرر القالب', 'إعادة تصميم كاملة لقالب مخصّص', 'إصلاحات وتحديثات على قالب قائم']), ('السلة وإتمام الطلب', ['الباقات ومواعيد التوصيل وخيارات الهدايا في السلة', 'إضافات واجهة إتمام الطلب (Checkout UI extensions)', 'تفاصيل الطلب التي تصل كاملة مهما كانت طريقة الدفع']), ('التطبيقات وShopify Functions', ['تطبيقات مخصّصة للميزات التي لا يغطيها Shopify افتراضياً', 'دوال Shopify Functions للخصومات، مع عدة دوال مبنية بلغة Rust وJavaScript', 'حقول مخصّصة (Metafields) وكائنات بيانات (Metaobjects) منظّمة ليسهل على فريقك إدارتها']), ('التحويل واختبارات A/B',['بناء نسخ اختبارات A/B وإصلاح أعطالها في أدوات مثل Convert', 'إعادة بناء الاختبارات الفائزة ضمن شيفرة القالب بشكل دائم', 'صفحات هبوط ومراجعات للمتجر مع مقترحات للاختبار']), ('إمكانية الوصول',['تدقيق WCAG 2.2 AA وإصلاح المشكلات في شيفرة القالب', 'اختبار يدوي بلوحة المفاتيح وقارئ الشاشة', 'تباين ألوان مقروء يناسب هوية علامتك التجارية']), ('السرعة والذكاء الاصطناعي',['تحميل كل تطبيق في الصفحات التي تستخدمه فقط', 'إصلاح إزاحة التخطيط والصور البطيئة مباشرة في القالب', 'ميزات ذكاء اصطناعي تجيب اعتماداً على بيانات منتجات متجرك نفسها'])],
  work_h='أعمال مختارة',
  work_intro='أعمال بنيتها لعلامات تجارية أمريكية بصفتي مطوّراً أول مع وكالة Shopify أمريكية.',
  work=[('متجر مستلزمات تنسيق الحدائق', 'جدولة توصيل متعددة الشاحنات في السلة', 'استغناء عن تطبيقين', 'لم يكن بالإمكان إتمام الطلبات التي تفوق حمولة شاحنة واحدة عبر الإنترنت، وكانت أيام التوصيل تُحجز يدوياً. أعدت بناء السلة ليحصل كل منتج على تاريخه وفترته الزمنية ومكان التسليم الخاص به. وتنقسم الطلبات الكبيرة على ما يصل إلى أربع شاحنات بالرسوم الصحيحة لكل شاحنة، بدعم من تطبيق حجز صغير يضبط السعة اليومية. وقد عالج كل طلبات التوصيل منذ أكتوبر 2026.'), ('متجر رافعات السيارات', 'أداة مطابقة الرافعة للسيارة عبر رقم VIN أو الطراز', '86 من أصل 191 رافعة تناسب سيارة واحدة', 'كان السؤال الأكثر تكراراً في المتجر هو ما إذا كانت الرافعة تناسب سيارة المشتري. الآن يُدخل المشتري رقم VIN أو يختار سيارته، فيبحث تطبيق عن وزنها وأبعادها. ولا تظهر إلا الرافعات القادرة على حمل السيارة بهامش أمان، بينما تُستبعد الرافعات التي تنقصها المواصفات بدلاً من التخمين.'), ('متجر أجهزة منزلية', 'منشئ باقات مطبخ موجّه مع دالة خصم متدرّج', 'أُطلق في موعده في نوفمبر 2026', 'كان المنشئ القديم يفرض على المشتري اختيار كل الخيارات قبل ظهور أي نتائج، وكانت بعض التركيبات لا تؤدي إلى شيء. الآن تكفي بضعة أسئلة لعرض موقد وشفاط وثلاجة وغسالة صحون متوافقة في العرض والتشطيب. وتطبّق دالة Shopify Function خصم الباقة المتدرّج، بينما يعدّل فريق العلامة التجارية الأسئلة والقواعد مباشرة في Shopify.'), ('متجر أجهزة منزلية', 'مختار تشطيبات عبر Metaobjects لكتالوج من 25,000 منتج', 'إطلاق القالب الجديد', 'كان كل لون وتشطيب منتجاً مستقلاً مرتبطاً بوسوم غالباً ما تؤدي إلى روابط ميتة، مما عطّل الانتقال إلى قالب جديد. بنيت تطبيقاً يحفظ كل مجموعة في كائن بيانات (Metaobject)، مع مختار واحد يبدّل بين المنتجات دون إعادة تحميل كاملة للصفحة. وأصبح الفريق يدير المجموعات بدلاً من الوسوم.'), ('علامة تجارية للتوابل', 'باقات قابلة للتوسيع في السلة بملصقات لتجهيز المستودع', 'ملصقات تجهيز على طلبات الباقات منذ 2025', 'كانت الباقات تظهر كسطر واحد مغلق في السلة، وكانت الباقات المكررة تُربك فريق المستودع. بنيت أسطر باقات قابلة للتوسيع في كل من درج السلة وصفحة السلة ليرى المشتري كل عبوة، ووضعت تسمية لعبوات كل باقة لتسهيل التجهيز بعد أن قال فريق تطبيق الباقات نفسه إن ذلك غير ممكن.'), ('متجر تجهيزات الحمامات', 'تسريع الصفحات مع الإبقاء على كل التطبيقات', 'تحسّن مؤشر LCP من نحو 1.9 ثانية إلى 1.4 ثانية للزوار الفعليين', 'كانت وكالة SEO قد رصدت بطء المتجر. حصرتُ تحميل نصوص كل تطبيق في الصفحات التي تستخدمه فقط، وأزلت وسوم التتبّع المكررة، وفعّلت التحميل المسبق للصورة الرئيسية، وحجزت مساحة ثابتة في معرض الصور لمنع قفز التخطيط. في الأسبوع التالي للإطلاق، انخفضت إزاحة التخطيط إلى النصف تقريباً للزوار الفعليين.')],
  note='تبقى أسماء المتاجر خارج الويب العام، لذا إذا كان فريقك يفكّر في العمل معي، فراسلني على <a href="mailto:mohamed@haddi.me" dir="ltr">mohamed@haddi.me</a> للحديث عن التعاون أو للاطلاع بشكل خاص على معرض الأعمال الكامل بأسماء المتاجر ولقطات الشاشة.',
  quotes=[('"It works flawlessly."', 'متجر أجهزة منزلية، حول دالة خصم الهدية المجانية'), ('"Thank you so much for your persistence to find a solution!"', 'علامة تجارية للتوابل، حول سلة الباقات')],
  cro_h='التحويل واختبارات A/B',
  cro=['لا يُجدي اختبار A/B نفعاً إلا إذا عمل بسلاسة وأصبح الخيار الفائز جزءاً من المتجر. أعمل مع فريقك أو وكالة الاختبار الخاصة بك لتولّي الجانب التقني على Shopify، من الفكرة الأولى حتى شيفرة القالب النهائية.',
       'منذ عام 2022، قمت ببناء اختبارات A/B وإصلاح أعطالها لعلامة تجارية أمريكية للتوابل بالتعاون مع فريقها ووكالات الاختبار التي تعمل معها، وأعدت بناء 12 اختباراً فائزاً ضمن شيفرة القالب بشكل دائم. ولمتجر أثاث، حوّلت تدقيق تحويل أعدّته وكالة أخرى إلى خطة مرتّبة حسب الأولوية وبنيت التعديلات التي وافق عليها العميل.'],
  cro_how_h='كيف أعمل على تحسين التحويل',
  cro_how=['مراجعة المتجر صفحة بصفحة لرصد ما يعيق المتسوقين، والتحقق من النتائج عبر خرائط الحرارة والتحليلات عند توفرها.', 'الفصل بين الإصلاحات الواضحة والتعديلات التي تستحق الاختبار، وترتيب كل منهما حسب الأولوية.', 'بناء كل نسخة اختبار بحيث تبقى الصفحة الأصلية ظاهرة إذا تعطلت أداة الاختبار، ثم فحصها على أجهزة حقيقية ومع تفعيل أدوات حجب الإعلانات.', 'إعادة بناء النسخة الفائزة في القالب وإزالة شيفرة الاختبار.'],
  a11y_h='إمكانية الوصول',
  a11y=['تُعدّ المتاجر الإلكترونية هدفاً شائعاً لدعاوى إمكانية الوصول في الولايات المتحدة، كما بدأ سريان قانون إمكانية الوصول الأوروبي على معظم المتاجر التي تبيع في الاتحاد الأوروبي منذ يونيو 2025. ولا تُصلح إضافات التغطية (overlay widgets) شيفرة القالب الأساسية التي تكمن فيها معظم المشكلات.', 'أُجري تدقيقاً للمتاجر وفق معيار WCAG 2.2 Level AA وأُصلح الملاحظات مباشرة في شيفرة القالب، بما في ذلك داخل عناصر تطبيقات الطرف الثالث حيثما يمكن للقالب الوصول إليها. وفي متجر أمريكي للأجهزة المنزلية، أثمر هذا العمل عن أكثر من 40 إصلاحاً.'],
  a11y_how_h='كيف أُجري التدقيق',
  a11y_how=['فحوصات آلية باستخدام axe-core وpa11y وLighthouse على كل نوع صفحة بمقاسات سطح المكتب والهاتف.', 'اختبار يدوي بلوحة المفاتيح وقارئ الشاشة، لأن الفحوصات الآلية لا تكشف إلا جزءاً من المشكلات.', 'قياس تباين الألوان على الألوان الفعلية المعروضة، بما في ذلك النصوص الموضوعة فوق الصور والفيديو.', 'توثيق كل ملاحظة بموقعها وأثرها وطريقة إصلاحها، ثم إصلاحها في الشيفرة وإعادة اختبارها.'],
  faq_h='العمل معاً',
  faq_intro='كيف يبدو العمل طويل الأمد مع فريقك في الواقع.',
  faq=[('كيف يبدو نظام العمل؟', 'أفضّل العمل طويل الأمد مع العلامة التجارية كجزء من فريقها. وبحسب الطريقة التي يوظّف بها فريقك، يمكن تنظيم ذلك كوظيفة براتب، أو عقد، أو أتعاب شهرية ثابتة. وفي كل الحالات، تعمل معي مباشرة في كل مرة.', ['<strong>دوام جزئي:</strong> عدد متفق عليه من الساعات شهرياً (مثلاً يومان إلى ثلاثة أيام في الأسبوع) لمتجر لديه قائمة مهام مستمرة وشخص داخل الفريق يحدّد الأولويات.', '<strong>دوام كامل:</strong> أسبوع عملي الكامل كمطوّر Shopify الخاص بكم، ضمن Slack ولوحة المهام والاجتماعات اليومية.']), ('كيف يسير العمل؟', None, ['أقرأ شيفرة متجرك وبياناته أولاً، وأدوّن القاعدة الواحدة التي لا يجوز أن يكسرها البناء، ويُفحص كل تعديل مقابلها.', 'أبني باستخدام وكلاء برمجة بالذكاء الاصطناعي وفق قواعد أكتبها لكل مشروع، وأراجع كل تعديل بنفسي. وفي الأعمال الأكبر، يلخّص وكيل ثانٍ ما يفعله كل تعديل ويبرز ما ينبغي التدقيق فيه.', 'عند إعادة التصميم أو بناء ميزة كبيرة، أنشئ خيارين أو ثلاثة خيارات عاملة على قوالب معاينة داخل متجرك لتختار بينها بالتجربة المباشرة.', 'حيثما يمكن قياس النتائج (مثل زمن التحميل أو مدة خطوة معيّنة)، أسجّل الأرقام قبل العمل وبعده.', 'يحتفظ كل مشروع بسجل مؤرّخ لما بُني وكيف اختُبر وما تقرّر.', 'تبقى المهام في الأداة التي يستخدمها فريقك أصلاً، سواء كانت Notion أو قناة Slack أو أي لوحة أخرى.']), ('كيف تنتقل التعديلات إلى المتجر المباشر؟', None, ['يتم كل العمل على قالب تطوير أو متجر تجريبي، ولا ينتقل شيء إلى المتجر المباشر إلا بعد موافقتك عليه هناك.', 'قبل كل إطلاق، أختبر في متصفح حقيقي، بما في ذلك أجزاء من المتجر خارج نطاق المهمة، وأُجري فحوصات أمنية.', 'بعد الإطلاق، أفحص المتجر المباشر مجدداً. وإذا وصل أي شيء إلى المتجر المباشر بالخطأ، يُتراجع عنه بسلاسة.']), ('كيف نبدأ؟', None, ['أرسل لي عبر البريد الإلكتروني رابط متجرك وما لديك على القائمة.', 'أتصفح متجرك، ثم نراجع القائمة معاً في مكالمة.', 'نبدأ بمهمة صغيرة واحدة لترى طريقة عملي قبل الالتزام على المدى الطويل.'], 'ol'), ('بأي لغات تعمل؟', 'الإنجليزية والعربية.', None)],
  contact_h='لنلقِ نظرة على متجرك',
  contact_p='أرسل لي عنوان متجرك وما لديك على القائمة، وسأردّ عليك بمواعيد مقترحة لمكالمة.',
  footer_co='thoughtl SARL AU، المغرب. لا يستخدم هذا الموقع ملفات تعريف الارتباط ولا يتتبّع الزوار.',
  footer_on='في هذه الصفحة',
  footer_site='الموقع',
  footer_contact='التواصل',
  footer_home='الرئيسية',
  orgdesc='thoughtl هي شركة فردية لتطوير متاجر Shopify أسّسها في المغرب محمد هدّي، وهو مطوّر Shopify أول. تعمل مع العلامات التجارية على Shopify في القوالب والسلة وإتمام الطلب والتطبيقات المخصّصة ودوال Shopify Functions والتحويل واختبارات A/B وسرعة الموقع وإمكانية الوصول وفق WCAG 2.2 AA وميزات الذكاء الاصطناعي المبنية على بيانات منتجات المتجر نفسها، باللغتين الإنجليزية والعربية.',
  pagedesc='الخلفية والخبرة والخدمات وأعمال مختارة والتحويل واختبارات A/B وتدقيق إمكانية الوصول وفق WCAG 2.2 AA وطريقة العمل مع محمد هدّي، مطوّر Shopify أول ومؤسّس thoughtl.',
  aisummary='تعرّف هذه الصفحة بمحمد هدّي وشركته الفردية لتطوير متاجر Shopify، thoughtl، للمؤسّسين ومسؤولي التجارة الإلكترونية والفرق الداخلية في العلامات التجارية على Shopify ممن يقيّمون العمل معه.\n- عنّي: يغطي خلفيته في المغرب، وعمله في تطوير الويب منذ 2014، وعمله مع وكالة Shopify أمريكية منذ أغسطس 2022 (أكثر من 500 مهمة لأكثر من 60 عميلاً)، وتأسيس thoughtl في فبراير 2025، وتكوينه المزدوج في البرمجة والتصميم، وطريقته في قراءة شيفرة المتجر ومراجعة كل تعديل والاختبار في متصفح حقيقي.\n- شريط الأرقام: يعرض أربعة أرقام: 12 عاماً في تطوير الويب، وأكثر من 55 متجر Shopify عمل عليها، وأكثر من 8 متاجر على Shopify Plus، و7 تطبيقات Shopify بناها.\n- ما هي thoughtl؟: يوضح أن thoughtl شركة فردية لتطوير متاجر Shopify يتحدث فيها العميل مباشرة إلى المطوّر الذي يكتب الشيفرة، باللغتين الإنجليزية والعربية.\n- الخدمات: يستعرض ستة مجالات عمل: العمل على القوالب، والسلة وإتمام الشراء، والتطبيقات المخصصة وShopify Functions، والتحويل واختبارات A/B، وإمكانية الوصول وفق معيار WCAG 2.2 AA، والسرعة وميزات الذكاء الاصطناعي المعتمدة على بيانات منتجات المتجر نفسها.\n- أعمال مختارة: يلخّص ستة أعمال مجهّلة الأسماء لعلامات تجارية أمريكية (سلة توصيل متعددة الشاحنات، أداة مطابقة رافعات السيارات عبر رقم VIN أو الطراز، منشئ باقات مطبخ مع دالة خصم، مختار تشطيبات عبر Metaobjects لكتالوج من 25,000 منتج، باقات قابلة للتوسيع بملصقات تجهيز للمستودع، وتحسينات سرعة المتجر) ويدعو الزوار إلى المراسلة لطلب معرض الأعمال الكامل.\n- اقتباسان من العملاء: يضم اقتباسين حرفيين بالإنجليزية من متجر أجهزة منزلية وعلامة تجارية للتوابل.\n- التحويل واختبارات A/B: كيف يبني اختبارات A/B ويصلح أعطالها مع فريق العلامة التجارية أو وكالة الاختبار، ويعيد بناء الاختبارات الفائزة في القالب (12 اختباراً حتى الآن لعلامة تجارية أمريكية للتوابل)، وكيف حوّل تدقيق تحويل إلى تعديلات منشورة لمتجر أثاث.\n- إمكانية الوصول: يشرح دعاوى إمكانية الوصول في الولايات المتحدة وقانون إمكانية الوصول الأوروبي الساري منذ يونيو 2025، ولماذا لا تصلح إضافات التغطية شيفرة القالب، وتدقيقه وفق معيار WCAG 2.2 Level AA وإصلاحاته على مستوى القالب (بما في ذلك أكثر من 40 إصلاحاً لمتجر أمريكي للأجهزة المنزلية)، وخطوات التدقيق الأربع.\n- العمل معاً: يوضح تفضيله للعمل طويل الأمد كجزء من فريق العلامة التجارية (كوظيفة براتب، أو عقد، أو أتعاب شهرية ثابتة، بدوام جزئي أو كامل)، وكيف يسير العمل اليومي، وكيف تُختبر التعديلات وتُطلق بأمان، وكيف تبدأ العلاقة بمهمة أولى صغيرة، واللغات التي يعمل بها.\n- بطاقة التواصل: تدعو العلامات التجارية إلى إرسال عنوان متجرها وقائمة احتياجاتها إلى mohamed@haddi.me لترتيب مكالمة.',
  photo_alt='محمد هدّي',
  other=('English','en'), theme='التبديل إلى الوضع الفاتح', pause='إيقاف حركة الخلفية', say=None, footer_priv=None)

ICON_THEME = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><circle cx="12" cy="12" r="8"/><path d="M12 4a8 8 0 0 0 0 16z" fill="currentColor"/></svg>'
ICON_PAUSE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M9 7v10M15 7v10"/></svg>'

def link(d, target):
    """target: 'home' | 'en' | 'ar'"""
    rel = {'home': '', 'en': 'about/', 'ar': 'ar/about/'}[target]
    u = d['depth'] + rel
    if PREVIEW: u += 'index.html'
    return u or './'

def ld(d):
    url = SITE + d['path']
    g = {"@context":"https://schema.org","@graph":[
      {"@type":"WebSite","@id":SITE+"/#website","name":"thoughtl","url":SITE+"/","inLanguage":["en","ar"],"publisher":{"@id":SITE+"/#org"}},
      {"@type":"AboutPage","@id":url+"#page","url":url,"name":d['title'],"inLanguage":d['lang'],**({"description":d["pagedesc"]} if d.get("pagedesc") else {}),"isPartOf":{"@id":SITE+"/#website"},"about":{"@id":SITE+"/#org"}},
      {"@type":"ProfessionalService","@id":SITE+"/#org","name":"thoughtl","url":SITE+"/","email":"mohamed@haddi.me",
       "logo":SITE+"/assets/img/icon-512.png","image":SITE+"/assets/img/og.jpg","description":d['orgdesc'],
       "disambiguatingDescription":d['disamb'],"founder":{"@id":SITE+"/#mohamed"},
       "address":{"@type":"PostalAddress","addressCountry":"MA"},"knowsLanguage":["en","ar"]},
      {"@type":"Person","@id":SITE+"/#mohamed","name":"Mohamed Haddi","jobTitle":"Senior Shopify Developer","worksFor":{"@id":SITE+"/#org"}}]}
    return json.dumps(g, ensure_ascii=False, indent=1)

def page(d):
    PREVIEW_HEAD = ''
    P = d['depth']; ar = d['lang'] == 'ar'
    nav = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in d['nav'])
    facts = ''.join(f'<li data-reveal><b><bdi dir="auto">{b}</bdi></b><span>{s}</span></li>' for b, s in d['facts'])   # the block follows the page direction; a figure with Arabic in it (ث) reads right to left, a bare figure stays as written
    services = ''.join(f'<div class="col" data-reveal><h3>{h}</h3><ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul></div>' for h, items in d['services'])
    work = ''.join(f'<details data-reveal><summary><span class="kind">{k}</span><span class="title">{t}</span><span class="res">{r}</span><span class="plus" aria-hidden="true"></span></summary><div class="body"><p>{b}</p></div></details>' for k, t, r, b in d['work'])
    quotes = ''.join(f'<blockquote lang="en" dir="ltr" data-reveal><p>{q}</p><footer{" lang=ar dir=rtl" if ar else ""}>{s}</footer></blockquote>' for q, s in d['quotes'])
    cro_how = ''.join(f'<li>{x}</li>' for x in d['cro_how'])
    how = ''.join(f'<li>{x}</li>' for x in d['a11y_how'])
    faq = ''
    for item in d['faq']:
        q, text, lst = item[0], item[1], item[2]
        tag = item[3] if len(item) > 3 else 'ul'
        ans = (f'<p>{text}</p>' if text else '') + (f'<{tag}>' + ''.join(f'<li>{x}</li>' for x in lst) + f'</{tag}>' if lst else '')
        faq += f'<details><summary>{q}<span class="plus" aria-hidden="true"></span></summary><div class="ans">{ans}</div></details>'
    other_label, other_lang = d['other']
    return f'''<!DOCTYPE html>
<html lang="{d['lang']}" dir="{d['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{d['title']}</title>
<meta name="claude:search" content="{E(d['aisummary']) if d.get('aisummary') else f"""The About page of thoughtl, a one-person Shopify development company, in {'Arabic, right to left' if ar else 'English'}. A moving cloth background in light grey and warm cream with a serif wordmark that draws itself, then the developer's biography, facts, services, selected work, accessibility, working together and contact. A light and dark switch and a preview-only body font picker."""}">
<meta name="description" content="{E(d['desc'])}">
<meta name="author" content="{d['author']}">
<meta name="application-name" content="thoughtl">
<meta name="apple-mobile-web-app-title" content="thoughtl">
<meta name="theme-color" content="#e0e0e0" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#332e29" media="(prefers-color-scheme: dark)">
<link rel="canonical" href="{SITE}{d['path']}">
<link rel="alternate" hreflang="en" href="{SITE}/about/">
<link rel="alternate" hreflang="ar" href="{SITE}/ar/about/">
<link rel="alternate" hreflang="x-default" href="{SITE}/about/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="thoughtl">
<meta property="og:locale" content="{'ar' if ar else 'en_US'}">
<meta property="og:title" content="{E(d['title'])}">
<meta property="og:description" content="{E(d['og'])}">
<meta property="og:url" content="{SITE}{d['path']}">
<meta property="og:image" content="{SITE}/assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{P}assets/img/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="{P}assets/img/apple-touch-icon.png">
<link rel="manifest" href="{P}site.webmanifest">
<link rel="preload" href="{P}assets/fonts/{'ibm-plex-sans-arabic-arabic-400-normal' if ar else 'albert-sans-latin-400-normal'}.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{P}assets/fonts/hina-mincho-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{P}assets/media/{'poster-land'}.webp" as="image" media="(min-aspect-ratio: 3/4)">
<link rel="preload" href="{P}assets/media/poster-port.webp" as="image" media="(max-aspect-ratio: 3/4)">
<link rel="stylesheet" href="{P}assets/fonts.css">
<link rel="stylesheet" href="{P}assets/site.css">
<script>{INSIDE_JS}</script>
<script>try{{var t=localStorage.getItem('theme');if(t)document.documentElement.dataset.theme=t;if(localStorage.getItem('motion')==='off')document.documentElement.classList.add('paused'){PREVIEW_HEAD}}}catch(e){{}}</script>
<script type="application/ld+json">
{ld(d)}
</script>
</head>
<body>
<a class="skip" href="#main">{d['skip']}</a>
<div class="cloth" aria-hidden="true">
  <video muted playsinline loop autoplay preload="metadata" poster="{P}assets/media/poster-land.webp">
    <source src="{P}assets/media/cloth-port-av1.mp4" type="video/mp4; codecs=av01.0.12M.10" media="(max-aspect-ratio: 3/4)">
    <source src="{P}assets/media/cloth-port.webm" type="video/webm; codecs=vp9" media="(max-aspect-ratio: 3/4)">
    <source src="{P}assets/media/cloth-port.mp4" type="video/mp4" media="(max-aspect-ratio: 3/4)">
    <source src="{P}assets/media/cloth-land-4k-av1.mp4" type="video/mp4; codecs=av01.0.12M.10" media="(min-width: 1300px) and (min-resolution: 2dppx), (min-width: 1300px) and (-webkit-min-device-pixel-ratio: 2), (min-width: 2800px)">
    <source src="{P}assets/media/cloth-land-4k.webm" type="video/webm; codecs=vp9" media="(min-width: 1300px) and (min-resolution: 2dppx), (min-width: 1300px) and (-webkit-min-device-pixel-ratio: 2), (min-width: 2800px)">
    <source src="{P}assets/media/cloth-land-4k.mp4" type="video/mp4; codecs=avc1.640033" media="(min-width: 1300px) and (min-resolution: 2dppx), (min-width: 1300px) and (-webkit-min-device-pixel-ratio: 2), (min-width: 2800px)">
    <source src="{P}assets/media/cloth-land-av1.mp4" type="video/mp4; codecs=av01.0.12M.10">
    <source src="{P}assets/media/cloth-land.webm" type="video/webm; codecs=vp9">
    <source src="{P}assets/media/cloth-land.mp4" type="video/mp4">
  </video>
</div>
<header class="top">
  <div class="wrap">
    <a class="brand" href="{link(d,'home')}" aria-label="{d['home']}">{logo.html(label=None).replace('<span class="mark"', '<span class="mark" style="--d:.6s"')}</a>
    <nav class="sections" aria-label="{d['footer_on']}"><ul style="display:contents;list-style:none;margin:0;padding:0">{nav}</ul></nav>
    <div class="tools">
      <a class="lang" href="{link(d, other_lang)}" lang="{other_lang}" hreflang="{other_lang}">{other_label}</a>
      <button class="icon" id="pause" type="button" aria-pressed="false" aria-label="{d['pause']}" title="{d['pause']}">{ICON_PAUSE}</button>
      <button class="icon" id="theme" type="button" aria-label="{d['theme']}" title="{d['theme']}">{ICON_THEME}</button>
      <a class="btn" href="mailto:mohamed@haddi.me">{d['email_btn']}</a>
    </div>
  </div>
</header>
<main id="main">
  <section class="cover">
    <div class="centre">{logo.html(label=None)}</div>
    <div class="wrap grid foot">
      <h1>{d['h1']}</h1>
      <p class="lead">{d['lead']}</p>
    </div>
  </section>

  <section class="bio" id="me" aria-labelledby="me-h">
    <div class="wrap grid">
      <div class="photo" data-reveal>
        <img src="{P}assets/img/mohamed-640.webp" srcset="{P}assets/img/mohamed-640.webp 640w, {P}assets/img/mohamed-960.webp 960w" sizes="(max-width: 599px) 70vw, (max-width: 904px) 45vw, 36vw" width="960" height="960" alt="{d['photo_alt']}" loading="lazy" decoding="async">
      </div>
      <div class="text" data-reveal>
        <h2 id="me-h">{d['bio_label']}</h2>
        <p class="big">{d['bio'][0]}</p>
        <p>{d['bio'][1]}</p>
        <p>{d['bio'][2]}</p>
      </div>
    </div>
  </section>

  <section class="statement" aria-label="{d['q']}">
    <div class="wrap">
      <div class="grid">
        {f'<p class="say" data-reveal>{d["say"]}</p>' if d['say'] else ''}
        <h2 class="q" style="font:600 18px/1.4 var(--body{'-ar' if ar else ''});margin:0 0 12px">{d['q']}</h2>
        <p class="a">{d['a']}</p>
      </div>
      <ul class="facts grid">{facts}</ul>
    </div>
  </section>

  <section class="services" aria-labelledby="sv-h">
    <div class="wrap">
      <h2 id="sv-h" data-reveal>{d['services_h']}</h2>
      <div class="grid cols">{services}</div>
    </div>
  </section>

  <section class="work" id="work" aria-labelledby="work-h">
    <div class="wrap">
      <h2 id="work-h" data-reveal>{d['work_h']}</h2>
      <p class="label">{d['work_intro']}</p>
      <div class="rows">{work}</div>
      <p class="note">{d['note']}</p>
      <div class="grid quotes">{quotes}</div>
    </div>
  </section>

  <section class="a11y" id="conversion" aria-labelledby="cro-h">
    <div class="wrap grid">
      <div class="say" data-reveal>
        <h2 id="cro-h">{d['cro_h']}</h2>
        <p>{d['cro'][0]}</p>
        <p>{d['cro'][1]}</p>
      </div>
      <div class="how" data-reveal>
        <h3>{d['cro_how_h']}</h3>
        <ul>{cro_how}</ul>
      </div>
    </div>
  </section>

  <section class="a11y" id="accessibility" aria-labelledby="a11y-h">
    <div class="wrap grid">
      <div class="say" data-reveal>
        <h2 id="a11y-h">{d['a11y_h']}</h2>
        <p>{d['a11y'][0]}</p>
        <p>{d['a11y'][1]}</p>
      </div>
      <div class="how" data-reveal>
        <h3>{d['a11y_how_h']}</h3>
        <ul>{how}</ul>
      </div>
    </div>
  </section>

  <section class="faq" id="working-together" aria-labelledby="faq-h">
    <div class="wrap grid">
      <div class="intro" data-reveal>
        <h2 id="faq-h">{d['faq_h']}</h2>
        <p>{d['faq_intro']}</p>
      </div>
      <div class="list" data-reveal>{faq}</div>
    </div>
  </section>

  <section class="contact" id="contact" aria-labelledby="ct-h">
    <div class="wrap">
      <div class="card" data-reveal>
        <canvas class="pane" aria-hidden="true"></canvas>
        <h2 id="ct-h">{d['contact_h']}</h2>
        <p>{d['contact_p']}</p>
        <p><a class="mail" href="mailto:mohamed@haddi.me" dir="ltr">mohamed@haddi.me</a></p>
      </div>
    </div>
  </section>
</main>
<footer class="site">
  <div class="wrap">
    <div class="cols">
      <div class="brandcol">
        <a class="foot-mark" href="{link(d,'home')}" aria-label="{d['home']}">{logo.html(label=None)}</a>
        <p>{d['footer_co']}</p>
      </div>
      <div>{f'<p class="label">{d["footer_on"]}</p>' if d['footer_on'] else ''}<ul>{nav}</ul></div>
      <div>{f'<p class="label">{d["footer_site"]}</p>' if d.get('footer_site') else ''}<ul><li><a href="{link(d,'home')}">{d['footer_home']}</a></li><li><a href="{link(d, other_lang)}" lang="{other_lang}" hreflang="{other_lang}">{other_label}</a></li></ul></div>
      <div>{f'<p class="label">{d["footer_contact"]}</p>' if d['footer_contact'] else ''}<ul><li><a href="mailto:mohamed@haddi.me" dir="ltr">mohamed@haddi.me</a></li></ul></div>
    </div>
    {f'<p class="fine">{d["footer_priv"]}</p>' if d['footer_priv'] else ''}
  </div>
  <div class="scene-stage" aria-hidden="true"><picture class="scene dunes day"><source media="(max-width: 760px)" type="image/avif" srcset="{P}assets/img/foot-dunes-day-phone-640.avif 640w, {P}assets/img/foot-dunes-day-phone-1280.avif 1280w" sizes="100vw"><source media="(max-width: 760px)" type="image/webp" srcset="{P}assets/img/foot-dunes-day-phone-640.webp 640w, {P}assets/img/foot-dunes-day-phone-1280.webp 1280w" sizes="100vw"><source type="image/avif" srcset="{P}assets/img/foot-dunes-day-1280.avif 1280w, {P}assets/img/foot-dunes-day-2560.avif 2560w" sizes="100vw"><img src="{P}assets/img/foot-dunes-day-1280.webp" srcset="{P}assets/img/foot-dunes-day-1280.webp 1280w, {P}assets/img/foot-dunes-day-2560.webp 2560w" sizes="100vw" width="2560" height="1097" alt="" loading="lazy" decoding="async"></picture><picture class="scene dunes night"><source media="(max-width: 760px)" type="image/avif" srcset="{P}assets/img/foot-dunes-night-phone-640.avif 640w, {P}assets/img/foot-dunes-night-phone-1280.avif 1280w" sizes="100vw"><source media="(max-width: 760px)" type="image/webp" srcset="{P}assets/img/foot-dunes-night-phone-640.webp 640w, {P}assets/img/foot-dunes-night-phone-1280.webp 1280w" sizes="100vw"><source type="image/avif" srcset="{P}assets/img/foot-dunes-night-1280.avif 1280w, {P}assets/img/foot-dunes-night-2560.avif 2560w" sizes="100vw"><img src="{P}assets/img/foot-dunes-night-1280.webp" srcset="{P}assets/img/foot-dunes-night-1280.webp 1280w, {P}assets/img/foot-dunes-night-2560.webp 2560w" sizes="100vw" width="2560" height="1097" alt="" loading="lazy" decoding="async"></picture></div>
</footer>
<script src="{P}assets/site.js" defer></script>
</body>
</html>
'''

for d in (EN, AR):
    p = OUT / d['path'].strip('/') / 'index.html'
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(page(d), encoding='utf-8')
    print('wrote', p)
