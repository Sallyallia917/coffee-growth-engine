# Coffee 2.0 Repository Audit

- Audit baseline: `main` at `5aa527a417fc348165590327bfcb73a4a6b57305`
- Audit date: 2026-12-04
- Scope: repository structure, deterministic business logic, LLM generation, local datasets, tests/evaluation artifacts.
- This document describes the repository snapshot inspected for the 2.0 design. It does not claim that the application has been deployed or connected to real TS Coffee operational systems.

## 1. Current capabilities observed

| Area | Existing implementation | Current limitation |
|---|---|---|
| UI | Streamlit form and results in `app.py` | One campaign-oriented screen; no research/experience diagnostic workspace |
| Member segmentation | `core/segmentation.py`; recency, order count, marketing consent | Rule-based lifecycle buckets; does not identify why a customer is satisfied or lapses |
| Product recommendation | `core/recommendation.py`; preferred category, margin, stock | No taste/experience preference evidence, purchase sequence or feedback features |
| Coupon rules | `core/coupon_rules.py`; budget, threshold, discount, single-item margin | Redemption rate is a user-entered assumption, not a calibrated forecast; cart threshold deferred to checkout |
| Campaign context | `services/campaign_service.py` | Combines audience, recommendations and coupon validation; no customer-experience evidence |
| LLM | `services/llm_service.py`; DeepSeek JSON marketing plan with schema/business validation and one correction attempt | Single-shot generation, not a stateful agent or tool-using workflow |
| Evaluation | deterministic checks plus quality-v1 case runner and pilot artifacts | Local/synthetic cases; not real conversion lift or customer satisfaction impact |
| Data | CSV members, orders, products, coupons | Synthetic demo data; no linked individual feedback or store-experience data |

## 2. Data integrity and evidence boundaries

1. `data/generate_data.py` creates seeded synthetic member, product, order and coupon data. The generated records are suitable for deterministic demo and test scenarios, not evidence about actual TS Coffee customers.
2. The current member table includes member ID, preferred category, days since last order, order count, total spend and marketing consent.
3. The order table includes order ID, member ID, product ID, days ago, quantity and amount. The current segmentation and recommendation functions do not use order-level history directly.
4. No customer feedback/survey table or link between a real customer and an experience response was found in the inspected tree.
5. The thesis sample (226 valid questionnaires) is aggregate research evidence. It must not be joined to synthetic member IDs or represented as individual customer profiles.
6. The thesis's exact factor loadings, regression coefficients, p-values, confidence intervals and model specification remain unverified until the original tables are provided and reviewed.

## 3. Evaluation interpretation

- `tests/` contains unit tests for UI helpers, campaign rules, evaluation helpers, LLM validation and evaluation runner.
- `evals/quality_v1/` contains scenario cases and two small pilot run folders. The pilot summaries explicitly state that they use local sample data and are not evidence of real-world conversion uplift.
- Structural validity, deterministic business-rule correctness, LLM content quality, and real business outcomes are separate evaluation layers. A pass in one layer must not be reported as proof of another.

## 4. Risks and design constraints

### P0 — Do not infer churn causes from recency alone
A member whose last purchase was 70 days ago is a lapsed member by a rule definition; this does not establish whether price, product quality, store environment, service, seasonality or a change in personal demand caused the lapse.

### P0 — Keep research aggregate evidence separate from customer-level feedback
Thesis findings can inform dimensions and hypotheses. Customer-level diagnosis requires feedback linked to a customer/order/store and a traceable source.

### P0 — Preserve deterministic guardrails
Marketing consent, budget, coupon thresholds, stock and margin must remain deterministic checks. The LLM may explain and propose; it must not override these checks.

### P1 — Distinguish intention from observed behavior
Repurchase intention and recommendation intention are survey constructs. Repeat purchase and referral are observed behavioral events. They must be stored and evaluated separately.

### P1 — Avoid premature agent framework adoption
The current application is not yet a multi-step agent. First establish typed domain services, evidence retrieval, tool contracts, state transitions, human approval and evaluation. Introduce graph orchestration only when pause/resume, branching or durable multi-step state is genuinely required.

## 5. Recommended migration strategy

- Retain `core/segmentation.py`, `core/recommendation.py`, `core/coupon_rules.py` and `services/campaign_service.py` as the existing deterministic baseline.
- Add research evidence and experience feedback as separate domains.
- Add an experience diagnostic workflow before expanding campaign copy generation.
- Extend the current campaign context with evidence-backed insights only after validation and provenance checks.
- Keep campaign execution simulated until a real authorized marketing platform integration exists.
- Do not delete or rewrite current evaluation artifacts; add versioned 2.0 evaluations alongside them.

## 6. Baseline conclusion

The current product is best described as a deterministic member-and-campaign planning prototype with LLM-assisted marketing content generation. Coffee 2.0 should evolve it into a research-informed customer experience and growth decision-support system. The main upgrade is not “more AI”; it is a defensible evidence chain from customer feedback and behavior to diagnosis, intervention, approval and outcome evaluation.
