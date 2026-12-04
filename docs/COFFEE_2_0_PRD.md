# Coffee Growth Intelligence 2.0 — Product Requirements

## 1. Problem statement

The current prototype can segment members by purchase recency/frequency, recommend products by category/margin/stock, validate coupons and ask an LLM to generate campaign copy. It cannot answer the more important business question: **what customer experience evidence explains a growth opportunity, and what should the operator do next?**

A dormant member is a behavioral status, not a diagnosis. The product must not default every dormant member to a discount.

## 2. Target users

- Primary operator: specialty coffee brand owner, CRM/marketing operator or store operations manager.
- Secondary users: customer experience/service lead and product/category manager.
- Data subject/beneficiary: customer/member.

## 3. MVP 2.0 goal

Deliver an explainable experience diagnosis for a selected demo customer or segment, using traceable feedback and verified research mappings, then produce bounded intervention options that pass deterministic business rules and require human approval.

## 4. MVP scope

### In scope
- Research evidence registry with source/page/table references and verification status.
- Experience dimension/item mapping configured from the thesis after review.
- Customer feedback import using a documented CSV schema.
- Explicit separation of real, anonymous, synthetic and aggregate research records.
- Descriptive experience metrics with sample size and missingness.
- Diagnostic report: evidence, candidate explanation, alternative explanations, uncertainty and data gaps.
- Intervention options: product/service follow-up, experience recovery, value/benefit explanation, content/education, coupon where justified, or no action.
- Deterministic checks reusing current campaign business rules.
- Human approval and simulated execution.
- Versioned evaluation cases and audit log.

### Out of scope for first MVP
- Production POS/CRM/WeChat integration.
- Actual message delivery or autonomous campaign execution.
- Individual satisfaction prediction from thesis aggregate data.
- Causal attribution from observational data alone.
- Automated survey scoring before exact item scale/direction is verified.
- Multi-agent architecture, vector database or RAG framework unless the verified evidence corpus requires it.

## 5. User stories and acceptance criteria

### US-01 — Inspect research evidence
As an operator, I can inspect a research construct and its source so I know why a dimension exists.
- Every displayed research claim links to a verified evidence ID and thesis page/table.
- Unverified entries are visibly marked pending and cannot be treated as validated scoring rules.
- Coefficients and p-values are displayed exactly as transcribed, with outcome and model context.

### US-02 — Import customer feedback
As an operator, I can import feedback records with provenance.
- Required fields and scale ranges are validated.
- Anonymous feedback remains anonymous; customer ID is optional.
- Synthetic/demo rows are explicitly marked and visually separated.
- Invalid rows are reported with row-level reasons; valid rows are not silently discarded.

### US-03 — Diagnose experience signals
As an operator, I can request a diagnosis for a customer/segment.
- Output separates observed facts, research-supported context and hypotheses.
- Every research-supported claim includes evidence references.
- Recency alone cannot produce a stated churn cause.
- When feedback is absent or insufficient, the system says so and asks for more information or offers non-personalized actions.

### US-04 — Recommend intervention
As an operator, I can compare intervention options.
- Each option includes target, rationale, evidence, expected observable metric and risk.
- Coupon offers pass existing budget, threshold, stock and margin checks.
- No action is allowed as a valid recommendation.
- The AI cannot approve or execute the campaign.

### US-05 — Approve and simulate
As an operator, I can approve a proposal and simulate execution.
- Approval captures operator, timestamp and approved payload version.
- Rejected proposals cannot be executed.
- Simulation creates an execution record but sends no external message.
- The UI clearly labels simulation mode.

### US-06 — Review outcomes
As an operator, I can compare satisfaction, intentions and behavior.
- Stated satisfaction, repurchase intention and recommendation intention are separate from actual repurchase/referral.
- Reports show sample size, missingness, observation window and comparison method.
- Offline evaluation results are never labeled as business uplift.

## 6. Proposed CSV import contract (initial, subject to thesis mapping)

`feedback_id,customer_id,order_id,store_id,occurred_at,source,raw_text,item_code,item_score,scale_min,scale_max,evidence_class,consent_status`

A feedback record can contain multiple item responses; implementation may normalize this into one response row per item. Do not finalize item_code or scale values until thesis questionnaire items and operational feedback fields are reviewed.

## 7. Success criteria for portfolio MVP

- A reviewer can trace each diagnosis claim to input feedback or a thesis evidence reference.
- The system refuses to infer a customer's experience cause when there is no linked evidence.
- Existing deterministic coupon and product guardrails remain effective.
- Human approval is enforced before simulated execution.
- Tests cover valid, invalid, missing, anonymous, synthetic and conflicting evidence cases.
- The demo demonstrates at least three distinct paths: value concern, product/service concern, and insufficient evidence. These are test scenarios, not claims about actual TS Coffee customer prevalence.

## 8. Open decisions gated by thesis review

- Exact dimension and item names.
- Scale type, anchors, direction and reverse-coded items.
- Factor extraction/rotation and item-factor assignments.
- Whether an overall satisfaction construct is measured and how it is calculated.
- Regression dependent variable(s), independent variables and control variables.
- Whether repurchase intention and recommendation intention are separate dependent variables/models.
- Which indicators can be operationally captured in store/customer service workflows.
