# H1: Failed Release Simulation

- **Failed job:** `test` (at the `Unit and integration tests` step — `pytest -q`)
- **Key error line:**
  `AssertionError: Intentional failure for H1 CI simulation` (`assert 1 == 2`)
- **Did the `docker` job run?**
  No (status: `Skipped`), because in `.github/workflows/ci.yml`, the `docker` job specifies `needs: test`, so it only runs if the `test` job succeeds.
- **How it was fixed:**
  Removed the `test_intentional_failure` function from the `tests/` directory, committed, and pushed the change to the `h1-failed-release` branch to re-trigger CI.

## Evidence (Screenshots)

### 1. Red Run (CI Red)
![CI Red](path-to-red-screenshot.png)

### 2. Green Run (CI Green)
![CI Green](path-to-green-screenshot.png)