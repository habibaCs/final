Restaurant Management System (Django) - Modern Dashboard
-------------------------------------------------------

What this includes:
- Django project 'restaurant_project' with three apps: menu, orders, customers
- Models, admin registration, basic views and templates
- Modern dashboard (Bootstrap 5 + Font Awesome) with transitions and icons
- Static assets (CSS/JS) and sample templates

How to run:
1. Create a virtualenv and activate it:
   python -m venv venv
   source venv/bin/activate   # on Windows: venv\Scripts\activate

2. Install dependencies:
   pip install -r requirements.txt

3. Apply migrations:
   python manage.py migrate

4. Create a superuser to access Django admin (optional):
   python manage.py createsuperuser

5. Run the dev server:
   python manage.py runserver

Notes:
- This is a starter scaffold implementing the PDF spec. You can extend templates, add JS, and
  wire in more advanced UI libraries (Tailwind, Alpine, React) later.
