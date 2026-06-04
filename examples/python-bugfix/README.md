# Python Bugfix Example

Minimal scenario for testing DevGuard on a Python bugfix.

## Suggested Structure

```text
python-bugfix/
  pyproject.toml
  src/
    tax.py
  tests/
    test_tax.py
  .devguard/
```

## Intentional Bug

`calculate_tax(100, 0.075)` returns `7` instead of `7.5` because it rounds too early.

Example buggy code:

```python
def calculate_tax(amount: float, rate: float) -> float:
    return round(amount) * rate
```

## Failing Test

```python
from src.tax import calculate_tax


def test_calculates_tax_without_rounding_amount_first():
    assert calculate_tax(100, 0.075) == 7.5
```

## Command

```bash
python -m pytest
```

## Use DevGuard

```text
Use .devguard/SKILL.md as the workflow for this task. Fix the tax calculation bug without changing the public function signature. Produce map, spec, plan, test evidence and final report.
```

## Expected Report

- Project map identifies Python and pytest.
- Spec states the expected calculation and non-goals.
- Plan limits work to the helper function.
- Test output is recorded.
- Final report separates evidence from limitations.

