# مكتبة plaster للغة APL

مكتبة plaster للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `plaster`.

## التثبيت

```
عمار مكتبة تحميل plaster
```

أو من داخل مشروعك:

```apl
استورد plaster
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `plaster`، فلازم تكون متسطبة:

```
pip install plaster
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 25، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بلاستير_بروتوكولس_IWSGI_بروتوكول` | `plaster.protocols.IWSGIProtocol` | دالة |
| `بلاستير_بروتوكولس_IWSGI_بروتوكول_جلب_وسجي_اب` | `plaster.protocols.IWSGIProtocol.get_wsgi_app` | دالة |
| `بلاستير_بروتوكولس_IWSGI_بروتوكول_جلب_وسجي_اب_سيتينجس` | `plaster.protocols.IWSGIProtocol.get_wsgi_app_settings` | دالة |
| `بلاستير_بروتوكولس_IWSGI_بروتوكول_جلب_وسجي_سيرفير` | `plaster.protocols.IWSGIProtocol.get_wsgi_server` | دالة |
| `بلاستير_بروتوكولس_IWSGI_بروتوكول_جلب_وسجي_صفّي` | `plaster.protocols.IWSGIProtocol.get_wsgi_filter` | دالة |
| `بلاستير_لوديرس_جد_لوديرس` | `plaster.loaders.find_loaders` | دالة |
| `بلاستير_لوديرس_جلب_سيتينجس` | `plaster.loaders.get_settings` | دالة |
| `بلاستير_لوديرس_جلب_سيكتيونس` | `plaster.loaders.get_sections` | دالة |
| `بلاستير_لوديرس_جلب_لودير` | `plaster.loaders.get_loader` | دالة |
| `بلاستير_لوديرس_سيتوب_تسجيل` | `plaster.loaders.setup_logging` | دالة |
| `بلاستير_لوديرس_ينتري_بوينت_لودير_معلومات` | `plaster.loaders.EntryPointLoaderInfo` | دالة |
| `بلاستير_لوديرس_ينتري_بوينت_لودير_معلومات_حمّل` | `plaster.loaders.EntryPointLoaderInfo.load` | دالة |
| `بلاستير_وري_بارس_وري` | `plaster.uri.parse_uri` | دالة |
| `بلاستير_وري_بلاستير_URL` | `plaster.uri.PlasterURL` | دالة |
| `بلاستير_يكسيبتيونس_بلاستير_خطأ` | `plaster.exceptions.PlasterError` | دالة |
| `بلاستير_يكسيبتيونس_لودير_نوت_فاوند` | `plaster.exceptions.LoaderNotFound` | دالة |
| `بلاستير_يكسيبتيونس_مولتيبل_لوديرس_فاوند` | `plaster.exceptions.MultipleLoadersFound` | دالة |
| `بلاستير_يكسيبتيونس_ينفاليد_URI` | `plaster.exceptions.InvalidURI` | دالة |
| `بلاستير_ينتيرفاسيس_I_لودير` | `plaster.interfaces.ILoader` | دالة |
| `بلاستير_ينتيرفاسيس_I_لودير_جلب_سيتينجس` | `plaster.interfaces.ILoader.get_settings` | دالة |
| `بلاستير_ينتيرفاسيس_I_لودير_جلب_سيكتيونس` | `plaster.interfaces.ILoader.get_sections` | دالة |
| `بلاستير_ينتيرفاسيس_I_لودير_سيتوب_تسجيل` | `plaster.interfaces.ILoader.setup_logging` | دالة |
| `بلاستير_ينتيرفاسيس_I_لودير_فاكتوري` | `plaster.interfaces.ILoaderFactory` | دالة |
| `بلاستير_ينتيرفاسيس_I_لودير_معلومات` | `plaster.interfaces.ILoaderInfo` | دالة |
| `بلاستير_ينتيرفاسيس_I_لودير_معلومات_حمّل` | `plaster.interfaces.ILoaderInfo.load` | دالة |
