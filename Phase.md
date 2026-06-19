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