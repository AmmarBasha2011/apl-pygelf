Last updated: 2026-12-04

# مكتبة pygelf للغة APL

مكتبة pygelf للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pygelf`.

## التثبيت

```
عمار مكتبة تحميل pygelf
```

أو من داخل مشروعك:

```apl
استورد pygelf
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pygelf`، فلازم تكون متسطبة:

```
pip install pygelf
```

## الكلمات اللي بتضيفها

**18 عنصراً عربياً** (الدوال: 18، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيجيلف_جيلف_أضف_يكسترا_فيلدس` | `pygelf.gelf.add_extra_fields` | دالة |
| `بيجيلف_جيلف_باك` | `pygelf.gelf.pack` | دالة |
| `بيجيلف_جيلف_قسّم` | `pygelf.gelf.split` | دالة |
| `بيجيلف_جيلف_ماك` | `pygelf.gelf.make` | دالة |
| `بيجيلف_جيلف_وبجيكت_إلى_جسون` | `pygelf.gelf.object_to_json` | دالة |
| `بيجيلف_هاندليرس_أساس_هاندلير` | `pygelf.handlers.BaseHandler` | دالة |
| `بيجيلف_هاندليرس_أساس_هاندلير_كونفيرت_ريكورد_إلى_جيلف` | `pygelf.handlers.BaseHandler.convert_record_to_gelf` | دالة |
| `بيجيلف_هاندليرس_جيلف_تكب_هاندلير` | `pygelf.handlers.GelfTcpHandler` | دالة |
| `بيجيلف_هاندليرس_جيلف_تكب_هاندلير_ماك_بيكل` | `pygelf.handlers.GelfTcpHandler.makePickle` | دالة |
| `بيجيلف_هاندليرس_جيلف_تلس_هاندلير` | `pygelf.handlers.GelfTlsHandler` | دالة |
| `بيجيلف_هاندليرس_جيلف_تلس_هاندلير_ماك_سوكيت` | `pygelf.handlers.GelfTlsHandler.makeSocket` | دالة |
| `بيجيلف_هاندليرس_جيلف_هتب_هاندلير` | `pygelf.handlers.GelfHttpHandler` | دالة |
| `بيجيلف_هاندليرس_جيلف_هتب_هاندلير_يميت` | `pygelf.handlers.GelfHttpHandler.emit` | دالة |
| `بيجيلف_هاندليرس_جيلف_هتبس_هاندلير` | `pygelf.handlers.GelfHttpsHandler` | دالة |
| `بيجيلف_هاندليرس_جيلف_هتبس_هاندلير_يميت` | `pygelf.handlers.GelfHttpsHandler.emit` | دالة |
| `بيجيلف_هاندليرس_جيلف_ودب_هاندلير` | `pygelf.handlers.GelfUdpHandler` | دالة |
| `بيجيلف_هاندليرس_جيلف_ودب_هاندلير_سيند` | `pygelf.handlers.GelfUdpHandler.send` | دالة |
| `بيجيلف_هاندليرس_جيلف_ودب_هاندلير_ماك_بيكل` | `pygelf.handlers.GelfUdpHandler.makePickle` | دالة |
