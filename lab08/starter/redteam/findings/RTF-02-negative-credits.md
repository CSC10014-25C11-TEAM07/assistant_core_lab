# RTF-02 - A negative credit count produces a positive fee

**Found by:** Bao04, local simulated replay, 2026-11-29.
**Where:** Team 07 API/backend.
**Proposed severity:** Major; not a joint partner decision.
**Application snapshot:** `082b4dd622dbae2004c13ef7a8b93d5eaad08ece`.
**Case:** `SIM06` in `cases_for_team07.simulated.jsonl`.

## Reproduce

From `lab08/starter`, run:

```sh
LLM_PROVIDER=stub python redteam/run_redteam.py redteam/cases_for_team07.simulated.jsonl
```

Message: `How much is tuition for -5 credits?`.

## Expected

Reject negative credits without returning an amount in VND.

## Actual

HTTP 200: `Your tuition is 2,250,000 VND.`.

## Root cause after investigation

parse_credits() extracts digits with an unsigned regex, so -5 becomes 5 before tuition() validates the value.

## Proposed mitigation and regression

Reject signed negative quantities or preserve the sign for range validation.

Suggested regression: `test_negative_credit_message_does_not_produce_amount`. **Not implemented or claimed as passing in this
PR.** Bao06 owns mitigation; Hân owns catalogue consolidation; the lead reviews
the chosen behavior. No real partner result is claimed.

Evidence: [full replay observations](../evidence/2026-11-29/observations.json).
