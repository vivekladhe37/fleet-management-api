# Fleet Management API

A Django REST Framework API for managing a fleet of robots — creating robots, sending them commands, ingesting telemetry, and admin-only decommissioning. Built as a practice project to work through DRF patterns: JWT auth, viewset actions, custom permissions, and middleware. Not a deployed product.

## What it does

- **Robot** model — `robot_id` (unique), `state` (`IDLE` / `EXECUTING` / `BLOCKED` / `CHARGING` / `OFFLINE` / `ERROR`), `battery_level`, `current_mission`.
- **Mission** model — linked to a robot, a `command` (`MOVE` / `PICK` / `CHARGE`), optional `destination`, and a `status` (`PENDING` / `IN_PROGRESS` / `COMPLETED` / `FAILED`).
- `RobotViewSet` (`ModelViewSet`) with three custom actions on top of standard CRUD:
  - `POST /api/robots/{id}/send_command/` — validates the command (a `MOVE` requires a `destination`), creates a `Mission`, returns `202 Accepted`.
  - `POST /api/robots/{id}/receive_telemetry/` — updates `battery_level` / `state` from a telemetry payload.
  - `POST /api/robots/{id}/decommission/` — admin-only (`IsAdminUser`), sets the robot `OFFLINE`.
- JWT authentication via `djangorestframework-simplejwt` (`/api/token/`, `/api/token/refresh/`). Default permission is `IsAuthenticatedOrReadOnly`.
- `RequestLoggingMiddleware` logs method, path, status code, and duration for every request.
- Test suite (`fleet/tests.py`, 11 tests): auth-required create, list/retrieve, valid/invalid/nonexistent-robot `send_command`, unauthenticated rejection, telemetry update, and decommission permission (admin succeeds, regular user gets `403`).

## Stack

Django 6.1, Django REST Framework 3.18, `djangorestframework-simplejwt` 5.5.1, SQLite, `python-dotenv` for config.

## Running it locally

```bash
pip install -r requirements.txt
cp .env.example .env   # then set your own SECRET_KEY
python manage.py migrate
python manage.py createsuperuser   # needed to test the admin-only decommission action
python manage.py runserver
```

Get a token, then call the API:

```bash
curl -X POST http://localhost:8000/api/token/ -d "username=<you>&password=<pw>"
curl -X POST http://localhost:8000/api/robots/ \
  -H "Authorization: Bearer <access_token>" \
  -d "robot_id=robot_1&battery_level=100"
```
