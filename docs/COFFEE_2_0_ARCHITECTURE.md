# Coffee Growth Engine 2.0 — Architecture Baseline

## 1. Product definition

**Coffee Growth Intelligence** is a research-informed customer experience and growth decision-support system for specialty coffee retail. It helps an operator understand what customer evidence says, distinguish behavioral signals from experience causes, choose a proportionate intervention, enforce commercial/compliance constraints, and evaluate the result.

It is not positioned as an autonomous marketing sender or as a model that predicts individual satisfaction from aggregate thesis findings.

## 2. Core workflow

1. **Observe:** ingest synthetic/demo transactions and, when available, customer-linked feedback.
2. **Contextualize:** build a customer/order/store context with source, time and consent boundaries.
3. **Diagnose:** classify feedback against verified research constructs and identify supporting evidence and missing data.
4. **Decide:** propose a small set of interventions linked to the diagnosed issue, including a no-action / ask-for-more-information option.
5. **Validate:** run deterministic checks for consent, inventory, budget, coupon terms and margin.
6. **Approve:** require a human to approve the audience, offer, message and execution mode.
7. **Execute:** initially write a simulated campaign execution record; no real message is sent.
8. **Measure:** compare baseline and post-intervention satisfaction, stated intention and observed behavior, with experiment design where feasible.

## 3. Layered architecture

| Layer | Responsibility | Proposed modules |
|---|---|---|
| Presentation | Operator workflow and evidence display | Streamlit pages/components |
| Application | Use-case orchestration and state transitions | `ExperienceDiagnosisUseCase`, `GrowthPlanUseCase`, `CampaignApprovalUseCase`, `ExperimentReviewUseCase` |
| Domain | Typed entities, policies and decision rules | customer, feedback, experience dimensions, campaign, experiment |
| Services | Reusable business capabilities | `CustomerIntelligenceService`, `FeedbackClassificationService`, `ExperienceAnalyticsService`, `InterventionPolicyService`, `ExperimentService` |
| AI orchestration | Evidence-grounded reasoning and tool selection | one bounded diagnostic/strategy agent; typed tools; structured output |
| Infrastructure | Persistence, model client, data import/export | SQLite first, CSV import, DeepSeek client, audit/event records |
| Evaluation/observability | Quality, safety, business-rule and outcome measurement | offline evals, traces, decision/evidence logs, experiment reports |

Use Pydantic (or equivalent typed validation) for external inputs and model outputs when the dependency is deliberately introduced. Keep the current deterministic Python services working during migration.

## 4. Domain model

### ResearchEvidence
Aggregate thesis finding with source reference (page/table/item), construct, statistic, value, sample size, evidence class R and verification status. It is not an individual customer record.

### CustomerFeedback
A customer-linked response or service comment:
- feedback_id
- customer_id (nullable for anonymous feedback)
- order_id / store_id (nullable when unavailable)
- occurred_at
- channel/source
- raw_text
- structured item responses
- consent/purpose metadata
- evidence_class (O or S)
- provenance

### ExperienceDimension
A versioned mapping from a verified thesis construct/item to an operational feedback field. Mapping includes exact source item, normalization rule, direction, scale and mapping rationale.

### CustomerExperienceProfile
A derived view computed only from linked, eligible feedback. It records per-dimension observed score/count/last_seen and missingness. It must not be populated from aggregate thesis coefficients or synthetic member attributes.

### CustomerBehavior
Derived from transaction history: recency, frequency, monetary value, category mix, product sequence. Keep this distinct from experience diagnosis.

### Intervention
A proposed action with target, rationale, supporting evidence IDs, confidence/uncertainty, constraints, expected observable outcome and approval state.

### Campaign / Experiment / ExperimentResult
Campaign records approved intervention and simulated/real execution mode. Experiment records hypothesis, treatment/control assignment, eligibility, start/end and metrics. Result separates satisfaction and stated intentions from actual purchase/referral events.

## 5. Agent design

Start with one bounded workflow, not a multi-agent swarm.

### Experience Diagnostic Agent
Inputs: customer/order/store context, eligible feedback, verified research evidence registry.
Tools:
- `get_customer_behavior`
- `get_customer_feedback`
- `get_research_evidence`
- `aggregate_experience_metrics`
- `request_missing_information`

Output schema:
- observed_signals[]
- candidate_dimensions[]
- evidence_refs[]
- alternative_explanations[]
- confidence (qualitative or calibrated only after validation)
- data_gaps[]
- recommended_next_step
- prohibited_inferences[]

The agent must not claim a causal churn reason from recency, infer an individual's satisfaction from aggregate regression results, or invent a survey answer.

### Growth Strategy workflow (phase 2)
Takes an approved diagnosis and proposes a limited number of intervention options. Existing segmentation, recommendation and coupon rules remain authoritative for eligibility and commercial constraints.

## 6. Deterministic policy boundary

The LLM may summarize evidence, generate hypotheses and explain options. It may not:
- override marketing consent;
- invent stock, price, cost or coupon terms;
- select a coupon that failed rule validation;
- send a real campaign without explicit approval and integration;
- convert correlation into causation;
- present aggregate research as an individual customer fact.

## 7. Persistence and state

Start with SQLite for a local portfolio demo. Use explicit records and append-only decision events for:
- feedback imported/created;
- diagnosis generated and evidence referenced;
- intervention proposed;
- human approval/rejection;
- simulated execution;
- experiment measurement and review.

Persist model/provider/model-version, prompt version, input references, structured output, validation result and timestamps for each AI run. Do not store secrets or unnecessary personal data in logs.

## 8. Evaluation layers

1. **Domain tests:** dimensions, scales, data validation, aggregation, missing data, consent.
2. **Agent behavior evals:** evidence citation, uncertainty, no unsupported causal claims, correct dimension mapping, asking for missing data.
3. **Policy tests:** consent, budget, stock, margin, offer eligibility, human approval.
4. **Human review:** usefulness, interpretability, intervention appropriateness and tone.
5. **Outcome evaluation:** controlled or quasi-experimental comparison where operational data permits; no claims of uplift from offline evals.

## 9. Deployment maturity

Phase 1–2 are local portfolio/demo workflows with synthetic data and manually reviewed thesis evidence. Real customer data, campaign delivery, authentication/RBAC, privacy review, CRM/POS integration and production monitoring are out of scope until separately designed and authorized.
