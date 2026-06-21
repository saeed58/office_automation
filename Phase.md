# Position‑Based Django Monolith
User
  │
  └── PositionAssignment
           │
           ▼
        Position
           │
           ▼
        Letter
           │
           ├── Referral
           ├── LetterDocument
           │        └── LetterDocumentVersion
           │
           └── LetterActionLog



# Phase 1

ساختار
[x] apps/ namespace
[x] split settings
[x] PostgreSQL
[x] Custom User
[x] BaseModel
[x] Department
[x] Position
[x] PositionAssignment
[x] Admin
تست‌های عملی
[x] python manage.py makemigrations
[x] python manage.py migrate
[x] python manage.py createsuperuser
[x] ورود به /admin/
[x] ساخت Department
[x] ساخت Position
[x] ساخت User
[x] ساخت PositionAssignment

# Phase 2

در پایان این فاز باید بتوانیم:

نامه بسازیم.
وضعیت نامه را با State Machine کنترل کنیم.
همه اقدامات مهم روی نامه را در Audit Log ثبت کنیم.
هیچ View یا Adminای مستقیماً business logic را اجرا نکند.
پایه آماده شود برای فاز بعدی یعنی Referral / ارجاع.

فعلاً هدف این فاز: هسته Letter + State + Audit است.

[ ] مدل Letter ساخته شده.
[ ] مدل LetterActionLog ساخته شده.
[ ] LetterStatus تعریف شده.
[ ] State Machine کار می‌کند.
[ ] LetterService ساخته شده.
[ ] create_letter کار می‌کند.
[ ] submit_for_review کار می‌کند.
[ ] approve_letter کار می‌کند.
[ ] sign_letter کار می‌کند.
[ ] number_letter کار می‌کند.
[ ] send_letter کار می‌کند.
[ ] archive_letter کار می‌کند.
[ ] Audit log برای هر اکشن ساخته می‌شود.
[ ] تغییر وضعیت نامعتبر خطا می‌دهد.
[ ] مدل‌ها در Admin قابل مشاهده‌اند.
[ ] Audit Log در Admin قابل تغییر/حذف نیست.

الان سیستم تو این قابلیت‌ها را دارد:

✅ ایجاد نامه

✅ گردش وضعیت

✅ امضا

✅ شماره‌گذاری

✅ ارسال

✅ بایگانی

✅ Audit کامل

اما هنوز ندارد:

❌ گردش بین سمت‌ها

❌ Inbox

❌ Sent box

❌ Pending actions

❌ ارجاع

❌ بازگشت نامه

# Phase 3

فاز ۳: Referral Core
هدف فاز ۳
در پایان این فاز سیستم باید بتواند:

نامه را از یک سمت به سمت دیگر ارجاع دهد.
کارتابل ورودی هر سمت را بسازد.
ارجاع‌های ارسالی هر سمت را ببیند.
ارجاع‌های در انتظار اقدام را تشخیص دهد.
وضعیت ارجاع را مدیریت کند.
ارجاع را مشاهده‌شده کند.
ارجاع را انجام‌شده کند.
ارجاع را برگشت دهد.
همه این عملیات را در Audit Log ثبت کند.

[ ] اپ referrals ساخته شده.
[ ] ReferralsConfig تنظیم شده.
[ ] اپ در INSTALLED_APPS اضافه شده.
[ ] مدل Referral ساخته شده.
[ ] ReferralStatus تعریف شده.
[ ] ارجاع از یک سمت به سمت دیگر کار می‌کند.
[ ] ارجاع به همان سمت خطا می‌دهد.
[ ] actor_user باید PositionAssignment فعال داشته باشد.
[ ] Inbox سمت مقصد کار می‌کند.
[ ] Sent سمت مبدأ کار می‌کند.
[ ] Pending سمت مقصد کار می‌کند.
[ ] mark_as_seen کار می‌کند.
[ ] complete_referral کار می‌کند.
[ ] return_referral کار می‌کند.
[ ] cancel_referral کار می‌کند.
[ ] Audit Log برای ارجاع ثبت می‌شود.
[ ] Admin ارجاع‌ها فعال است.

# Phase 4

کاربر الان چه نامه‌هایی در کارتابل دارد؟
چه نامه‌هایی را ارسال کرده؟
چه نامه‌هایی هنوز ندیده؟
چه نامه‌هایی اقدام شده؟

# Phase 5

تولید شماره نامه یکتا، قابل ردیابی، قابل تنظیم، و مقاوم در برابر Race Condition.

[ ] اپ numbering ساخته شد.
[ ] NumberingConfig اضافه شد.
[ ] app در INSTALLED_APPS ثبت شد.
[ ] مدل NumberingRule ساخته شد.
[ ] مدل NumberingSequence ساخته شد.
[ ] migration انجام شد.
[ ] قانون OFFICIAL_LETTER ساخته شد.
[ ] NumberingService.generate_number کار می‌کند.
[ ] شماره‌ها یکتا و ترتیبی هستند.
[ ] شماره‌ها بر اساس سال ریست می‌شوند.
[ ] شماره‌ها بر اساس department جدا می‌شوند.
[ ] LetterService.assign_official_number اضافه شد.
[ ] نامه Draft فقط یک بار شماره رسمی می‌گیرد.
[ ] Audit Log شماره‌گذاری ثبت می‌شود.

# Phase 6

Letter Attachments & Files

در این فاز می‌خواهیم برای نامه‌ها این قابلیت‌ها را اضافه کنیم:

فایل اصلی نامه
پیوست‌های نامه
نسخه‌بندی فایل‌ها
ذخیره امن مسیر فایل‌ها
محدودیت نوع و حجم فایل
ثبت Audit Log برای آپلود/حذف فایل
آماده‌سازی برای کنترل دسترسی دانلود در فازهای بعدی

[ ] اپ documents ساخته شد.
[ ] در INSTALLED_APPS ثبت شد.
[ ] MEDIA_ROOT و MEDIA_URL تنظیم شد.
[ ] مدل LetterDocument ساخته شد.
[ ] مدل LetterDocumentVersion ساخته شد.
[ ] validators.py ساخته شد.
[ ] سرویس upload_document پیاده شد.
[ ] سرویس upload_new_version پیاده شد.
[ ] سرویس deactivate_document پیاده شد.
[ ] selectors.py پیاده شد.
[ ] admin.py پیاده شد.
[ ] migration اجرا شد.
[ ] آپلود فایل تست شد.
[ ] نسخه جدید تست شد.
[ ] حذف نرم تست شد.
[ ] Audit Log آپلود/نسخه/حذف ثبت شد.

# Phase 7

فاز ۷ — Secure File Access & Download API
یعنی:
در فاز ۶ فایل‌ها را ذخیره کردیم، ولی هنوز اگر در development از MEDIA_URL استفاده شود، فایل‌ها مستقیم قابل مشاهده‌اند.

در فاز ۷ می‌خواهیم:

دانلود فایل فقط از طریق API/View امن انجام شود.
کاربر باید لاگین باشد.
کاربر باید از نظر سازمانی به نامه دسترسی داشته باشد.
فایل و سند باید فعال/معتبر باشند.
دانلود فایل در Audit Log ثبت شود.
معماری برای production آماده شود:
حالت ساده با Django FileResponse
حالت حرفه‌ای با Nginx X-Accel-Redirect

User Request
   ↓
Login Required
   ↓
Load Document Version
   ↓
Check Document Is Active
   ↓
Check User Access To Letter
   ↓
Log Download
   ↓
Return FileResponse or X-Accel-Redirect


[ ] DOCUMENT_DOWNLOADED به LetterActionType اضافه شد.
[ ] permissions.py ساخته شد.
[ ] user_can_access_letter پیاده‌سازی شد.
[ ] user_can_access_document_version پیاده‌سازی شد.
[ ] selector دریافت نسخه با id ساخته شد.
[ ] log_document_download به سرویس اضافه شد.
[ ] views.py برای دانلود امن ساخته شد.
[ ] urls.py documents تکمیل شد.
[ ] documents urls در urls اصلی include شد.
[ ] دانلود بدون login تست شد.
[ ] دانلود با user غیرمجاز تست شد.
[ ] دانلود با user مجاز تست شد.
[ ] Audit Log دانلود بررسی شد.
[ ] MEDIA direct serving در production غیرفعال/غیرعمومی شد.


# Phase 8

 Search, Filtering & Letter Query Engine
ن فاز یکی از مهم‌ترین قسمت‌های اتوماسیون اداری است.

در عمل بیشترین استفاده کاربران از سیستم جستجوی نامه‌هاست.

در سازمان‌ها معمولاً ۷۰٪ تعامل کاربر این است:

«نامه فلان شماره را پیدا کن»
«نامه‌های وارده امروز»
«نامه‌های ارجاع شده به من»
«نامه‌های پاسخ داده نشده»
«نامه‌های مربوط به فلان واحد»
پس ما در این فاز یک Query Engine حرفه‌ای برای نامه‌ها می‌سازیم.

پیاده‌سازی:

1️⃣ Letter Search API
جستجو بر اساس:

شماره نامه
موضوع
متن نامه
فرستنده
گیرنده
شماره اندیکاتور
تاریخ
2️⃣ فیلترهای حرفه‌ای
مثل:

نامه‌های وارده
نامه‌های صادره
نامه‌های ارجاع شده به من
نامه‌های ایجاد شده توسط من
نامه‌های یک واحد خاص
نامه‌های دارای پیوست
نامه‌های در یک بازه زمانی
3️⃣ Full‑Text Search
جستجو در:

subject
body
metadata
4️⃣ Pagination
برای performance:

مثلاً:

text
?page=1
?page_size=25
5️⃣ Sorting
مرتب‌سازی:

جدیدترین
قدیمی‌ترین
شماره نامه
تاریخ ایجاد


# Phase 9 
— Advanced Cartable / Inbox / Sent / Draft / Follow-ups
هدف این فاز
در این فاز می‌خواهیم کارتابل را حرفه‌ای‌تر کنیم و این بخش‌ها را بسازیم:

Inbox / وارده‌ها
نامه‌هایی که به سمت‌های فعال کاربر ارجاع شده‌اند.
Unread / خوانده‌نشده‌ها
ارجاع‌هایی که هنوز seen نشده‌اند.
Seen / مشاهده‌شده‌ها
نامه‌هایی که کاربر/سمت دیده است.
Sent / ارسالی‌ها
نامه‌هایی که توسط سمت‌های کاربر ایجاد یا ارسال شده‌اند.
Drafts / پیش‌نویس‌ها
نامه‌هایی که هنوز ارسال رسمی نشده‌اند.
Follow-ups / پیگیری‌ها
نامه‌هایی که deadline یا وضعیت پیگیری دارند.
Cartable counters / شمارنده‌ها
تعداد نامه‌های وارده، خوانده‌نشده، پیش‌نویس، پیگیری و…


[x] کاربر لاگین‌شده دارای سمت فعال باشد.
[x] request.current_position مقدار بگیرد.
[x] Inbox بر اساس to_position فیلتر کند.
[x] فقط ارجاع‌های PENDING نمایش داده شوند.
[x] داده‌ها در template نمایش داده شوند.
[x] سیستم وابسته به User-Based cartable نباشد.
[x] مشکل duplicate referral شناسایی شده باشد.
[ ] جلوگیری از duplicate referral هنوز انجام نشده و برای فاز بعد ثبت شده باشد.

# Phase 10

در این فاز می‌خواهیم برای بخش‌های اصلی سیستم، templateهای حرفه‌ای بسازیم:

Layout اصلی پنل
داشبورد
کارتابل دریافتی
کارتابل ارسالی
پیش‌نویس‌ها
بایگانی
صفحه جزئیات نامه
فرم ایجاد نامه
صفحه ارجاع نامه
تاریخچه عملیات نامه
مدیریت سمت فعال کاربر
فعلاً لازم نیست همه منطق نهایی‌شان کامل باشد؛ اما templateها باید طوری باشند که بتوانیم:

داده واقعی نمایش دهیم
مسیرها را تست کنیم
performance اولیه ببینیم
تعداد رکورد زیاد را تحمل کنیم
UX کارتابل را ارزیابی کنیم
بعداً HTMX را راحت اضافه کنیم


templates/
├── base.html
├── partials/
│   ├── _sidebar.html
│   ├── _topbar.html
│   ├── _messages.html
│   ├── _pagination.html
│   ├── _empty_state.html
│   ├── _status_badge.html
│   └── _confirm_modal.html
├── dashboard/
│   └── index.html
├── cartable/
│   ├── inbox.html
│   ├── sent.html
│   ├── drafts.html
│   ├── archive.html
│   └── pending.html
├── letters/
│   ├── detail.html
│   ├── create.html
│   ├── edit.html
│   ├── refer.html
│   └── print.html
├── organizations/
│   └── switch_position.html
└── errors/
    ├── 403.html
    ├── 404.html
    └── 500.html
