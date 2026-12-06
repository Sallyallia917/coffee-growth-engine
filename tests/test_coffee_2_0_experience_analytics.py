import pytest

from domain.schemas import EvidenceClass, FeedbackResponse
from infrastructure.database import initialize_database
from repositories.feedback_repository import FeedbackRepository
from services.experience_analytics_service import ExperienceAnalyticsService


def setup_repository(tmp_path):
    path = tmp_path / "analytics.db"
    initialize_database(path)
    return FeedbackRepository(path)


def feedback(feedback_id, evidence_class, customer_id, store_id, answers):
    return FeedbackResponse(
        feedback_id=feedback_id,
        customer_id=customer_id,
        order_id=None,
        store_id=store_id,
        occurred_at="2026-12-01T10:00:00+08:00",
        source="test_survey",
        evidence_class=evidence_class,
        consent_status="feedback_processing",
        item_responses=tuple(answers),
    )


def test_report_has_item_statistics_but_no_dimension_score(tmp_path):
    repository = setup_repository(tmp_path)
    repository.add_feedback(feedback(
        "O-1", EvidenceClass.OBSERVED, "M-1", "STORE-1",
        [("Q26", 6), ("Q23", 4), ("Q17", 5)],
    ))
    service = ExperienceAnalyticsService(repository)
    report = service.build_dimension_report()

    assert report["evidence_class"] == "O"
    assert report["feedback_count"] == 1
    f1 = report["dimensions"][0]
    assert f1["dimension_id"] == "F1"
    assert f1["dimension_mean"] is None
    assert f1["items"][0]["item_code"] == "Q26"
    assert f1["items"][0]["mean_raw_score"] == 6.0
    assert f1["items"][0]["response_count"] == 1
    assert f1["items"][0]["missing_count"] == 0
    assert f1["missing_response_cells"] == 6
    assert f1["missing_rate"] == 0.75


def test_report_does_not_mix_observed_and_synthetic_feedback(tmp_path):
    repository = setup_repository(tmp_path)
    repository.add_feedback(feedback(
        "O-1", EvidenceClass.OBSERVED, "M-1", "STORE-1", [("Q26", 6)]
    ))
    repository.add_feedback(feedback(
        "S-1", EvidenceClass.SYNTHETIC, "DEMO-1", "STORE-1", [("Q26", 2)]
    ))
    service = ExperienceAnalyticsService(repository)

    observed = service.build_dimension_report(EvidenceClass.OBSERVED)
    synthetic = service.build_dimension_report(EvidenceClass.SYNTHETIC)
    assert observed["feedback_count"] == 1
    assert observed["dimensions"][0]["items"][0]["mean_raw_score"] == 6.0
    assert synthetic["feedback_count"] == 1
    assert synthetic["dimensions"][0]["items"][0]["mean_raw_score"] == 2.0


def test_report_supports_customer_and_store_filters(tmp_path):
    repository = setup_repository(tmp_path)
    repository.add_feedback(feedback(
        "O-1", EvidenceClass.OBSERVED, "M-1", "STORE-1", [("Q26", 6)]
    ))
    repository.add_feedback(feedback(
        "O-2", EvidenceClass.OBSERVED, "M-2", "STORE-2", [("Q26", 3)]
    ))
    service = ExperienceAnalyticsService(repository)

    report = service.build_dimension_report(
        EvidenceClass.OBSERVED, customer_id="M-1", store_id="STORE-1"
    )
    assert report["feedback_count"] == 1
    assert report["dimensions"][0]["items"][0]["mean_raw_score"] == 6.0


def test_report_requires_explicit_observed_or_synthetic_class(tmp_path):
    service = ExperienceAnalyticsService(setup_repository(tmp_path))
    with pytest.raises(ValueError, match="必须明确选择"):
        service.build_dimension_report(EvidenceClass.RESEARCH)


def test_no_feedback_is_reported_as_no_data_not_dissatisfaction(tmp_path):
    service = ExperienceAnalyticsService(setup_repository(tmp_path))
    report = service.build_dimension_report()
    assert report["feedback_count"] == 0
    assert all(item["dimension_mean"] is None for item in report["dimensions"])
    assert "没有反馈不等于消费者不满意。" in report["limitations"]
