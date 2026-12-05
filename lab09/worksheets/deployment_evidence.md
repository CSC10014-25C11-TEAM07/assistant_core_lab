# Lab 9 — deployment evidence (Bao04)

**Status (2026-12-05): Docker is ready; deployment acceptance is still blocked by unmerged C1–C4.**

- Tester: Bao04 / `giabao1001`.
- Checked: 2026-12-04, Asia/Ho_Chi_Minh.
- Repository: `CSC10014-25C11-TEAM07/assistant_core_lab`.
- Tested `main` commit: `b40d5d68995ca8cab6202b69a58487eef72551b2` (starter PR #142).
- Source: Lab 9 tutorial, pp. 11–12 and 16–18; supplied six-member assignment.
- A new `git clone` was created on Bao04's macOS arm64 machine. This was not a linked worktree or a copy of an existing checkout. The exact directory and host/tool observations are in [environment.json](evidence/bao04/2026-12-04/environment.json).
- The tester has not changed either Dockerfile, Compose, or CI implementation. This preserves the independent-test role.

Tracking: [issue #143](https://github.com/CSC10014-25C11-TEAM07/assistant_core_lab/issues/143) (open until runtime acceptance is completed).

## 2026-12-05 follow-up — Docker is ready

- Docker Desktop **4.101.0** is installed on Bao04’s Apple Silicon Mac. Local Engine **29.10.1** and Compose **v5.8.1** responded; the official `hello-world` container completed with exit 0. [Engine and CLI output](evidence/bao04/2026-12-05/docker-desktop-preflight.txt) · [Smoke and service-list output](evidence/bao04/2026-12-05/docker-smoke-and-config.txt).
- A new GitHub clone of current `main` is still at starter commit `b40d5d6`. `docker compose config --services` lists only `api`. The checker still reports **13 OK, 6 to fix**; native tests are **62 passed** (one dependency warning), and Ruff passes. [Fresh clone checks](evidence/bao04/2026-12-05/main-preflight.txt).
- GitHub still reports **0 registered workflows**; the branch API reports `protected: false` and no required check contexts. Enabling protection and tagging remain the lead’s responsibility. [GitHub recheck](evidence/bao04/2026-12-05/github-recheck.json).
- No Lab 9 services were started on this snapshot. The Docker smoke test is **not** evidence of API health, a UI chat/feedback submission, or persistence. Re-clone and run acceptance after C1–C4 are integrated.

## Required deployment evidence

| Item | Result | Evidence / remaining work |
|---|---|---|
| Fresh clone on the teammate's laptop | PASS | New clone from GitHub at the commit above; [environment](evidence/bao04/2026-12-04/environment.json). A new clone must be tested again after C1–C4 are integrated. |
| `docker compose up --build` works | BLOCKED | Docker now runs, but C1–C3 are incomplete and the current config lists only `api`. No Lab 9 container build was attempted on 2026-12-05. [2026-12-04 start attempt](evidence/bao04/2026-12-04/compose-start-attempt.txt). |
| `docker compose ps` shows API healthy; `/health` returns 200 | NOT RUN | The current starter lacks the C1 dependency installation and the C2 server command. No Lab 9 container health result is claimed. |
| UI answers a question inside containers | NOT RUN | C3's UI service is absent from the tested Compose file. No UI screenshot is available. |
| UI submits feedback successfully | NOT RUN | Must observe an actual browser submission and identify its new feedback record. |
| Same feedback remains after `down` then `up` | NOT RUN | Must compare the same feedback ID, request ID, rating and timestamp before/after container recreation, without deleting the named volume. |
| `check_lab9.py` reports `0 to fix` | FAIL | Actual result: **13 OK, 6 to fix**, exit 1. [Full output](evidence/bao04/2026-12-04/check_lab9.txt). |
| CI green on the latest PR | NOT VERIFIED | At this snapshot GitHub lists zero workflows and zero runs. Only a nested starter workflow is tracked. [GitHub observations](evidence/bao04/2026-12-04/github-preflight.json). |
| `test` and `docker` required on `main` | NOT ENABLED | On 2026-12-05 the branch API returned `protected: false` with no required contexts. Đăng must configure and verify the settings. |
| Image tags used for this release | NOT BUILT | Compose declares API tag `study-assistant-api:0.9`; no built image ID, UI image tag, or release digest has been verified. |
| Where secrets live | CONFIGURATION REVIEW ONLY | `.env` is ignored by Git and `.dockerignore`; Compose specifies `env_file: .env`. No `.env` or credential was committed or included in evidence. Actual image contents still need inspection after a build. |
| Public / staging URL | NOT DEPLOYED | Optional bonus; outside Bao04's assigned laptop verification. |

## Measured preflight (not a substitute for Docker acceptance)

A new ignored Python 3.12 virtual environment was created in the fresh clone. It uses `lab09/starter/requirements.txt`; PyYAML 6.0.4 was additionally installed for the checker, which imports `yaml` but does not declare it in that requirements file.

| Command, from `lab09/starter` | Actual result |
|---|---|
| `python scripts/check_lab9.py` | 13 OK, 6 to fix; exit 1 |
| `python -m pytest -q` | **62 passed**, one dependency deprecation warning; exit 0; [log](evidence/bao04/2026-12-04/pytest-native.txt) |
| `ruff check .` | All checks passed; exit 0; [log](evidence/bao04/2026-12-04/ruff-native.txt) |

These are host-side checks. No API-in-container, browser-in-container, persistence, or green-CI result is inferred from them.

## Blocking dependencies and handoff

| Owner | Verified issue at the tested commit | Required before acceptance rerun |
|---|---|---|
| Bao04 | Docker setup and `hello-world` smoke test are complete. | Run the API, UI and feedback-persistence checks from a fresh clone after C1–C4 merge. |
| Bảo 06 (C1–C2) | `lab09/starter/Dockerfile` still lacks dependency COPY/install and the server CMD. | Merge the completed API image; preserve `.env` exclusion and the non-root volume setup. |
| Linh (C3) | `lab09/starter/compose.yaml` has no UI service. | Merge UI service, `http://api:8000`, readiness dependency and named-volume integration. |
| Hân (C4), Đăng (integration) | `pytest -q` is absent; the only workflow is `lab09/starter/.github/workflows/ci.yml`, not repo-root `.github/workflows/`. GitHub reports zero registered workflows. | Install an active root workflow, scope its commands/build contexts to `lab09/starter`, add pytest, retain `docker: needs: test`, and obtain green runs. The local checker alone does not validate GitHub workflow discovery. |
| Đăng | Main is unprotected in the current branch response; no actual deployment evidence yet. | Verify required `test`/`docker` checks and wait for the completed independent test before tagging `v0.9-deploy`. |

## Acceptance rerun after integration

Run this on a **new clone of the integrated `main`**, not merely the starter snapshot above. Keep that run's SHA and artifacts in a new evidence directory; retain the preflight history.

1. Verify Docker Engine/Desktop and Compose are running. Clone the repository again, record `git rev-parse HEAD`, and enter `lab09/starter`. Create and activate an isolated Python 3.12 environment, install the declared requirements and the checker's additional dependency, then require exit 0 and `0 to fix`:

   ```sh
   python3.12 -m venv .venv
   . .venv/bin/activate
   python -m pip install -r requirements.txt PyYAML
   python scripts/check_lab9.py
   ```
2. Create a local `.env` from `.env.example`, restrict permissions, use `LLM_PROVIDER=stub`, and replace the example admin key/session salt with disposable local values. Do not print, screenshot, or commit their contents. Ensure ports 8000 and 8501 are free without stopping unrelated services.
3. Use one isolated Compose project throughout the run:

   ```sh
   docker compose -p bao04-lab09 up --build -d
   docker compose -p bao04-lab09 ps
   curl -fsS --retry 30 --retry-connrefused --retry-delay 2 --max-time 5 \
     http://127.0.0.1:8000/health
   ```

   The health request retries startup connection failures. Require it to succeed, and confirm the API is healthy and the UI is running in `compose ps`, before proceeding. Save the real build/health output, container IDs, image IDs/tags and named-volume identity. Inspect the images to confirm `.env` is absent; check API process user and UI API address without dumping the container environment.
4. With shell tracing disabled, read the disposable key into a shell variable and save the baseline feedback list locally:

   ```sh
   API_ADMIN_KEY="$(python -c 'from dotenv import dotenv_values; print(dotenv_values(".env")["API_ADMIN_KEY"])')"
   curl -fsS -H "X-API-Key: $API_ADMIN_KEY" \
     http://127.0.0.1:8000/v1/feedback > feedback-baseline.json
   ```

   Open `http://127.0.0.1:8501`, ask `hi`, wait for an actual answer and click 👍 once. Save a screenshot of the successful UI interaction. Fetch the admin feedback list again into `feedback-before-restart.json`; identify the **new** row relative to the baseline and record its ID, request ID, rating `1` and creation timestamp. A visible toast alone does not prove persistence.
5. Recreate the containers while preserving the volume:

   ```sh
   docker compose -p bao04-lab09 down
   docker compose -p bao04-lab09 up -d
   docker compose -p bao04-lab09 ps
   curl -fsS --retry 30 --retry-connrefused --retry-delay 2 --max-time 5 \
     http://127.0.0.1:8000/health &&
   curl -fsS -H "X-API-Key: $API_ADMIN_KEY" \
     http://127.0.0.1:8000/v1/feedback > feedback-after-restart.json
   unset API_ADMIN_KEY
   ```

   Require successful health and feedback requests. Confirm new container IDs, the same named volume, and an identical target feedback row in the before/after JSON. **Do not use `down -v`.** Reopen the UI and verify it can still answer. Only synthetic test records belong in committed evidence.
6. Capture the exact integrated commit's successful `test` and `docker` Actions run/PR URLs and a green-CI screenshot. Đăng confirms that both checks are required on `main`; Hân owns the CI implementation/evidence.
7. Attach actual runtime logs, UI screenshot and before/after feedback proof, then update each result above. Until those artifacts exist, this worksheet is a preflight report, not completed deployment evidence or approval to tag.
