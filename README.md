# LitreVault — Fuel & Generator Operations Tracker

LitreVault is a Django web application for homes, offices and small businesses that rely on generator backup. It brings fuel purchases, generator runtime, estimated fuel consumption and servicing costs into one simple workspace.

## Features
- Authenticated, per-user workspaces. A user can only view or change their own records.
- Dashboard metrics for fuel spend, litres purchased, runtime hours and maintenance expenses.
- Create, view, edit and delete fuel purchase, generator run and maintenance records.
- Search fuel purchases by vendor or fuel type.
- Export fuel purchase history to CSV.
- Read-only JSON endpoints for dashboard summary and recent purchase data.
- Django admin for administrative inspection.
- Responsive layout for desktop and mobile.

## Tech stack
- Python 3.10+
- Django 5.2 LTS-compatible range
- SQLite for the starter deployment (easy to replace with PostgreSQL)
- Django templates, HTML, CSS
- Django authentication, ORM, forms, class-based views and JSON responses
- CSV export using Python's standard `csv` module

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```
Open http://127.0.0.1:8000.

Run the automated test suite with `python manage.py test`.

**Demo account:** `tester` / `TesterPass123!` (created by `seed_demo`). Change or remove this account before any public production deployment. The sample records are illustrative only.

## Useful routes
- `/` — dashboard
- `/purchases/` — fuel purchase history
- `/runs/` — generator runtime log
- `/maintenance/` — service history
- `/purchases/export/` — CSV export
- `/api/summary/` — authenticated JSON metrics
- `/api/purchases/` — authenticated JSON purchase records (up to 100)
- `/admin/` — Django admin

API endpoints require an authenticated session. They are intended as same-origin endpoints for the portfolio demonstration, not a public unauthenticated API.

## Deploy (Render or another Python host)
1. Push this project to a Git repository.
2. Create a Python web service with build command `./build.sh` and start command `gunicorn config.wsgi:application --bind 0.0.0.0:$PORT`.
3. Set `SECRET_KEY` to a strong random value, `DEBUG=False`, and `ALLOWED_HOSTS` to the deployed hostname.
4. Set `CSRF_TRUSTED_ORIGINS` to the full HTTPS origin, for example `https://your-app.onrender.com`.
5. Run `python manage.py createsuperuser` after deployment if admin access is required.
6. For persistent production data, configure PostgreSQL and a persistent database service. SQLite is suitable for local evaluation, not multi-instance production hosting.

## Data model
- `FuelPurchase`: purchase date, fuel type, vendor, litres, unit price and notes.
- `GeneratorRun`: date, runtime hours, estimated fuel used, purpose and notes.
- `MaintenanceRecord`: service date, work item, cost, optional next service date and notes.

Every business record is owned by a Django user. List, edit and delete views scope queries to the signed-in user to prevent cross-account access.

## Portfolio handover
See `PORTFOLIO_SUBMISSION.md` for the prepared project description and fields that need real student/defense details. `screenshots/` contains UI preview images built from illustrative sample data; they are not screenshots of a deployed server.

## Before production
- Replace the development secret key and configure environment variables.
- Use PostgreSQL or another persistent managed database.
- Configure HTTPS, backups, log monitoring and an appropriate privacy notice.
- Remove the demo account and sample data, or reset the demo password.
- Review business assumptions: generator fuel usage is manually estimated and not connected to a physical sensor.
