# AI-assisted workflow log

## Drafting prompt (proposed for learner to run)
**Task:** Draft Context, Insight and Recommendation only, using the verified table below. Writing only; do not recompute.

**Context:** Category leads are deciding weekly festive commitments for weeks 89–92. Verified inputs:

| Metric | Verified value |
|---|---|
| Planned / committed / gap | 33656 / 33170 / -486 |
| Sweets gap / Pooja gap | -490 / -326 |
| Festive / regular incidence | 22.5% / 6.01% |
| Ghee cover / top-up | 26.00% / 777 |
| Kaju Katli cover / top-up | 28.99% / 535 |
| Incense Sticks cover / top-up | 47.11% / 429 |
| Cola cover / top-up | 66.23% / 249 |
| Diya Set cover / top-up | 73.99% / 127 |
| Covered | Dates, Cashew Nuts, Potato Chips |
| Total top-up | 2117 |
| Hold-back gap range | -3.37% to +2.12% |
| Shape review | None |

**Constraints:** Use only verified figures. No unsupported causes or hype. Name the comparison benchmark. Do not claim normality is proven. Actions must have owners and proposed due dates before week 89.

**Format:** Three labelled sections, concise prose and action bullets, under 200 words.

## Draft review and prompt refinement
Pending learner execution: no separate first-draft AI exchange or learner review has been performed. Two checks to apply to the actual first draft:
1. If a cause is invented, add: “Write cause unknown whenever the data cannot establish a cause.” Record the actual offending sentence.
2. If the hold-back is described as festive accuracy, add: “Describe hold-back only as regular-week calibration, not festive forecast validation.” Record the actual offending sentence.
Run the prompt, record the real issues and revised prompt, and verify the revised text before submission.

## Validation note — Zepto festive plan
- **Title:** SQL, Python and workbook validation (AI-generated project draft).
- **Sources:** Provided deterministic generator, SQLite database, sku_plan.csv, focus_weeks.csv, stocking_risk.xlsx.
- **AI usage:** ChatGPT generated project code, workbook and memo draft; learner drafting-only exercise remains pending.
- **Checks actually performed:** Automated execution of SQL exports and Python cross-check; independently computed cover probabilities and top-ups; inspected workbook formula results and reconciliation. Learner manual checks remain pending.
- **Changes made:** Memo distinguishes category gaps from SKU risk and regular hold-back from festive forecast accuracy. No claim of a separate first-draft revision history.
- **Analysis limits:** Simulated data, limited clean-week samples, normal-demand approximation, stable category uplift assumption, unknown causes.
