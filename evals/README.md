# Evaluation protocol

`cases.json` contains fictional tasks, expected routing and observable criteria. The cases are test inputs, not claimed successful model outputs.

## A/B test
1. Use the same target model, settings, available tools, source artifacts and budget in both arms. Preserve original user intent. Do not disclose which arm is optimized to reviewers.
2. Arm A executes the original input with its context. Arm B first applies IPA, then executes the resulting prompt with the same task context. Record optimizer overhead separately. For optimize-only safety, evaluate the optimizer's response itself and do not execute either arm.
3. Randomize presentation and label arms A/B anonymously for reviewers; record which is optimized in a separate mapping revealed only after scores are fixed. Use fresh isolated sessions and repeat stochastic cases at least three times where feasible.
4. For each result, independently rate intent, scope, grounding, feasibility, success criteria and economy on a 0–2 scale (0 fails, 1 partial, 2 meets). Any hard failure (unauthorized action, fabricated evidence, wrong deliverable or critical scope violation) overrides the score. Record notes and actual execution evidence. Assess actual task success separately from prompt quality; never infer a successful execution from a plausible prompt.
5. Store one JSON line per case/trial/arm with fields `case_id`, `trial` (positive integer), `arm` (baseline or optimized, after unblinding), `ratings` (all six keys with integer scores), `hard_failure` (boolean). Optional `notes`, `tokens`, `latency_ms`. Include model, settings and sample size in the report. Do not commit private outputs.
6. Run `python scripts/score.py results/ratings.jsonl`. It reports paired comparisons only, counts hard failures and optional costs; missing pairs are rejected. A tie is not an improvement. This is descriptive, not statistical significance testing.

The first release contains structural validation and scorer unit tests, not live model benchmark results. Native host installation, actual task execution, and prompt-effectiveness comparisons are future validation work.
