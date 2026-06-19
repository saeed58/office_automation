CREATE DATABASE office_automation_db;

CREATE USER office_automation_user WITH PASSWORD 'qwe123!@#';

ALTER ROLE office_automation_user SET client_encoding TO 'utf8';
ALTER ROLE office_automation_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE office_automation_user SET timezone TO 'Asia/Tehran';

GRANT ALL PRIVILEGES ON DATABASE office_automation_db TO office_automation_user;
