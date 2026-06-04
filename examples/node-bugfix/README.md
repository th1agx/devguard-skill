# Node Bugfix Example

Minimal scenario for testing DevGuard on a Node.js bugfix.

## Suggested Structure

```text
node-bugfix/
  package.json
  src/
    discount.js
  test/
    discount.test.js
  .devguard/
```

## Intentional Bug

`calculateDiscountedTotal(100, 15)` returns `115` instead of `85`.

Example buggy code:

```js
export function calculateDiscountedTotal(total, discountPercent) {
  return Number((total * (1 + discountPercent / 100)).toFixed(2));
}
```

## Failing Test

```js
import test from "node:test";
import assert from "node:assert/strict";
import { calculateDiscountedTotal } from "../src/discount.js";

test("applies a percentage discount", () => {
  assert.equal(calculateDiscountedTotal(100, 15), 85);
});
```

## Command

```bash
npm test
```

## Use DevGuard

```text
Use .devguard/SKILL.md as the workflow for this task. Fix the discount bug without changing behavior outside the scope. Produce map, spec, plan, test evidence and final report.
```

## Expected Report

- Project map identifies Node.js and test command.
- Spec names the expected result.
- Plan limits work to `src/discount.js`.
- Unit test output shows pass after fix.
- Final report lists files changed and residual risks.

