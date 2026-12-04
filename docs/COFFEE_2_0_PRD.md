# Coffee Growth Intelligence 2.0 — Product Requirements

## 1. Problem statement

The current prototype segments members by purchase recency/frequency, recommends products by category/margin/stock, validates coupons and uses an LLM to generate campaign copy. It cannot yet explain a growth opportunity from customer experience evidence.

A dormant member is a behavioral status, not a diagnosis. Coffee 2.0 must not default every dormant member to a discount.

## 2. Target users

- Primary operator: specialty coffee brand owner, CRM/marketing operator or store operations manager.
- Secondary users: customer experience/service lead and product/category manager.
- Data subject/beneficiary: customer/member.

## 3. Evidence-backed product premise

The uploaded TS Coffee thesis (226 valid questionnaires) identifies three experience factors and finds significant positive associations with overall satisfaction. The largest standardized association is core product/service experience quality (Beta=.297), followed by overall experience/value perception (.251), then brand/environment experience (.200). Satisfaction is also positively associated with stated repurchase intention, recommendation intention and brand preference.

This informs taxonomy and prioritization, not individual prediction or causal optimization. Exact source tables and limitations are documented in `COFFEE_2_0_RESEARCH_EVIDENCE_MAP.md`.

## 4. MVP 2.0 goal

Deliver an explainable experience diagnosis for a selected demo customer or segment, using traceable feedback and the verified research taxonomy, then propose bounded intervention options that pass deterministic business rules and require human approval.

## 5. MVP scope

### In scope
- Research evidence registry with source/page/table references.
- Versioned three-factor / 19-item taxonomy from thesis Tables 4.6–4.8.
- CSV feedback import with source, identity linkage, scale and consent provenance.
- Explicit separation of aggregate research, customer-linked feedback, anonymous feedback and synthetic demo records.
- Descriptive experience metrics with sample size, time window and missingness.
- Diagnostic report: evidence, candidate explanation, alternative explanations, uncertainty and data gaps.
- Intervention options: product/service follow-up, experience recovery, value/benefit explanation, content/education, coupon when justified, or no action.
- Deterministic checks reusing current campaign business rules.
- Human approval and simulated execution.
- Versioned evaluation cases and audit log.

### Out of scope for first MVP
- Production POS/CRM/WeChat integration.
- Actual message delivery or autonomous campaign execution.
- Individual satisfaction prediction from aggregate thesis data.
- Causal attribution from observational survey data alone.
- Using regression Betas as score weights or campaign budget ratios.
- Multi-agent architecture, vector database or RAG framework unless the verified evidence corpus requires it.

## 6. User stories and acceptance criteria

### US-01 — Inspect research evidence
- Every displayed research claim links to an evidence ID and thesis page/table.
- The operator can see which findings are aggregate (n=226) and which are customer-level observations.
- Coefficients and p-values display exact model/outcome context.
- The interface explains that association is not causation.

### US-02 — Import customer feedback
- Validate required fields and scale ranges.
- Keep anonymous feedback anonymous; customer ID is optional.
- Mark synthetic/demo rows explicitly.
- Report invalid rows with row-level reasons; do not silently discard valid rows.
- Store item codes and exact questionnaire mapping version where structured items are used.

### US-03 — Diagnose experience signals
- Output separates observed facts, research-supported context and hypotheses.
- Every research-supported claim includes evidence references.
- Recency alone cannot produce a stated churn cause.
- No-feedback/ambiguous-feedback cases abstain or request more information.
- Do not infer an individual Q-item score from an unverified free-text classification.

### US-04 — Recommend intervention
- Each option includes target, rationale, evidence, expected observable metric and risk.
- Coupon offers pass existing budget, threshold, stock and margin checks.
- No action is allowed as a valid recommendation.
- The AI cannot approve or execute the campaign.

### US-05 — Approve and simulate
- Approval captures operator, timestamp and approved payload version.
- Rejected proposals cannot be executed.
- Simulation creates an execution record but sends no external message.
- UI clearly labels simulation mode.

### US-06 — Review outcomes
- Keep overall satisfaction, stated repurchase intention, stated recommendation intention and brand preference distinct from actual repeat purchase/referral.
- Reports show sample size, missingness, observation window and comparison method.
- Offline evaluations are never labeled as business uplift.

## 7. Proposed feedback data contract

Initial normalized response schema:
`feedback_id,customer_id,order_id,store_id,occurred_at,source,item_code,item_score,scale_min,scale_max,questionnaire_version,evidence_class,consent_status`

Free-text feedback can be stored separately with source and timestamp. A model-classified dimension is a hypothesis/derived annotation, not a directly answered survey item; retain model version, confidence and reviewer status. Do not finalize item score direction or reverse coding until verified against the full questionnaire/codebook.

## 8. Portfolio MVP success criteria

- A reviewer can trace every diagnosis claim to feedback or a thesis evidence reference.
- The system refuses to infer an individual's experience cause when linked evidence is absent.
- Existing deterministic coupon/product guardrails remain effective.
- Human approval is enforced before simulated execution.
- Tests cover valid, invalid, missing, anonymous, synthetic and conflicting evidence.
- Demo includes value concern, product/service concern, brand/environment concern and insufficient-evidence paths. These are test cases, not claims about actual TS Coffee customer prevalence.

## 9. Implementation gates

Before item-level scoring: verify full questionnaire wording, 7-point anchors, direction/reverse-coded items and item-to-factor mapping.
Before individual profiling: obtain customer-linked feedback data with appropriate provenance/consent.
Before outcome/uplift claims: define actual behavioral events, observation window and defensible experiment/comparison design.
