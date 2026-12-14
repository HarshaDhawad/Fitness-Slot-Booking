# Fitness Slot Booking

A full-stack fitness class booking demo built with React and Django REST Framework. Browse class sessions, reserve a place, join a waitlist when a session is full, review bookings and cancel a reservation.

> **Portfolio/demo project:** Authentication, payment processing and production-grade personal-data controls are not implemented. Do not use this application for real customer data without adding those safeguards.

## Features
- Browse sessions and filter by class type or date.
- Book a place or join the waitlist when a class is full.
- View bookings and cancel a reservation.
- Promote the next waitlisted person when a place becomes available.
- Paginated class listing and responsive React interface.

## Stack
- **Frontend:** React 18, Create React App
- **Backend:** Python, Django, Django REST Framework
- **Database:** SQLite for local development

## Repository layout
```text
backend/   Django project, API, models and tests
frontend/  React application
.github/   Continuous integration workflow
.env.example
README.md
```

## Run locally
### Requirements
Python 3.10+, Node.js 20 LTS, npm and Git.

### 1. Clone
```bash
git clone https://github.com/HarshaDhawad/Fitness-Slot-Booking.git
cd Fitness-Slot-Booking
```

### 2. Backend
```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r backend/requirements.txt
# Copy .env.example to backend/.env and set a private DJANGO_SECRET_KEY
cd backend
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
The API runs at http://127.0.0.1:8000/. Sign in to Django admin at http://127.0.0.1:8000/admin/ and create class sessions before booking.

### 3. Frontend (second terminal)
```bash
cd frontend
npm install
npm start
```
Open http://localhost:3000. During local development, the React dev server proxies /api requests to Django.

### 4. Checks
```bash
cd backend && python manage.py check && python manage.py test
cd ../frontend && npm test -- --watchAll=false && npm run build
```

## API
| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/list/` | List classes; optional `class_type`, `date`, `page`, `page_size` |
| POST | `/api/book/` | Book or join waitlist; JSON: `{"name":"Asha","class_id":1}` |
| POST | `/api/cancel/` | Cancel; JSON: `{"booking_id":1}` |
| GET | `/api/booking-details/` | Filter bookings by `class_id` or class `date` |

## Screenshots
The images below are retained from the original project.

### Book a class
![Book a class](https://github.com/user-attachments/assets/a98d3ccc-8fae-42fc-b214-a68e65f36734)
### View bookings
![View bookings](https://github.com/user-attachments/assets/5951c4d5-ec52-4a87-b6b6-dabb94b5ed4b)
### Cancel a booking
![Cancel a booking](https://github.com/user-attachments/assets/903af339-fe15-4019-93f4-0a1734e8a805)
### Filter bookings
![Filter bookings](https://github.com/user-attachments/assets/2a4de56f-ea82-4583-8da5-a62e2e1fd7c1)
### Waitlist
![Waitlist](https://github.com/user-attachments/assets/da83d20c-ebf2-422f-a699-03647a1c5aae)

## Deployment notes
Set a unique secret key, `DJANGO_DEBUG=False`, allowed hosts, CORS and CSRF trusted origins in the hosting environment. Configure a production database and authentication before making the service public. SQLite is intended for local development.

## License
No license is currently specified. Contact the repository owner before reusing this project.
