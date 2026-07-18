# DPro Heroku Deployment Assignment

This English Django blog application is configured for safe, repeatable deployment to Heroku.

## Deployment features

- Gunicorn web process and automatic release-phase migrations in `Procfile`
- Heroku-supported Python 3.13 selected through `.python-version`
- Dependencies declared in `requirements.txt`
- PostgreSQL configuration through `DATABASE_URL`, with SQLite for local development
- Secret key, debug mode, and allowed hosts controlled through environment variables
- WhiteNoise static-file handling and production cookie/proxy settings
- Automated CRUD tests and Django deployment checks

## Local verification

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py test
python manage.py check --deploy
python manage.py runserver
```

The application is available at `/blog/`.

## Heroku configuration

Set `SECRET_KEY`, `DEBUG=False`, and `ALLOWED_HOSTS=<your-app>.herokuapp.com` as Heroku config variables. Heroku supplies `DATABASE_URL` when Postgres is attached, and every release runs migrations automatically.
