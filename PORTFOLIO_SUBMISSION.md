# Portfolio submission — LitreVault

**Student Name:** Chiemezie

**Project Title:** LitreVault — Fuel & Generator Operations Tracker

**Short Description:** A Django application that helps homes and small businesses record generator fuel purchases, monitor runtime and estimated fuel consumption, and keep track of maintenance expenses and service dates.

**Project Type:** Full-stack web application

**Programme:** Fullstack Engineering Training

**Phase:** Phase 1 — Python Practical Project

**Technologies:** Python, Django, SQLite, Django ORM, Django Authentication, HTML, CSS, JavaScript-free progressive interface, JSON, CSV

**GitHub Repository:** [ADD REPOSITORY URL AFTER PUBLISHING]

**Demo Video:** [ADD DEMO VIDEO URL AFTER RECORDING]

**Screenshots:** `screenshots/`

## THE PROBLEM
Homes, offices and small businesses that depend on generator backup often record fuel purchases, operating hours and repairs in notebooks or scattered messages. This makes it difficult to understand running costs, compare fuel use over time or remember the next service date.

## SOLUTION
LitreVault provides one authenticated workspace for logging fuel purchases, generator runs and maintenance. A dashboard summarises the records so users can see how much fuel they have purchased, how much they have spent and how many operating hours have been logged.

## KEY FEATURES
- Sign-in protected personal workspaces.
- Dashboard summary of fuel spending, litres purchased, generator runtime and maintenance cost.
- Fuel purchase records with fuel type, vendor, quantity and price per litre.
- Generator runtime records with duration, purpose and estimated fuel consumption.
- Maintenance history with cost and optional next-service date.
- Search, edit and delete actions for records.
- Downloadable CSV purchase report.
- Authenticated JSON endpoints for dashboard summary and purchase records.

## TECHNICAL IMPLEMENTATION
The project uses Django's built-in authentication and session middleware to protect the application. Django models define `FuelPurchase`, `GeneratorRun` and `MaintenanceRecord`, each linked to the authenticated user through a foreign key. Model forms validate user input, class-based views handle create/read/update/delete operations, and querysets are filtered by the current user. The dashboard uses ORM aggregation for totals. A JSON response provides summary and purchase data, while Python's `csv` module generates a downloadable report. SQLite stores the development data; the project can be configured for PostgreSQL on deployment.

## CHALLENGES AND LESSONS LEARNED
Suggested learning points to validate with the student during their defense:
- Designing related database models and linking each record to an authenticated user.
- Preventing one account from editing or viewing another account's records.
- Validating decimal values for quantities, prices and expenses.
- Calculating derived totals without storing duplicate values.
- Returning structured JSON and generating CSV files from database records.
- Separating models, forms, views, URLs and templates in a Django project.

Replace these suggested points with the student's own actual challenges and lessons from their implementation.

**Defense Status:** [TO BE CONFIRMED — do not mark defended until verified]

**Defense Date:** [ADD DATE OR N/A]
