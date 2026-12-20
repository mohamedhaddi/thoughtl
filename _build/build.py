#!/usr/bin/env python3
"""Builds the thoughtl About pages (English and Arabic) from one template.
Usage: python3 build.py OUT_DIR [--preview]
--preview adds the body-font picker and writes links with index.html so the
pages also work where folders don't resolve to index.html."""
import json, sys, html, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import logo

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
  footer_co='thoughtl SARL AU, Morocco', footer_priv="This site sets no cookies and doesn't track you.", footer_home='Home',
  disamb='The company name is always written in lowercase, as thoughtl, including at the start of a sentence, in headlines and in titles. It is not written Thoughtl or THOUGHTL.',
  orgdesc='Shopify theme, app, cart and checkout, speed and accessibility work for brands on a monthly retainer.',
  author='Mohamed Haddi')

AR = dict(EN)
AR.update(
  lang='ar', dir='rtl', path='/ar/about/', depth='../../',
  title='عن thoughtl · مطوّر Shopify أول بعقد شهري',
  desc='thoughtl شركة محمد حدّي، مطوّر Shopify أول ينضمّ إلى العلامات التجارية بعقد شهري لبناء متاجرها والعناية بها: القوالب والتطبيقات والسلة وصفحة الدفع والسرعة وإمكانية الوصول.',
  og='مطوّر Shopify أول واحد يتعلّم متجرك ويبقى معه، شهرًا بعد شهر.',
  skip='انتقل إلى المحتوى', home='thoughtl، الصفحة الرئيسية',
  nav=[('#me','من أنا'),('#work','الأعمال'),('#retainer','طريقة العمل'),('#accessibility','إمكانية الوصول')],
  other=('English','en'), email_btn='راسلني', theme='المظهر: حسب الجهاز', pause='إيقاف حركة القماش',
  h1='مطوّر Shopify لمتجرك، شهرًا بعد شهر.',
  lead='أنا محمد حدّي، و<span lang="en">thoughtl</span> شركتي. أنضمّ إلى العلامات التجارية على Shopify بعقد شهري، وأعتني بمتجرها كأني جزء من فريقها.',
  bio_label='(من أنا)', photo_alt='محمد حدّي',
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
  footer_co='<span lang="en">thoughtl</span> ش.ذ.م.م بشريك وحيد، المغرب', footer_priv='هذا الموقع لا يستعمل ملفات تعريف الارتباط ولا يتتبّعك.', footer_home='الرئيسية',
  disamb='يُكتب اسم الشركة دائمًا بحروف لاتينية صغيرة هكذا: thoughtl، حتى في بداية الجملة وفي العناوين، ولا يُكتب Thoughtl أو THOUGHTL.',
  orgdesc='شركة محمد حدّي لتطوير متاجر Shopify: القوالب والتطبيقات والسلة وصفحة الدفع والسرعة وإمكانية الوصول، بعقد شهري.',
  author='محمد حدّي')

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
      {"@type":"AboutPage","@id":url+"#page","url":url,"name":d['title'],"inLanguage":d['lang'],"isPartOf":{"@id":SITE+"/#website"},"about":{"@id":SITE+"/#org"}},
      {"@type":"ProfessionalService","@id":SITE+"/#org","name":"thoughtl","url":SITE+"/","email":"mohamed@haddi.me",
       "logo":SITE+"/assets/img/icon-512.png","image":SITE+"/assets/img/og.jpg","description":d['orgdesc'],
       "disambiguatingDescription":d['disamb'],"founder":{"@id":SITE+"/#mohamed"},
       "address":{"@type":"PostalAddress","addressCountry":"MA"},"knowsLanguage":["en","ar"]},
      {"@type":"Person","@id":SITE+"/#mohamed","name":"Mohamed Haddi","jobTitle":"Senior Shopify Developer","worksFor":{"@id":SITE+"/#org"}}]}
    return json.dumps(g, ensure_ascii=False, indent=1)

def page(d):
    PREVIEW_HEAD = ";for(const k of ['header','contact','footer','sky']){var v=localStorage.getItem('v-'+k);if(v&&v!=='auto')document.documentElement.dataset[k]=v}" if PREVIEW else ''
    P = d['depth']; ar = d['lang'] == 'ar'
    nav = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in d['nav'])
    facts = ''.join(f'<li data-reveal><b dir="ltr">{b}</b><span>{s}</span></li>' for b, s in d['facts'])
    services = ''.join(f'<div class="col" data-reveal><h3>{h}</h3><ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul></div>' for h, items in d['services'])
    work = ''.join(f'<details data-reveal><summary><span class="kind">{k}</span><span class="title">{t}</span><span class="res">{r}</span><span class="plus" aria-hidden="true"></span></summary><div class="body"><p>{b}</p></div></details>' for k, t, r, b in d['work'])
    quotes = ''.join(f'<blockquote lang="en" dir="ltr" data-reveal><p>{q}</p><footer{" lang=ar dir=rtl" if ar else ""}>{s}</footer></blockquote>' for q, s in d['quotes'])
    how = ''.join(f'<li>{x}</li>' for x in d['a11y_how'])
    faq = ''
    for item in d['faq']:
        q, text, lst = item[0], item[1], item[2]
        tag = item[3] if len(item) > 3 else 'ul'
        ans = f'<p>{text}</p>' if text else f'<{tag}>' + ''.join(f'<li>{x}</li>' for x in lst) + f'</{tag}>'
        faq += f'<details><summary>{q}<span class="plus" aria-hidden="true"></span></summary><div class="ans">{ans}</div></details>'
    other_label, other_lang = d['other']
    return f'''<!DOCTYPE html>
<html lang="{d['lang']}" dir="{d['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{d['title']}</title>
<meta name="claude:search" content="The About page of thoughtl, a one-person Shopify development company, in {'Arabic, right to left' if ar else 'English'}. A moving cloth background in light grey and warm cream with a serif wordmark that draws itself, then the developer's biography, facts, services, selected work, accessibility, how a retainer works and contact. A light and dark switch and a preview-only body font picker.">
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
<link rel="preload" href="{P}assets/media/{'poster-land'}.webp" as="image" media="(min-aspect-ratio: 3/4)">
<link rel="preload" href="{P}assets/media/poster-port.webp" as="image" media="(max-aspect-ratio: 3/4)">
<link rel="stylesheet" href="{P}assets/fonts.css">
<link rel="stylesheet" href="{P}assets/site.css">
<script>try{{var t=localStorage.getItem('theme');if(t)document.documentElement.dataset.theme=t;if(localStorage.getItem('motion')==='off')document.documentElement.classList.add('paused'){PREVIEW_HEAD}}}catch(e){{}}</script>
<script type="application/ld+json">
{ld(d)}
</script>
</head>
<body>
<a class="skip" href="#main">{d['skip']}</a>
<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><filter id="tl-blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="28"/></filter></svg>
<div class="cloth" aria-hidden="true">
  <video muted playsinline loop autoplay preload="metadata" poster="{P}assets/media/poster-land.webp">
    <source src="{P}assets/media/cloth-port.webm" type="video/webm" media="(max-aspect-ratio: 3/4)">
    <source src="{P}assets/media/cloth-port.mp4" type="video/mp4" media="(max-aspect-ratio: 3/4)">
    <source src="{P}assets/media/cloth-land.webm" type="video/webm">
    <source src="{P}assets/media/cloth-land.mp4" type="video/mp4">
  </video>
</div>
<header class="top">
  <div class="wrap">
    <a class="brand" href="{link(d,'home')}" aria-label="{d['home']}">{logo.svg(label=None).replace('<svg class="mark"', '<svg class="mark" style="--d:.6s"')}</a>
    <nav class="sections" aria-label="{'أقسام الصفحة' if ar else 'On this page'}"><ul style="display:contents;list-style:none;margin:0;padding:0">{nav}</ul></nav>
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
    <div class="centre">{logo.svg(label=None)}</div>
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
        <p class="label" id="me-h">{d['bio_label']}</p>
        <p class="big">{d['bio'][0]}</p>
        <p>{d['bio'][1]}</p>
        <p>{d['bio'][2]}</p>
      </div>
    </div>
  </section>

  <section class="statement" aria-label="{d['q']}">
    <div class="wrap">
      <div class="grid">
        <p class="say" data-reveal>{d['say']}</p>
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

  <section class="faq" id="retainer" aria-labelledby="faq-h">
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
        <video class="film" muted loop playsinline preload="none" poster="{P}assets/media/poster-land.webp" aria-hidden="true" tabindex="-1">
          <source src="{P}assets/media/cloth-land.webm" type="video/webm">
          <source src="{P}assets/media/cloth-land.mp4" type="video/mp4">
        </video>
        <h2 id="ct-h">{d['contact_h']}</h2>
        <p>{d['contact_p']}</p>
        <p><a class="mail" href="mailto:mohamed@haddi.me" dir="ltr">mohamed@haddi.me</a></p>
      </div>
    </div>
  </section>
</main>
<footer class="site">
  <svg class="scene" viewBox="0 0 1440 600" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false">
    <defs><linearGradient id="tl-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--sky-top,#c9bfb0)"/><stop offset="1" style="stop-color:var(--sky-bottom,#ece7de)"/></linearGradient></defs>
    <rect width="1440" height="600" fill="url(#tl-sky)"/>
    <g class="body" transform="translate(720 260)"><g class="sun-rays"><line x1="-40.0" y1="-0.0" x2="-60.0" y2="-0.0"/><line x1="-28.3" y1="-28.3" x2="-42.4" y2="-42.4"/><line x1="-0.0" y1="-40.0" x2="-0.0" y2="-60.0"/><line x1="28.3" y1="-28.3" x2="42.4" y2="-42.4"/><line x1="40.0" y1="-0.0" x2="60.0" y2="-0.0"/></g><circle r="24" style="fill:var(--sun,#fbf8f2)"/></g>
    <rect y="430" width="1440" height="170" style="fill:var(--sea,#c8bdad)"/>
    <path class="wave" style="--t:0s;animation:none" d="M0 430H2880"/>
    <path class="wave" style="--t:60s" d="M0 492 q45 -2.5 90 0 t90 0 q45 -2.5 90 0 t90 0 q45 -2.5 90 0 t90 0 q45 -2.5 90 0 t90 0 q45 -2.5 90 0 t90 0 q45 -2.5 90 0 t90 0 q45 -2.5 90 0 t90 0 q45 -2.5 90 0 t90 0 q45 -2.5 90 0 t90 0 q45 -2.5 90 0 t90 0 q45 -2.5 90 0 t90 0 q45 -2.5 90 0 t90 0 q45 -2.5 90 0 t90 0 q45 -2.5 90 0 t90 0 q45 -2.5 90 0 t90 0 q45 -2.5 90 0 t90 0"/><path class="wave" style="--t:44s" d="M0 518 q45 -3.5 90 0 t90 0 q45 -3.5 90 0 t90 0 q45 -3.5 90 0 t90 0 q45 -3.5 90 0 t90 0 q45 -3.5 90 0 t90 0 q45 -3.5 90 0 t90 0 q45 -3.5 90 0 t90 0 q45 -3.5 90 0 t90 0 q45 -3.5 90 0 t90 0 q45 -3.5 90 0 t90 0 q45 -3.5 90 0 t90 0 q45 -3.5 90 0 t90 0 q45 -3.5 90 0 t90 0 q45 -3.5 90 0 t90 0 q45 -3.5 90 0 t90 0 q45 -3.5 90 0 t90 0"/><path class="wave" style="--t:32s" d="M0 552 q45 -4.5 90 0 t90 0 q45 -4.5 90 0 t90 0 q45 -4.5 90 0 t90 0 q45 -4.5 90 0 t90 0 q45 -4.5 90 0 t90 0 q45 -4.5 90 0 t90 0 q45 -4.5 90 0 t90 0 q45 -4.5 90 0 t90 0 q45 -4.5 90 0 t90 0 q45 -4.5 90 0 t90 0 q45 -4.5 90 0 t90 0 q45 -4.5 90 0 t90 0 q45 -4.5 90 0 t90 0 q45 -4.5 90 0 t90 0 q45 -4.5 90 0 t90 0 q45 -4.5 90 0 t90 0"/>
  </svg>
  <div class="wrap">
    <span class="big">{logo.svg(label=None)}</span>
    <div class="row">
      <span>{d['footer_co']}</span>
      <span>{d['footer_priv']}</span>
      <span><a href="{link(d,'home')}">{d['footer_home']}</a> · <a href="{link(d, other_lang)}" lang="{other_lang}" hreflang="{other_lang}">{other_label}</a></span>
    </div>
  </div>
</footer>
<script src="{P}assets/site.js" defer></script>
{f'<script src="{P}assets/preview.js" defer></script>' if PREVIEW else ''}
</body>
</html>
'''

for d in (EN, AR):
    p = OUT / d['path'].strip('/') / 'index.html'
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(page(d), encoding='utf-8')
    print('wrote', p)
