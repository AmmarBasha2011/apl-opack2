Last updated: 2026-12-05

# مكتبة opack2 للغة APL

مكتبة opack2 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `opack2`.

## التثبيت

```
عمار مكتبة تحميل opack2
```

أو من داخل مشروعك:

```apl
استورد opack2
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `opack2`، فلازم تكون متسطبة:

```
pip install opack2
```

## الكلمات اللي بتضيفها

**13 عنصراً عربياً** (الدوال: 9، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وباك_2_وباك_دومبس` | `opack2.opack.dumps` | دالة |
| `وباك_2_وباك_لودس` | `opack2.opack.loads` | دالة |
| `وباك_2_وبجيكت_أنواع_O_باك_وبجيكت_نوع` | `opack2.object_types.OPackObjectType` | دالة |
| `وباك_2_وبجيكت_أنواع_O_باك_وبجيكت_نوع_جلب_نوع` | `opack2.object_types.OPackObjectType.get_type` | دالة |
| `وباك_2_وبجيكت_أنواع_تيرميناتور_وبجيكت` | `opack2.object_types.TerminatorObject` | دالة |
| `وباك_2_يكسيبتيونس_O_باك_استثناء` | `opack2.exceptions.OPackException` | دالة |
| `وباك_2_يكسيبتيونس_بايتات_تو_لارج_خطأ` | `opack2.exceptions.BytesTooLargeError` | دالة |
| `وباك_2_يكسيبتيونس_ينتيجير_اوت_من_باوندس_خطأ` | `opack2.exceptions.IntegerOutOfBoundsError` | دالة |
| `وباك_2_يكسيبتيونس_ينفاليد_نوع_خطأ` | `opack2.exceptions.InvalidTypeError` | دالة |
| `وباك_2_وباك_BACK_ريفيرينك_ينلين_MAX` | `opack2.opack.BACK_REFERENCE_INLINE_MAX` | ثابت |
| `وباك_2_وباك_BYTES_ينلين_MAX` | `opack2.opack.BYTES_INLINE_MAX` | ثابت |
| `وباك_2_وباك_تيرميناتور_TYPE` | `opack2.opack.TERMINATOR_TYPE` | ثابت |
| `وباك_2_وباك_نص_ينلين_MAX` | `opack2.opack.STRING_INLINE_MAX` | ثابت |
