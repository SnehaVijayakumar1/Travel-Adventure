TravelAdventure Django — EXP 6 to 10 final project

This is an upgraded copy of the supplied TravelAdventure project. It retains its travel landing page, customer booking CRUD, and staff booking management center, and adds secure signup/login/logout, account profiles with validated avatar uploads, booking pagination, deployment files, and Git branch history.

WINDOWS / VS CODE QUICK START
1. Extract the ZIP, then in VS Code open the folder that directly contains manage.py.
2. In VS Code Terminal (PowerShell), run these commands one at a time:
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   python manage.py migrate
   python manage.py runserver
3. Open http://127.0.0.1:8000/

If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, then activate again. Or skip activation and use `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`, then use that same interpreter for `manage.py` commands.

Create a staff/admin user with `python manage.py createsuperuser`; staff can open `/admin/` or `/bookings/admin-center/` to see total booking counts and manage all customer bookings. Django model administration remains available at `/django-admin/`. Normal users can sign up, make bookings, update their profile at `/profile/`, and manage their own bookings. Logout is a CSRF-protected POST action. Booking lists show 8 customer records or 12 staff records per page, with a visible page count and previous/next controls.

Profile images are stored as ordinary files and checked using Python's standard library. Pillow is not used or required. Only JPG/JPEG/PNG, at most 5 MB and 4096 × 4096 pixels, are accepted.

See DEPLOYMENT.md for Render setup and GIT_SETUP.md for GitHub instructions. The deployment blueprint expects a PostgreSQL URL and uses a persistent disk for uploaded photos. The supplied original SQLite database is kept in the working copy but excluded from Git; migrations create the profile table automatically.
