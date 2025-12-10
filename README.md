# Backend Project

Django REST API implementing authentication (JWT) and Products CRUD with pagination, search, filtering and sorting.

## Setup

1. Create virtual env and activate
   - python -m venv venv
   - venv\Scripts\activate (Windows) or source venv/bin/activate (mac/linux)

2. Install requirements
   - pip install -r requirements.txt

3. Ensure `.env` exists in project root and contains SECRET_KEY and settings.

4. Run migrations:
   - python manage.py makemigrations
   - python manage.py migrate

5. Create superuser (optional):
   - python manage.py createsuperuser

6. Run server:
   - python manage.py runserver

## Endpoints
- POST /api/auth/signup/
- POST /api/auth/login/ (uses simplejwt TokenObtainPairView)
- POST /api/auth/token/refresh/
- GET  /api/auth/me/
- GET  /api/products/
- POST /api/products/ (admin only)
- GET/PUT/DELETE /api/products/<uuid:id>/
