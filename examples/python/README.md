# Python Example

Use DevGuard for Python, FastAPI, Flask, Django and library projects by mapping:

- `pyproject.toml`
- `requirements.txt`
- `src`
- package folders
- `tests`
- `migrations`
- `alembic`

Likely commands:

```bash
python -m pytest
pytest
python manage.py test
uv run pytest
poetry run pytest
```

Example smoke config:

```json
{
  "checks": [
    { "name": "health", "url": "http://localhost:8000/health", "expected_status": 200 },
    { "name": "docs", "url": "http://localhost:8000/docs", "expected_status": 200 }
  ]
}
```

Agent prompt:

```text
Use DevGuard Skill for this Python task. Detect pyproject and test framework, implement only the planned slice, then run pytest or document the blocker.
```

