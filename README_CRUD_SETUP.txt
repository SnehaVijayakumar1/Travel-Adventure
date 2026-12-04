TravelAdventure Django — Booking CRUD setup

1. Extract this folder. Open a terminal in the folder containing manage.py.
2. Recommended: create and activate a virtual environment.
   python -m venv .venv
   .venv\Scripts\Activate.ps1
3. Install Django (the project was created with Django 6.1.x):
   python -m pip install "Django>=5.2,<6.2"
4. Create/update database tables:
   python manage.py migrate
5. Create an administrator account:
   python manage.py createsuperuser
6. Start the site:
   python manage.py runserver
7. Website: http://127.0.0.1:8000/
   Travel booking totals: http://127.0.0.1:8000/admin/ (travel booking totals)
   Django model administration: http://127.0.0.1:8000/django-admin/
Django model administration: http://127.0.0.1:8000/django-admin/
   Admin booking management center: http://127.0.0.1:8000/bookings/admin-center/

Permissions:
- Signed-in customers can create bookings and view only their own bookings.
- Customers do not get edit/delete controls, and direct access to admin CRUD routes is blocked.
- Staff/superusers can see all bookings, create/edit/delete them in the custom Booking Management Center, and use Django admin.
- The TravelBooking model is registered in Django admin.

Security note: only use a trusted administrator account for staff access. The development server is not for production.
