# TravelAdventure on PythonAnywhere

This is the PythonAnywhere guide for the TravelAdventure Django project. Replace `NEWUSERNAME` with the username for the new PythonAnywhere account. The project folder used below is `/home/NEWUSERNAME/TravelAdventure`.

## 1. Upload and unpack the ZIP

1. In PythonAnywhere, open **Files** and upload `TravelAdventure_PythonAnywhere.zip` to your home folder.
2. Open **Consoles**, start a **Bash console**, and run:

```bash
cd ~
unzip TravelAdventure_PythonAnywhere.zip -d TravelAdventure
cd ~/TravelAdventure
ls
```

You should see `manage.py`, `requirements.txt`, and folders named `travel_project`, `bookings`, and `templates`.

## 2. Make a virtual environment and install packages

In the same Bash console, create a Python 3.13 environment and install this project's packages:

```bash
mkvirtualenv --python=python3.13 traveladventure
cd ~/TravelAdventure
pip install -r requirements.txt
```

This requirements file contains Django, `dj-database-url`, WhiteNoise, and `python-dotenv`. Gunicorn and the PostgreSQL driver are only in `requirements-deploy.txt` for Render; PythonAnywhere does not need them for this SQLite setup.

Use the same Python version when creating the website in the Web tab. If Python 3.13 is not available in your account, use Python 3.12 in both places.

## 3. Create the private `.env` settings file

Generate a secret key:

```bash
python -c "import secrets; print(secrets.token_urlsafe(50))"
```

Copy the output. In PythonAnywhere **Files**, open `/home/NEWUSERNAME/TravelAdventure/`, open `.env.pythonanywhere.example`, and use **Save as…** to create this file:

```text
/home/NEWUSERNAME/TravelAdventure/.env
```

In `.env`, replace the secret placeholder with the generated key and replace both occurrences of `your-new-username` with the new account's username:

```dotenv
DJANGO_SECRET_KEY=PASTE_YOUR_GENERATED_SECRET_HERE
DJANGO_DEBUG=false
DJANGO_ALLOWED_HOSTS=NEWUSERNAME.pythonanywhere.com
DJANGO_CSRF_TRUSTED_ORIGINS=https://NEWUSERNAME.pythonanywhere.com
```

Keep `.env` private. Do not upload it to GitHub or send the secret to anyone. Leave `DATABASE_URL` and `MEDIA_ROOT` unset: the project will use the included SQLite database and its default `media/` folder.

## 4. Create the PythonAnywhere web app

1. Open **Web** and click **Add a new web app**.
2. Choose the new account's `NEWUSERNAME.pythonanywhere.com` address.
3. Choose **Manual configuration**, then choose the same Python version used above. Do not choose Django quickstart; this is an existing Django project.
4. In **Virtualenv**, enter:

```text
/home/NEWUSERNAME/.virtualenvs/traveladventure
```

If the Code section does not show Source code or Working directory fields, skip them. Those are optional; the WSGI file below sets the project path.

## 5. Set the PythonAnywhere WSGI file

On the Web tab, click the WSGI configuration file link. This is the file provided by PythonAnywhere under `/var/www/`, not `travel_project/wsgi.py` inside the project. Replace its contents with this, changing `NEWUSERNAME`:

```python
import os
import sys
from pathlib import Path
from dotenv import load_dotenv

project_home = "/home/NEWUSERNAME/TravelAdventure"
if project_home not in sys.path:
    sys.path.insert(0, project_home)

load_dotenv(Path(project_home) / ".env")
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "travel_project.settings")

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

Save the WSGI file. The `.env` is loaded before Django starts.

## 6. Apply database migrations and collect static files

In the Bash console, run:

```bash
workon traveladventure
cd ~/TravelAdventure
set -a
source .env
set +a
python manage.py migrate
python manage.py collectstatic --noinput
```

The ZIP already includes `db.sqlite3`; migrations update that database without replacing it. If you want a clean, empty database instead, first make a backup and rename the file, then run the migrations:

```bash
mv db.sqlite3 db.sqlite3.backup
python manage.py migrate
```

To create an admin account, run:

```bash
python manage.py createsuperuser
```

## 7. Add static-file and uploaded-photo mappings

On the Web tab, under **Static files**, add these mappings, replacing `NEWUSERNAME`:

| URL | Directory |
| --- | --- |
| `/static/` | `/home/NEWUSERNAME/TravelAdventure/staticfiles` |
| `/media/` | `/home/NEWUSERNAME/TravelAdventure/media` |

The project uses `STATIC_ROOT = BASE_DIR / "staticfiles"` and `MEDIA_ROOT = BASE_DIR / "media"` by default. The mappings serve the site's static files and uploaded profile photos.

## 8. Reload and check the new site

Click **Reload** on the Web tab. Then open:

```text
https://NEWUSERNAME.pythonanywhere.com/
```

Try registration, login, creating a travel booking, and uploading a profile photo. If you see an error, open the Web tab's **Error log** first. Check the username and folder paths in `.env` and the WSGI file, then reload after editing either file.

## Publish later changes

Upload changed project files to `/home/NEWUSERNAME/TravelAdventure`. In Bash, activate the virtualenv, run `python manage.py migrate` if database models changed, run `python manage.py collectstatic --noinput` if static files changed, and click **Reload** on the Web tab.
