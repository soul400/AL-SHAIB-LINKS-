# الحماية والخصوصية
- لا كوكيز ولا localStorage ولا تتبع ولا تحليلات ولا طلبات لخدمات خارجية. رمز QR يولَّد داخل المتصفح.
- CSP عبر meta مع بصمات sha256، بدون unsafe-inline أو unsafe-eval.
- الروابط تُفحص بـ new URL: يُقبل https فقط (و mailto للبريد) مع فحص نطاق المنصات المعروفة.
- النصوص تُعرض بـ textContent، والروابط الخارجية بـ noopener noreferrer.

## حدود الاستضافة
GitHub Pages لا يتيح ضبط رؤوس HTTP، لذلك لا تتوفر حماية `frame-ancestors` / `X-Frame-Options` ضد التضمين. فعّل "Enforce HTTPS" والتحقق بخطوتين على حساب GitHub.

كل ما في الملفات علني، فلا تضع فيها أسراراً أو أرقاماً خاصة.

## مكونات خارجية محلية
qrcode-generator (MIT)، خطا Reem Kufi و Tajawal (OFL)، أيقونات Simple Icons (CC0). شعارات المنصات علامات تجارية لأصحابها.
