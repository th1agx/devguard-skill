# Node Example

Use DevGuard for Node, React, Vite, Next, Express and API projects by mapping:

- `package.json`
- `src`
- `app`
- `pages`
- `routes`
- `server`
- `tests`
- `__tests__`

Likely commands:

```bash
npm run test
npm run test:unit
npm run dev
pnpm run test
yarn test
```

Example smoke config:

```json
{
  "checks": [
    { "name": "health", "url": "http://localhost:3000/health", "expected_status": 200 },
    { "name": "api users", "url": "http://localhost:3000/api/users", "expected_status": 200 }
  ]
}
```

Agent prompt:

```text
Use DevGuard Skill for this Node task. Read package scripts first, make a small scoped change, run the detected test command and smoke the changed route.
```

