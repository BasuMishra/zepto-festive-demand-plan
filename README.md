# Zepto Festive Demand Plan

Simulated data analysis for weeks 89–92. SQL builds clean-week baselines and festive uplifts, Python independently checks them, and Excel evaluates stocking risk for eight focus SKUs.

## Reproduce
Run `python generate_data.py` from this folder. Execute SQL files in numerical order (verify.sql first). The first two queries in 04_plan.sql produce the two committed CSV exports. Run `python cross_check.py` to reproduce the validation output. Open stocking_risk.xlsx for the four sheets and docs/decision_memo.md for the decision.

## Findings
Weekly planned demand: 33,656; committed: 33,170. Five focus SKUs require 2,117 extra weekly units. Three are covered. All eight spreadsheet reconciliations match Part A.

## Submission preparation
Review ai_log.md and complete the actual drafting-only prompt exercise and learner manual checks before submitting. Category View uses the accepted static grouped pivot layout. Data is simulated, not actual Zepto sales.
