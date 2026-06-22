# MedCare HMS — Django Hospital Management Dashboard

A Django web app with **Patient, Doctor, Appointment, Drug, and Prescription**
models, full CRUD (Create/Read/Update/Delete), a dashboard with live stats,
and login/logout authentication. Configured to use **MySQL**.

## 1. Project structure

```
hospital_project/
├── manage.py
├── requirements.txt
├── hms_project/          # project settings/urls
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── hospital/              # the app
    ├── models.py          # Patient, Doctor, Appointment, Drug, Prescription
    ├── forms.py
    ├── views.py
    ├── urls.py
    ├── admin.py
    └── templates/
        ├── hospital/       # dashboard + CRUD pages
        └── registration/   # login page
```

## 2. Install requirements

You need **Python 3.10+** and **MySQL Server** installed and running.

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

> If `mysqlclient` fails to install on Windows, download the matching
> wheel from a prebuilt source, or install via `pip install pymysql` and
> switch the `ENGINE` to use PyMySQL instead (let me know if you need that
> version — it avoids needing MySQL C build tools).

## 3. Create the MySQL database

Log into MySQL and run:

```sql
CREATE DATABASE hms_db CHARACTER SET utf8mb4;
CREATE USER 'hms_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON hms_db.* TO 'hms_user'@'localhost';
FLUSH PRIVILEGES;
```

(Or just use your existing `root` user — your choice.)

## 4. Update database credentials

Open `hms_project/settings.py` and edit the `DATABASES` section:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'hms_db',
        'USER': 'hms_user',          # or 'root'
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

## 5. Run migrations (creates all tables in MySQL)

```bash
python manage.py makemigrations
python manage.py migrate
```

This creates the `hospital_patient`, `hospital_doctor`,
`hospital_appointment`, `hospital_drug`, and `hospital_prescription`
tables in MySQL, plus Django's built-in auth tables (for login/logout).

## 6. Create a login account (superuser)

```bash
python manage.py createsuperuser
```

Follow the prompts (username, email, password). This account logs into
both the dashboard and `/admin/`.

## 7. Run the server

```bash
python manage.py runserver
```

Visit **http://127.0.0.1:8000/** — you'll be redirected to the login page.
Log in with the superuser you created. After login you land on the
**Dashboard**, with navigation to Patients, Doctors, Appointments, Drugs,
and Prescriptions — each with Add / Edit / Delete.

The Django admin panel is also available at **http://127.0.0.1:8000/admin/**
if you want a quick way to bulk-add data.

## 8. Notes for your homework write-up

- **Models**: `hospital/models.py` — 5 models with realistic fields and
  ForeignKey relationships (Appointment links Patient+Doctor;
  Prescription links Patient+Doctor+Drug+optional Appointment).
- **Authentication**: uses Django's built-in `django.contrib.auth`
  (`LoginView` / `LogoutView`), so passwords are hashed and sessions are
  handled securely out of the box. All dashboard pages are protected by
  `@login_required`.
- **Database**: MySQL via `mysqlclient`, configured in `settings.py`.
- **CRUD**: every model has list/add/edit/delete views and templates.
- You can extend this further — e.g. add a `Role` field to restrict
  doctors to only their own appointments — if your assignment calls for
  more advanced access control.
