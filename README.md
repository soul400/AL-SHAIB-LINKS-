# الشايب | AL SHAIB
موقع ثابت، بلا خادم ولا خطوة بناء.

## تغيير الروابط
افتح `index.html` وابحث عن `id="config"`، وضع رابط كل حساب في `url` (يبدأ بـ https، والبريد بـ mailto). الرابط الفارغ لا يظهر، والرابط من نطاق غير نطاق المنصة يُرفض.
لإضافة حساب: انسخ سطراً وغيّر `id`، وتظهر له أيقونة رابط عامة تلقائياً. للحذف: احذف السطر. للترتيب: انقل الأسطر.

## الصورة والنبذة
ضع صورة مربعة (يفضل 400×400 وأقل من 80KB) باسم `assets/profile.webp`، ثم اكتب `"image": "./assets/profile.webp"`. النبذة في `profile.bio` و`tagline`.

## البث
ضع `liveUrl` و`profileUrl` (روابط TikTok). وقت البث `"isLive": true` وبعده `false`. الحالة يدوية ولا تُكتشف تلقائياً.

## النشر على GitHub Pages
1. ارفع محتويات المجلد (وليس المجلد نفسه) إلى جذر المستودع `soul400/AL-SHAIB-LINKS`، ومنها `.nojekyll`.
2. من Settings ← Pages اختر Deploy from a branch ثم `main` و`/ (root)`.
3. الرابط: https://soul400.github.io/AL-SHAIB-LINKS/

عند استخدام نطاق خاص غيّر `website.url` وكذلك `canonical` و`og:url` و`og:image` و`twitter:image` في رأس الصفحة.

## تعديلات تحتاج انتباهاً
- تعديل الإعدادات (JSON) لا يؤثر على الحماية.
- تعديل كتلة `<style>` أو `<script>` يتطلب تحديث بصمة sha256 في وسم CSP: `python3 update-csp.py`
- العنوان والوصف وصورة المعاينة ثابتة في HTML، فعدّلها هناك.
