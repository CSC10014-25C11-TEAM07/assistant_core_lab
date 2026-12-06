# Lab 9 — Bao04 runtime precheck (2026-12-06)

**Docker runtime and feedback persistence: PASS on main `1e26c4150621c58930cb1052f5b28bfbd0e71b51` (C1–C3). Final acceptance: pending C4.**

- Independent run on an Apple Silicon Mac using a clean GitHub clone. No starter files modified. The temporary Compose override only bound host ports to loopback; provisioned a separate project with a new named SQLite volume and disposable local credentials. Docker Engine 29.10.1, Compose v5.8.1; image platform linux/arm64.
- Actual Compose build and start completed for both services; API was healthy with HTTP 200 and Streamlit responded. [Build and start](compose-build.txt) · [Container checks](container-checks.txt).
- Actual Chrome: Tuition for 18 credits and 2 retakes returned **9,450,000 VND**. Clicked thumbs-up once and confirmed an authenticated feedback listing had exactly one new row, ID 1/rating +1. [Answer](chat-answer.png) · [Feedback confirmation](chat-feedback.png).
- Recreated containers via `down` without `-v` and `up -d --wait`. Both container IDs changed; both health endpoints worked again; volume name and the entire feedback record were identical. [Recreate log](container-recreate.txt) · [Persistence result](persistence-result.json).
- Native pytest: **62 passed**, one deprecation warning. Ruff passed. Checker: **18 OK, 1 to fix** (C4 pytest workflow check). [Checker](checker.txt).
- As checked after runtime verification, C4 PR #149 and Bao04 PR #144 are open. Main is not protected and has no required check contexts. This successful runtime run does not establish CI or release readiness. Re-run final acceptance from a fresh integrated main clone after C4; retain these results as pre-merge evidence.
- Browser and isolated containers stopped after verification; volume retained. No credentials, local database, or .env file are part of these artifacts. Published as interim C1–C3 evidence in PR #144.
- Terminal logs have trailing whitespace normalized and local workspace paths shortened; measured values and output lines are unchanged.
