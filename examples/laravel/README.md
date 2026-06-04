# Laravel Example

Use DevGuard for Laravel changes by mapping:

- `routes/web.php`
- `routes/api.php`
- `app/Http/Controllers`
- `app/Models`
- `app/Services`
- `database/migrations`
- `tests/Feature`
- `tests/Unit`

Likely commands:

```bash
php artisan test
vendor/bin/pest
vendor/bin/phpunit
php artisan serve
```

Example smoke config:

```json
{
  "checks": [
    { "name": "home", "url": "http://localhost:8000", "expected_status": 200 },
    { "name": "health", "url": "http://localhost:8000/health", "expected_status": 200 }
  ]
}
```

Agent prompt:

```text
Use DevGuard Skill for this Laravel task. Map routes, controllers, models, migrations and tests before editing. Run php artisan test or explain why it cannot run.
```

