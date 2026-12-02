# AI-Assisted Workflow Log

## 1. Original Drafting Prompt

**Task:** Draft Context, Insight and Recommendation only, using the verified table below. Writing only; do not recompute.

**Context:** Category leads are deciding weekly festive commitments for weeks 89–92. Verified inputs:

| Metric | Verified value |
|---|---|
| Planned weekly units | 33,656 |
| Committed weekly units | 33,170 |
| Overall gap | -486 |
| Sweets & Mithai gap | -490 |
| Pooja & Decor gap | -326 |
| Festive stock-out incidence | 22.5% |
| Regular stock-out incidence | 6.01% |
| Ghee cover / top-up | 26.00% / 777 |
| Kaju Katli cover / top-up | 28.99% / 535 |
| Incense Sticks cover / top-up | 47.11% / 429 |
| Cola cover / top-up | 66.23% / 249 |
| Diya Set cover / top-up | 73.99% / 127 |
| Covered SKUs | Dates, Cashew Nuts, Potato Chips |
| Total weekly top-up | 2,117 |
| Hold-back gap range | -3.37% to +2.12% |
| Shape review | None |

**Constraints:** Use only verified figures. No unsupported causes or hype. Name the comparison benchmark. Do not claim normality is proven. Actions must have owners and proposed due dates before week 89.

**Format:** Three labelled sections, concise prose and action bullets, under 200 words.

## 2. First Draft Review

The initial AI draft was generated using the supplied figures without requesting additional calculations.

### Problem 1: Unclear comparison benchmark

The first draft stated:

"The hold-back gaps range from −3.37% to +2.12%."

This did not explain what the percentages were measured against.

**Prompt correction:** Specify that hold-back compares regular-week actual sales against clean-week baselines. Do not describe it as festive forecast validation.

### Problem 2: Missing procurement quantities

The first draft stated:

"Increase Ghee and Kaju Katli commitments — Sweets Category Lead, before week 89."

The recommendation omitted the exact additional quantities required.

**Prompt correction:** Include the verified SKU-level top-up quantities in every procurement action.

## 3. Revised Prompt

**Task:** Rewrite the Context, Insight and Recommendation sections using the original verified input table.

**Context:** Category leads must finalize weekly festive purchase commitments for weeks 89–92.

**Constraints:**

- Use only the supplied verified figures.
- Do not perform new calculations.
- Explain the benchmark behind every comparison.
- Describe hold-back as regular-week calibration, not festive forecast validation.
- Include exact SKU-level top-up quantities.
- Assign an owner and proposed deadline to each procurement action.
- State that no SKU triggered a shape review, without claiming normality is proven.
- Write "cause unknown" when the data cannot establish a cause.
- Avoid unsupported claims and hype.

**Format:** Context, Insight and Recommendation sections, under 200 words.

## 4. Revised AI Draft

### Context

Weekly committed supply is 33,170 units against planned demand of 33,656 units, leaving a gap of 486 units. Historical stock-out incidence was 22.5% in festive weeks versus 6.01% in regular weeks; cause unknown.

### Insight

Five focus SKUs require 2,117 additional weekly units. Sweets & Mithai and Pooja & Decor have commitments below planned demand by 490 and 326 units, respectively. Regular-week hold-back actual sales versus clean-week baselines show category-average gaps from -3.37% to +2.12%. No focus SKU triggered a shape review, but this does not establish normality.

### Recommendation

- Increase weekly Ghee and Kaju Katli commitments by 777 and 535 units — Sweets Category Lead, by week 88 end.
- Increase weekly Incense Sticks and Diya Set commitments by 429 and 127 units — Pooja & Decor Category Lead, by week 88 end.
- Increase weekly Cola commitments by 249 units — Snacks & Beverages Category Lead, by week 88 end.

## 5. Validation Note

**Title:** Zepto Festive Demand Plan — SQL, Python, Spreadsheet and AI Workflow Validation.

**Sources:**

- Project requirements and deterministic data generator.
- zepto_festive.db
- sku_plan.csv
- focus_weeks.csv
- python_check_output.txt
- stocking_risk.xlsx

**AI Usage:**

ChatGPT assisted with SQL development, Python code, spreadsheet construction, documentation and memo drafting. The separate memo drafting exercise used supplied figures and requested writing only.

**Manual Checks Actually Performed:**

- Opened the Python validation output and confirmed the final line reads ALL CHECKS PASSED.
- Opened the Excel Focus Stats worksheet.
- Confirmed all eight SKUs display Yes in the Matches Part A? column.
- Confirmed that both conditional formatting colours are visible.
- Confirmed three SKUs are Covered and five are Top-up needed.
- Checked the GitHub repository file listing against the required deliverables.
- Confirmed the decision memo path is inside the docs folder on the main branch.

**Changes Made:**

- Clarified the hold-back comparison benchmark.
- Added exact SKU-level procurement top-up quantities to the revised draft.
- Distinguished category-level gaps from individual SKU stocking risk.
- Avoided unsupported causal explanations.
- Clarified that the shape check does not prove normality.
- Updated this workflow log to record the completed learner checks.

**Analysis Limits:**

- All data is simulated and does not represent actual Zepto sales.
- Clean-week samples are limited.
- Stock-out weeks may understate actual customer demand.
- Coverage probabilities depend on the normal-demand approximation.
- Category uplift is assumed to remain applicable to the coming festive season.
- Regular-week hold-back results do not establish festive forecast accuracy.
- The causes of historical stock-outs cannot be established from the available data.

**Validation Status:** Python output and spreadsheet reconciliation and conditional formatting checks completed. Full independent review of every SQL query and memo figure is not claimed.
