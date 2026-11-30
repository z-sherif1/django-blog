# Django Blog

A simple blog built with Django templates, SQLite and function-based views.

## Features
- Post list with pagination (5 per page)
- Post detail page by slug
- Posts grouped by category
- Posts have an author and a published flag
- Posts and categories managed in the Django admin

## Tech stack
Python, Django, SQLite, HTML templates

## Project structure
- `blog/` models, views, URLs, templates
- `myblog/` project settings

## Run locally

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install django
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Add categories and posts in http://127.0.0.1:8000/admin/ (mark posts as published to see them).
