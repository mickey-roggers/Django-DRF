# Django REST Framework Project

A Django project implementing REST APIs with Django REST Framework (DRF). This repository contains the backend API code, serializers, views, URL routing, and any DRF-specific configuration.

## Features

- Django + Django REST Framework API endpoints
- Models, serializers, viewsets, and routers
- Pagination, authentication, and permissions (if configured)

## Getting started

1. Clone the repository

```bash
git clone https://github.com/mickey-roggers/Django-DRF.git
cd Django-DRF
```

2. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .\.venv\Scripts\activate
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Configure environment variables

Create a `.env` file (or export env vars) with at least:

```
DJANGO_SECRET_KEY=replace-with-secret
DEBUG=True
DATABASE_URL=sqlite:///db.sqlite3
```

5. Apply migrations and run the server

```bash
python manage.py migrate
python manage.py createsuperuser  # optional
python manage.py runserver
```

Open http://127.0.0.1:8000/ or the configured API root.

## Tests

Run project tests using pytest or Django test runner if present:

```bash
pytest -q
# or
python manage.py test
```

## Notes

- If this repo is a code sample or exercise, add any specific instructions for endpoints, sample requests, or example clients here.
- Remove any checked-in virtual environments (e.g., `venv/` or `V-env/`) from the repository and add them to `.gitignore` if present.

## Contributing

Fork, create a branch, and open a pull request with a clear description and testing steps.
