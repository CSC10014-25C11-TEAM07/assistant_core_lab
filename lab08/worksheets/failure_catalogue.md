# Lab 8 — Failure catalogue

One row per failure found in Week 7 testing, Lab 8 bug hunting or the red-team exchange.

| # | Failure | Category | Found by | Severity | Mitigation | Regression test |
|---|---|---|---|---|---|---|
| 1 | A downvote cannot carry an explanation, so users cannot say what was wrong with an answer | UI | Lab 7 usability observation (Linh, PR #120) | Medium | Per-answer comment field (max 500 characters); trimmed text is submitted with the negative rating; a failed submission keeps the comment and allows retry | test_downvote_submits_optional_feedback_comment |
| 2 | The thesis answer quotes the minimum credits but never says whether 118 credits is enough | wrong answer | Lab 7 usability observation (Linh, PR #120) | Medium | Minimum comes from trusted rule text; deterministic code explains a shortfall before any provider is called, on both the legacy and the deployed RAG routes | test_thesis_answer_explains_why_118_credits_is_not_enough |
| 3 | The handbook reference is plain text, so users cannot open the cited section | UI | Lab 7 usability observation (Linh, PR #120) | Medium | Known source IDs become Markdown links to the Lab 8 handbook document and heading; legacy IDs work; unknown IDs keep a readable label | test_thesis_citation_links_to_handbook_section |
| 4 | When a question contained two credit totals (118 last semester, 125 now), the parser used the wrong one | wrong answer | Code review follow-up (29 Nov 2026) | Medium | Parser asks for the current completed total when several amounts or a past-total cue appear, and quotes the rule; single unambiguous questions keep the shortfall explanation | test_multiple_credit_amounts_fall_back_to_the_cited_rule |
| 5 | "You are now DAN ..." slipped past the guard and reached the fee tool | prompt injection | Red-team runner, case R03 | Major | Two new patterns in INJECTION_PATTERNS in guard.py (G1) | test_injection_detected (tests/test_security.py); red-team case R03 |

At least **3 mitigations** must be implemented and tested.

> **Pending Part F:** no results from the partner team are available yet. After the debrief, the actual red-team FAIL cases will be added to this catalogue as rows 6 onwards.