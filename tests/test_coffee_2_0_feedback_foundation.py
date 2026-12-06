from datetime import datetime, timezone

import pytest

from domain.research_taxonomy import DIMENSIONS, EXCLUDED_ITEMS, ITEMS, TAXONOMY_VERSION
from domain.schemas import EvidenceClass, FeedbackResponse, ResearchEvidence
from infrastructure.database import connect_database, initialize_database
from repositories.feedback_repository import FeedbackRepository
from repositories.research_evidence_repository import ResearchEvidenceRepository
from services.feedback_import_service import FeedbackImportService


def sample_feedback(**overrides):
    values = {
        "feedback_id": "FB-001",
        "customer_id": "M-001",
        "order_id": "O-001",
        "store_id": "S-001",
        "occurred_at": "2026-12-01T10:00:00+08:00",
        "source": "post_purchase_survey",
        "evidence_class": EvidenceClass.OBSERVED,
        "consent_status": "feedback_processing",
        "item_responses": (("Q26", 5), ("Q13", 7)),
        "questionnaire_version": TAXONOMY_VERSION,
    }
    values.update(overrides)
    return FeedbackResponse(**values)


def setup_db(tmp_path):
    path = tmp_path / "coffee2.db"
    initialize_database(path)
    return path


def test_taxonomy_has_three_dimensions_and_nineteen_items():
    assert [item.dimension_id for item in DIMENSIONS] == ["F1", "F2", "F3"]
    assert len(ITEMS) == 19
    assert sum(len(item.item_codes) for item in DIMENSIONS) == 19
    assert EXCLUDED_ITEMS["Q24"]["reason"]
    assert all(item.item_code != "Q24" for item in ITEMS)


def test_q20_is_mapped_to_core_product_and_service_quality():
    q20 = next(item for item in ITEMS if item.item_code == "Q20")
    assert q20.dimension_id == "F3"


def test_feedback_validates_timezone_scale_and_unique_items():
    sample_feedback().validate()
    with pytest.raises(ValueError, match="包含时区"):
        sample_feedback(occurred_at="2026-12-01T10:00:00").validate()
    with pytest.raises(ValueError, match="必须在 1 到 7"):
        sample_feedback(item_responses=(("Q26", 8),)).validate()
    with pytest.raises(ValueError, match="题项重复"):
        sample_feedback(item_responses=(("Q26", 4), ("Q26", 5))).validate()


def test_feedback_rejects_unknown_or_excluded_item_codes():
    with pytest.raises(ValueError, match="不包含题项"):
        sample_feedback(item_responses=(("Q24", 5),)).validate()
    with pytest.raises(ValueError, match="不包含题项"):
        sample_feedback(item_responses=(("Q99", 5),)).validate()


def test_feedback_class_must_be_observed_or_synthetic():
    with pytest.raises(ValueError, match="只能是 O 或 S"):
        sample_feedback(evidence_class=EvidenceClass.RESEARCH).validate()


def test_research_registry_seed_and_evidence_are_aggregate_only(tmp_path):
    path = setup_db(tmp_path)
    repository = ResearchEvidenceRepository(path)
    repository.seed_taxonomy()
    repository.add_evidence(ResearchEvidence(
        evidence_id="THESIS-REG-01",
        title="整体满意度回归",
        construct="overall_satisfaction",
        statistic="R_squared",
        value="0.399",
        sample_size=226,
        source_file="08_ZF2208414_李小利.pdf",
        source_location="Tables 4.15-4.17, PDF pp.64-65",
    ))
    assert len(repository.list_dimensions()) == 3
    assert len(repository.list_items()) == 19
    assert repository.list_evidence()[0]["sample_size"] == 226


def test_research_evidence_repository_rejects_non_research_class(tmp_path):
    path = setup_db(tmp_path)
    repository = ResearchEvidenceRepository(path)
    evidence = ResearchEvidence(
        evidence_id="BAD",
        title="bad",
        construct="customer",
        statistic="score",
        value="5",
        sample_size=1,
        source_file="demo",
        source_location="row 1",
        evidence_class=EvidenceClass.SYNTHETIC,
    )
    with pytest.raises(ValueError, match="仅允许 R 类"):
        repository.add_evidence(evidence)


def test_feedback_round_trip_keeps_customer_linkage_and_item_scores(tmp_path):
    path = setup_db(tmp_path)
    repository = FeedbackRepository(path)
    repository.add_feedback(sample_feedback())
    rows = repository.list_feedback(customer_id="M-001")
    assert len(rows) == 1
    assert rows[0]["customer_id"] == "M-001"
    assert rows[0]["evidence_class"] == "O"
    assert rows[0]["item_responses"] == [
        {"item_code": "Q13", "score": 7.0},
        {"item_code": "Q26", "score": 5.0},
    ]


def test_anonymous_feedback_is_supported_without_fake_customer_id(tmp_path):
    path = setup_db(tmp_path)
    repository = FeedbackRepository(path)
    repository.add_feedback(sample_feedback(customer_id=None, order_id=None))
    rows = repository.list_feedback()
    assert rows[0]["customer_id"] is None
    assert rows[0]["order_id"] is None


def test_duplicate_feedback_id_is_rejected_without_overwriting(tmp_path):
    path = setup_db(tmp_path)
    repository = FeedbackRepository(path)
    repository.add_feedback(sample_feedback())
    with pytest.raises(Exception):
        repository.add_feedback(sample_feedback(raw_text="second submission"))
    assert len(repository.list_feedback()) == 1


def test_feedback_csv_import_reports_row_level_errors(tmp_path):
    path = setup_db(tmp_path)
    repository = FeedbackRepository(path)
    importer = FeedbackImportService(repository)
    csv_path = tmp_path / "feedback.csv"
    csv_path.write_text(
        "feedback_id,customer_id,occurred_at,source,evidence_class,consent_status,Q26\n"
        "FB-001,M-001,2026-12-01T10:00:00+08:00,survey,O,yes,6\n"
        "FB-002,M-002,2026-12-01T10:00:00+08:00,survey,O,yes,8\n",
        encoding="utf-8",
    )
    report = importer.import_csv(csv_path)
    assert report["imported"] == 1
    assert len(report["failed"]) == 1
    assert "必须在 1 到 7" in report["failed"][0]["reason"]
    assert [row["feedback_id"] for row in repository.list_feedback()] == ["FB-001"]


def test_csv_import_rejects_research_class_for_customer_feedback(tmp_path):
    path = setup_db(tmp_path)
    importer = FeedbackImportService(FeedbackRepository(path))
    csv_path = tmp_path / "research_as_feedback.csv"
    csv_path.write_text(
        "feedback_id,occurred_at,source,evidence_class,consent_status\n"
        "THESIS-01,2026-12-01T10:00:00+08:00,thesis,R,aggregate\n",
        encoding="utf-8",
    )
    report = importer.import_csv(csv_path)
    assert report["imported"] == 0
    assert "只能是 O 或 S" in report["failed"][0]["reason"]


def test_csv_import_rejects_excluded_q24_column(tmp_path):
    path = setup_db(tmp_path)
    importer = FeedbackImportService(FeedbackRepository(path))
    csv_path = tmp_path / "excluded_item.csv"
    csv_path.write_text(
        "feedback_id,occurred_at,source,evidence_class,consent_status,Q24\\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="未纳入当前问卷版本"):
        importer.import_csv(csv_path)
