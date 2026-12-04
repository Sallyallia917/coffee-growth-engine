# Coffee 2.0 Implementation Plan

## Delivery principles

- Build on the existing code; no rewrite.
- Research evidence review is a gate for scoring and claims, not a blocker for building the generic feedback/provenance infrastructure.
- Keep each phase testable and demonstrable.
- Do not add LangGraph, vector DB, MCP or multi-agent complexity by default.

## Phase 0 — Baseline and research evidence (current)

Deliverables:
- Repository audit.
- Research evidence map.
- Architecture baseline.
- MVP PRD and implementation sequence.

Exit criteria:
- Current code/data/evaluation limitations are documented.
- Thesis factor and regression tables are reviewed and the evidence ledger is completed before research-based weights or predictive claims are implemented.

## Phase 1 — Data and domain foundation

Implement:
- Typed schemas for ResearchEvidence, FeedbackResponse, CustomerExperienceProfile, Intervention and Experiment.
- CSV feedback importer with row-level validation and provenance.
- SQLite repositories for research evidence and feedback.
- Explicit evidence class R/O/H/S.
- Descriptive dimension aggregation only after exact item mapping is verified; until then, support raw feedback and neutral item-code storage.
- Unit tests for scales, missingness, duplicate IDs, anonymous records, provenance and synthetic/real separation.

Exit criteria:
- Import is reproducible and invalid records are visible.
- Aggregate thesis evidence cannot be mistaken for customer-level feedback.
- No inferred composite score exists without approved scoring specification.

## Phase 2 — Experience Diagnostic MVP

Implement:
- Research evidence lookup service.
- Customer behavior and feedback retrieval tools.
- Deterministic evidence assembly before model invocation.
- One structured diagnostic workflow with evidence IDs, alternative explanations, uncertainty and data gaps.
- LLM output validation; reject unsupported evidence IDs and unsupported customer-level claims.
- Offline eval cases for value, brand/environment, product/service, mixed signals and no-feedback conditions.

Exit criteria:
- Each claim is traceable.
- No-feedback and ambiguous-feedback cases trigger abstention or clarification.
- Recency alone never yields a causal explanation.

## Phase 3 — Intervention strategy and approval

Implement:
- InterventionPolicyService mapping verified diagnosis to a bounded set of action options.
- Reuse existing segmentation, product recommendation and coupon validation.
- Human approval state machine and append-only decision events.
- Simulated campaign execution adapter.

Exit criteria:
- AI cannot bypass consent, stock, budget or margin rules.
- No execution is possible without explicit approval.
- Simulated execution is clearly distinguished from external delivery.

## Phase 4 — Experiment and outcome loop

Implement:
- Experiment definition with hypothesis, eligibility, treatment/control and observation window.
- Separate metrics for satisfaction, stated repurchase intention, stated recommendation intention, observed repurchase and observed referral.
- Baseline/post comparison and caveats.
- Incrementality estimation only where experiment design and data quality support it.

Exit criteria:
- Reports include sample size and missingness.
- No causal uplift claim without a defensible comparison design.
- Results are reproducible from stored inputs and versioned analysis.

## Phase 5 — Productization and portfolio demonstration

Implement:
- Operator-oriented Streamlit pages: Research Evidence, Customer Experience, Diagnosis, Growth Plan, Experiment Review.
- Seeded demo scenarios with clear synthetic labels.
- Architecture diagram, PRD, eval report, demo script and evidence-backed resume bullets.
- Security/privacy boundary documentation.

## First coding slice after research table review

Recommended first slice:
1. `domain/schemas.py`: typed domain models.
2. `infrastructure/database.py`: SQLite initialization and migrations.
3. `repositories/research_evidence_repository.py`.
4. `repositories/feedback_repository.py`.
5. `services/feedback_import_service.py`.
6. Tests for evidence provenance and feedback import.

Avoid implementing dimension scores or campaign recommendation weights until the thesis table review is complete.
