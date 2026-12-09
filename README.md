# Javohir Data — Django site

Premium portfolio + mentoring site for **Javohir Orziqulov** — UZ / RU / EN.

## Run locally

```bash
cd "C:\Users\Asus Tuf A16\Downloads\javohir"
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Links

- Telegram DM: https://t.me/just_585  
- Channel: https://t.me/code_with_javohir  
- Courses: https://codewith.pythonanywhere.com/courses/  
- Phone: +998 90 446 42 49  

## PythonAnywhere (brief)

```bash
cd ~
git clone <your-repo-url> javohir
cd ~/javohir
mkvirtualenv javohir --python=python3.10
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
```

WSGI: add project path, then `from config.wsgi import application`.  
Static: `/static/` → `.../staticfiles`. Reload web app.

## Edit copy

All UZ/RU/EN strings: `portfolio/i18n.py`
