

# VENV
python -m venv .venv
.venv\Scripts\activate

# Instal Package 
python -m pip install django psycopg[binary] python-decouple pillow

python -m pip freeze > requirements.txt

django-admin startproject config .

python manage.py startapp core app/core
python manage.py startapp accounts app/accounts
python manage.py startapp organizations app/organizations
python manage.py startapp letters app/letters
python manage.py startapp referrals app/referrals
python manage.py startapp attachments app/attachments
python manage.py startapp delegations app/delegations
python manage.py startapp audit app/audit

# PostgreSQL
docker pull postgres
###### run Dicker ######
docker run -d --name postgres-db -e POSTGRES_USER=admin -e POSTGRES_PASSWORD=123456 -e POSTGRES_DB=mydb -p 5432:5432 -v postgres_data:/var/lib/postgresql/data postgres
###### or  docker-compose.yml######
version: "3.9"

services:
  postgres:
    image: postgres:16
    container_name: postgres-DB-Automation
    restart: always
    environment:
      POSTGRES_USER: admin
      POSTGRES_PASSWORD: 123456
      POSTGRES_DB: mydb
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:

##########RUN Compose###########
docker compose up -d
# Connection to DB
حالا PostgreSQL روی این آدرس در دسترس است:


localhost:5432

اطلاعات اتصال:

Host: localhost
Port: 5432
User: admin
Password: 123456
Database: mydb

####################
docker exec -it postgres-db psql -U admin -d mydb



############# Permision

docker exec -it postgres-DB-Automation psql -U admin -d office_automation_db

ALTER DATABASE office_automation_db OWNER TO office_automation_user;
ALTER SCHEMA public OWNER TO office_automation_user;

GRANT ALL PRIVILEGES ON DATABASE office_automation_db TO office_automation_user;
GRANT ALL ON SCHEMA public TO office_automation_user;

\q