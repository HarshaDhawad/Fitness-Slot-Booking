# Fitness Slot Booking

A full-stack fitness class booking demo built with React and Django REST Framework. Visitors can browse upcoming sessions, reserve a place, join a waitlist when a class is full, look up bookings, and cancel reservations.

> **Portfolio/demo project:** Authentication and per-user booking ownership are not implemented. The demo must not be used with real customer data or exposed as a public booking service until authentication, authorization, production database and operational safeguards are added.

## Features

- Browse and filter sessions by class type or date.
- Reserve an available place or join a FIFO waitlist when a class is full.
- Look up bookings by class ID or class date.
- Cancel a reservation when more than 30 minutes remain before class start.
- Automatically promote the first waitlisted member when a place is freed.
- Paginated class listing and responsive React interface.

## Stack

- **Frontend:** React 18 and Create React App
- **Backend:** Python, Django and Django REST Framework
- **Database:** SQLite for local development and CI test data
- **Browser tests:** Playwright with Chromium
- **CI:** GitHub Actions (backend checks/tests, frontend tests/build, browser E2E)

## Repository layout

```text
backend/                  Django project, API, models, migrations and tests
frontend/                 React application and Playwright E2E tests
.github/workflows/        CI and isolated browser-test workflows
test-evidence/e2e/        Real browser screenshots captured in CI
.env.example
README.md
```

## Run locally

### Requirements

- Python 3.10 or later
- Node.js 20 LTS and npm
- Git

### 1. Clone the repository

```bash
git clone https://github.com/HarshaDhawad/Fitness-Slot-Booking.git
cd Fitness-Slot-Booking
```

### 2. Set up the Django backend

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
python3 -m pip install -r backend/requirements.txt
cp .env.example backend/.env
```

**Windows PowerShell**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install --upgrade pip
py -m pip install -r backend\requirements.txt
Copy-Item .env.example backend\.env
```

Open `backend/.env` and replace the `DJANGO_SECRET_KEY` placeholder with a private random value. For example, generate one with:

```bash
python -c "import secrets; print(secrets.token_urlsafe(64))"
```

Keep `DJANGO_DEBUG=True` for local development only. Do not commit `backend/.env`.

From the repository root, start the backend:

**macOS / Linux**

```bash
cd backend
python3 manage.py migrate
python3 manage.py createsuperuser
python3 manage.py runserver
```

**Windows PowerShell**

```powershell
cd backend
py manage.py migrate
py manage.py createsuperuser
py manage.py runserver
```

The API is available at http://127.0.0.1:8000/ and Django Admin at http://127.0.0.1:8000/admin/. Sign in to Django Admin and create future class sessions before testing bookings.

### 3. Start the React frontend

Open a **second terminal** at the repository root (the folder containing `backend` and `frontend`):

```bash
cd frontend
npm install
npm start
```

Open http://localhost:3000. During local development, the React dev server proxies `/api` requests to Django on port 8000. Keep both terminal processes running while using the app.

### 4. Run checks

From the repository root:

```bash
cd backend
python manage.py check
python manage.py test
cd ../frontend
npm test -- --watchAll=false
npm run build
```

The Playwright browser suite is run in GitHub Actions against an isolated, disposable SQLite database. It is not a replacement for reviewing the app's security and deployment configuration.

## API

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/list/` | List sessions; optional `class_type`, `date`, `page`, `page_size` |
| POST | `/api/book/` | Book or join waitlist; JSON: `{"name":"Asha","class_id":1}` |
| POST | `/api/cancel/` | Cancel a booking; JSON: `{"booking_id":1}` |
| GET | `/api/booking-details/` | Filter bookings by `class_id` or class `date` |

## Screenshots

These are **real screenshots captured by Playwright/Chromium** while the app and API were running in an isolated GitHub Actions environment. They are not design mockups.

### Book a class

![Fitness Slot Booking desktop home and class selection](test-evidence/e2e/01-desktop-home.png)

### Booking confirmation and waitlist

![Successful booking and waitlist response](test-evidence/e2e/02-booking-and-waitlist.png)

### View bookings

![Booking details filtered by class ID](test-evidence/e2e/03-booking-details.png)

### Filter bookings by date

![Bookings filtered by class date](test-evidence/e2e/04-filter-by-date.png)

### Cancel a booking

![Cancellation confirmation with waitlist promotion message](test-evidence/e2e/05-cancellation-confirmed.png)

### Waitlist promotion

![Waitlisted member promoted after a cancellation](test-evidence/e2e/06-waitlist-promotion.png)

### Cancellation time restriction

![Cancellation blocked within 30 minutes of class start](test-evidence/e2e/07-cancellation-window.png)

### Mobile layout

![Fitness Slot Booking mobile layout at 390 pixels wide](test-evidence/e2e/08-mobile-home.png)

## Test evidence

The [GitHub Actions browser workflow](https://github.com/HarshaDhawad/Fitness-Slot-Booking/actions/workflows/e2e.yml) starts the React and Django services in a temporary runner environment, seeds disposable classes, and exercises the main browser and API flows. Each successful run uploads the screenshots and Playwright report as a downloadable artifact.

## Deployment and security notes

SQLite is intended for local development and CI only. Before public or real-customer use, add authentication and per-user authorization for booking lookup and cancellation, configure a production database, secure secret management, production allowed hosts/CORS/CSRF settings, HTTPS, backups, logging, and operational monitoring. A passing demo test suite does not establish production readiness.

## License

No license is currently specified. Contact the repository owner before reusing this project.
