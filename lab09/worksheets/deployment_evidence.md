# Lab 9 — deployment evidence (Bao04)

**Status (2026-12-06): C1–C3 runtime and feedback persistence passed on main `1e26c41`. Final C1–C4 acceptance is pending C4.**

- Tester: Bao04 / `giabao1001`.
- Runtime checked: 2026-12-06, Asia/Ho_Chi_Minh.
- Repository: `CSC10014-25C11-TEAM07/assistant_core_lab`.
- Runtime test commit: `1e26c4150621c58930cb1052f5b28bfbd0e71b51` (C1–C2 #147 and C3 #152 merged). Historical starter preflight: `b40d5d6` (#142).
- Source: Lab 9 tutorial, pp. 11–12 and 16–18; supplied six-member assignment.
- The runtime test used a fresh GitHub clone on Bao04’s macOS arm64 machine, a unique Compose project, and a temporary loopback-only port override. The [runtime evidence](evidence/bao04/2026-12-06/README.md) records the scope and commands.
- The tester has not changed either Dockerfile, Compose, or CI implementation. This preserves the independent-test role.

Tracking: [issue #143](https://github.com/CSC10014-25C11-TEAM07/assistant_core_lab/issues/143) (open until runtime acceptance is completed).

## 2026-12-05 follow-up — Docker is ready

- Docker Desktop **4.101.0** is installed on Bao04’s Apple Silicon Mac. Local Engine **29.10.1** and Compose **v5.8.1** responded; the official `hello-world` container completed with exit 0. [Engine and CLI output](evidence/bao04/2026-12-05/docker-desktop-preflight.txt) · [Smoke and service-list output](evidence/bao04/2026-12-05/docker-smoke-and-config.txt).
- A new GitHub clone of current `main` is still at starter commit `b40d5d6`. `docker compose config --services` lists only `api`. The checker still reports **13 OK, 6 to fix**; native tests are **62 passed** (one dependency warning), and Ruff passes. [Fresh clone checks](evidence/bao04/2026-12-05/main-preflight.txt).
- GitHub still reports **0 registered workflows**; the branch API reports `protected: false` and no required check contexts. Enabling protection and tagging remain the lead’s responsibility. [GitHub recheck](evidence/bao04/2026-12-05/github-recheck.json).
- No Lab 9 services were started on this snapshot. The Docker smoke test is **not** evidence of API health, a UI chat/feedback submission, or persistence. Re-clone and run acceptance after C1–C4 are integrated.

## Runtime evidence on C1–C3 (2026-12-06)

| Item | Result on the tested commit | Evidence |
|---|---|---|
| Fresh clone and independent laptop setup | PASS | [Run summary and scope](evidence/bao04/2026-12-06/README.md). |
| Compose build/start for API and UI | PASS | Both images built and both services started; [build log](evidence/bao04/2026-12-06/compose-build.txt), [Compose status](evidence/bao04/2026-12-06/compose-before.txt). |
| API health and UI availability | PASS | API healthy and `/health` HTTP 200 both [before](evidence/bao04/2026-12-06/health-before.json) and [after](evidence/bao04/2026-12-06/health-after.json) recreation; Streamlit health also passed. |
| UI answers a question inside containers | PASS | Real Chrome returned **9,450,000 VND** for the tuition example; [screenshot](evidence/bao04/2026-12-06/chat-answer.png). |
| UI submits feedback | PASS | Browser 👍 created one new authenticated feedback row (ID 1, rating +1); [screenshot](evidence/bao04/2026-12-06/chat-feedback.png), [baseline](evidence/bao04/2026-12-06/feedback-baseline.json), [saved row](evidence/bao04/2026-12-06/feedback-before-restart.json). |
| Same feedback after `down` then `up` | PASS | Both container IDs changed, the named volume did not, and the full feedback row was unchanged; [restart log](evidence/bao04/2026-12-06/container-recreate.txt), [after row](evidence/bao04/2026-12-06/feedback-after-restart.json), [comparison](evidence/bao04/2026-12-06/persistence-result.json). |
| Native checks | PASS | [62 pytest tests](evidence/bao04/2026-12-06/pytest-native.txt) and [Ruff](evidence/bao04/2026-12-06/ruff-native.txt) passed. |
| `check_lab9.py` reports `0 to fix` | FAIL | **18 OK, 1 to fix** (C4 pytest workflow check); [output](evidence/bao04/2026-12-06/checker.txt). |
| Exact-commit CI and required checks | PENDING | [C4 #149](https://github.com/CSC10014-25C11-TEAM07/assistant_core_lab/pull/149) is open; [main branch response](evidence/bao04/2026-12-06/main-after-runtime.json) lists no required checks. A host-side pass is not CI evidence. |
| Images and secret checks | PASS for inspected paths | Local image IDs/tags verified; API ran as `appuser`; neither service contained `/app/.env`. Only disposable local settings were used; no credentials were published. [Container checks](evidence/bao04/2026-12-06/container-checks.txt). |
| Public/staging URL | NOT DEPLOYED | Optional bonus; outside the assigned laptop verification. |

The runtime result is scoped to **C1–C3**. Do not tag or mark C1–C4 acceptance complete based on it.

## Historical starter preflight (2026-12-04)

A new ignored Python 3.12 virtual environment was created in the fresh clone. It uses `lab09/starter/requirements.txt`; PyYAML 6.0.4 was additionally installed for the checker, which imports `yaml` but does not declare it in that requirements file.

| Command, from `lab09/starter` | Actual result |
|---|---|
| `python scripts/check_lab9.py` | 13 OK, 6 to fix; exit 1 |
| `python -m pytest -q` | **62 passed**, one dependency deprecation warning; exit 0; [log](evidence/bao04/2026-12-04/pytest-native.txt) |
| `ruff check .` | All checks passed; exit 0; [log](evidence/bao04/2026-12-04/ruff-native.txt) |

These were host-side checks on the historical starter snapshot; the 2026-12-06 container run is separately measured above.

## Remaining integration handoff

- **Hân / Đăng:** merge C4, confirm that the repo-root workflow runs on the integrated commit, and align the starter checker/template if it still reports C4. The checker reads the nested template, while GitHub discovers root workflows.
- **Bao04:** after C4 merges, re-run the checker and Docker runtime acceptance from a fresh clone of the integrated commit; keep the pre-merge evidence above.
- **Đăng:** confirm required `test`/`docker` checks and review the final worksheet before tagging `v0.9-deploy`.

## Acceptance rerun after integration

Run this on a **new clone of the integrated `main`**, not merely the C1–C3 runtime snapshot above. Keep that run's SHA and artifacts in a new evidence directory; retain the preflight history.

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
7. Attach actual runtime logs, UI screenshot and before/after feedback proof, then update each result above. The C1–C3 result above remains intermediate until a post-C4 rerun and CI evidence are added; it is not approval to tag.
