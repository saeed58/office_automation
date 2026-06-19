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


