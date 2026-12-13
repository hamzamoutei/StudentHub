# StudentHub

A lightweight student-record management application built with Django. StudentHub provides a simple interface to create, view, update, and delete student records.

## Features

- Add students with a name and email address
- View the student directory
- Edit existing student details
- Delete records using a POST request with CSRF protection
- Validate email addresses and prevent duplicate email records
- Django admin integration
- Success notifications and basic automated tests

> **Privacy note:** This application stores student names and email addresses only. It does not collect or store student passwords.

## Tech stack

- Python 3.10+
- Django 5.x
- SQLite (development database)
- Bootstrap 4 assets bundled in `etudiant/static/`

## Project structure

```text
StudentHub/
├── etudiant/
│   ├── migrations/
│   ├── static/etudiant/
│   ├── templates/etudiant/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
├── myProject/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── manage.py
├── requirements.txt
└── README.md
```

## Getting started

### 1. Requirements

Install Python 3.10 or newer.

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Apply database migrations

```bash
python manage.py migrate
```

### 5. Start the development server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Admin panel

Create an administrator account:

```bash
python manage.py createsuperuser
```

Then open http://127.0.0.1:8000/admin/.

## Run tests

```bash
python manage.py test
```

## Configuration

The project includes development-friendly defaults. Before deployment, set environment variables:

- `DJANGO_SECRET_KEY`: a long, random secret key
- `DJANGO_DEBUG=0`: disables debug mode
- `DJANGO_ALLOWED_HOSTS`: comma-separated hostnames, for example `example.com,www.example.com`

Do not use the development secret key or `DEBUG=True` in production. Use a production-ready database and configure HTTPS, static-file serving, backups, and Django's deployment checklist before publishing the application.

## Main routes

| URL | Method | Purpose |
|---|---|---|
| `/` | GET, POST | List students and add a student |
| `/<id>/` | GET, POST | Edit a student |
| `/delete/<id>/` | POST | Delete a student |
| `/admin/` | Django admin | Administration |

## License

No license has been specified yet. Add a `LICENSE` file before distributing the project if you want to grant reuse permissions.
