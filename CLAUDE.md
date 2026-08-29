# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Stack

Django 6.1 REST API. Django REST Framework + `djangorestframework-simplejwt` for JWT auth, SQLite for storage, single app (`fleet`). Config loaded from `.env` via `python-dotenv`.

## Conventions

- Strings use single quotes throughout (`'like_this'`, not `"like_this"`).
- Model/serializer/field names are `snake_case`; classes (models, serializers, views, permissions) are `PascalCase`.
- Choice fields follow one fixed pattern: UPPER_SNAKE_CASE class attributes whose value equals the attribute name (e.g. `IDLE = 'IDLE'`), collected into a `*_CHOICES` list of `(CONSTANT, 'Human Label')` tuples (e.g. `STATE_CHOICES`, `COMMAND_CHOICES`, `STATUS_CHOICES`).
- Serializers declare fields explicitly via `Meta.fields = [...]` — never `'__all__'`.
- Serializer classes are named `<Model>Serializer` for `ModelSerializer`s, or `<Purpose>RequestSerializer` for plain input-only `Serializer`s (e.g. `CommandRequestSerializer`).
- ViewSets are named `<Model>ViewSet` and extend `viewsets.ModelViewSet`.
- Custom viewset endpoints use `@action(detail=True, methods=['post'])`; per-action auth overrides are passed inline via `permission_classes=[...]` on the decorator rather than branching inside the method.
- Permission classes are named `Is<Role>`, extend `BasePermission`, and implement `has_permission(self, request, view)`.
- Middleware is class-based with `__init__(self, get_response)` / `__call__(self, request)`, and logs via `logging.getLogger(__name__)`.
- Tests are `TestCase` subclasses using DRF's `APIClient`; test methods are `test_<scenario_in_snake_case>`, and private setup helpers are prefixed with a single underscore (e.g. `_get_token`, `_auth_client`).
