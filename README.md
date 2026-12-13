# Django Blog with Rich-Text Editor

Simple blog: public post list and detail pages, posts written in the Django admin with a CKEditor 5 rich-text editor (images, tables, code blocks, embeds).

## Features
- Post list (newest first) and detail pages
- Admin authoring with CKEditor 5, including inline image upload
- Featured image per post
- Categories: one per post, with a `/category/<slug>/` page and links on list/detail pages
- Auto-generated unique slugs

## Run with Docker

```bash
cp .env.example .env   # set DJANGO_SECRET_KEY
docker compose up --build
docker compose exec web python manage.py createsuperuser
```

Blog: http://localhost:8000 · Admin: http://localhost:8000/admin/ (bound to localhost only).

## Run locally

```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # set DJANGO_SECRET_KEY; DJANGO_DEBUG=True for dev
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Tests

```bash
python manage.py test
```

## Environment variables

| Name | Purpose |
|------|---------|
| `DJANGO_SECRET_KEY` | Required, no default |
| `DJANGO_DEBUG` | `True`/`False`, default `False` |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated, default `localhost,127.0.0.1` |

## Notes
- SQLite; uploads go to `media/`. Both are git-ignored.
- Uploads are served by Django itself: fine for a demo, use nginx or object storage for real traffic.
- Post content is rendered unescaped (`|safe`), so only trust staff accounts to write posts.
