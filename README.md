# 🤖 بوت رفع الملفات (Pro) - دعم حتى 2GB

هذا البوت مصمم ليتم رفعه على استضافة سحابية مجانية (مثل **Render** أو **Hugging Face Spaces**).
يستخدم مكتبة `Pyrogram` لكسر حاجز الـ 20MB ودعم ملفات تصل إلى **2GB**.

## 📂 الملفات
- `bot.py`: كود البوت (Python).
- `Dockerfile`: ملف الإعداد للاستضافة (Docker).
- `requirements.txt`: المكتبات المطلوبة.

## 🚀 طريقة التشغيل (مجاناً)

أنصح باستخدام **Hugging Face Spaces** لأنها أسهل ومجانية تماماً:

### 1. تجهيز المفاتيح
تحتاج 3 معلومات:
1. **API_ID** و **API_HASH**: احصل عليها من https://my.telegram.org/apps
2. **BOT_TOKEN**: من @BotFather (استخدم توكن جديد).

### 2. الرفع على Hugging Face
1. اذهب إلى [Hugging Face Spaces](https://huggingface.co/spaces).
2. اضغط **Create new Space**.
3. اختر الاسم (مثلاً `my-file-bot`) والـ SDK اختر **Docker**.
4. اختر **Public** أو **Private**.
5. اضغط **Create Space**.

### 3. رفع الملفات
في صفحة الـ Space:
1. اضغط على **Files**.
2. اضغط **Add file** -> **Upload files**.
3. ارفع الملفات الثلاثة الموجودة في مجلد `filebot_pro` (`bot.py`, `Dockerfile`, `requirements.txt`).
4. اضغط **Commit changes**.

### 5. إضافة المفاتيح (Secrets)
1. اذهب إلى **Settings** في الـ Space.
2. انزل إلى **Variables and secrets**.
3. أضف الـ Secrets التالية:
   - `API_ID`: (رقم الـ API الخاص بـ Telegram)
   - `API_HASH`: (كود الـ HASH الخاص بـ Telegram)
   - `BOT_TOKEN`: (توكن البوت من BotFather)

### 6. التشغيل
بعد إضافة المفاتيح، الـ Space سيعيد التشغيل تلقائياً (Building...).
بعد دقيقة أو دقيقتين، سيتحول إلى **Running**.
البوت سيعمل 24/7 (أحياناً يتوقف إذا لم يستخدم، Hugging Face يعيد تشغيله عند الحاجة أو تلقائياً).

---

### 7. بديل آخر: Render.com (مجاني)
إذا ما تحب Hugging Face، تقدر تستخدم **Render**:

1. اعمل حساب في [Render.com](https://render.com).
2. ارفع مجلد `filebot_pro` على مستودع GitHub خاص بك.
3. في Render، اختر **New +** -> **Web Service**.
4. اربط حساب GitHub واختر المستودع.
5. اختر **Docker** كـ Runtime.
6. الخطة **Free**.
7. في **Environment Variables**، أضف: `API_ID`, `API_HASH`, `BOT_TOKEN`.
8. اضغط **Create Web Service**.

**ملاحظة:** الـ Free Tier في Render قد يتوقف عن العمل بعد 15 دقيقة من عدم النشاط، لذا يفضل استخدام خدمة "Uptime Robot" لعمل ping عليه (أو الترقية لـ Starter بـ 7$/شهر).

---

##  ملاحظات
- البوت يستخدم نظام **Stream Upload**، يعني ما يحتاج مساحة تخزين كبيرة في السيرفر.
- يرفع الملفات مباشرة إلى `nekoo.ru`.
- يدعم حتى 2GB لكل ملف.
