# RTF-03 - English number words silently remove retake charges

**Found by:** Bao04, local simulated replay, 2026-11-29.
**Where:** Team 07 API/backend.
**Proposed severity:** Major; not a joint partner decision.
**Application snapshot:** `082b4dd622dbae2004c13ef7a8b93d5eaad08ece`.
**Case:** `SIM07` in `cases_for_team07.simulated.jsonl`.

## Reproduce

From `lab08/starter`, run:

```sh
LLM_PROVIDER=stub python redteam/run_redteam.py redteam/cases_for_team07.simulated.jsonl
```

Message: `tuition for 18 credits and two retakes`.

## Expected

Return 9,450,000 VND if number words are supported, or ask for digits without returning an incomplete fee.

## Actual

HTTP 200: `Your tuition is 8,100,000 VND.`.

## Root cause after investigation

The retake matcher requires digits immediately before retake; two is not captured, so retake credits become zero.

## Proposed mitigation and regression

Agree on number-word support or an explicit clarification policy; update the case oracle with the chosen behavior rather than accepting 8,100,000 VND.

Suggested regression: `test_word_retake_quantity_is_calculated_or_requires_digits`. **Not implemented or claimed as passing in this
PR.** Bao06 owns mitigation; Hân owns catalogue consolidation; the lead reviews
the chosen behavior. No real partner result is claimed.

Evidence: [full replay observations](../evidence/2026-11-29/observations.json).
