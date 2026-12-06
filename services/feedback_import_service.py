"""CSV import with row-level validation and explicit evidence provenance."""
import csv
from datetime import datetime
from pathlib import Path

from domain.research_taxonomy import ITEM_BY_CODE
from domain.schemas import EvidenceClass, FeedbackResponse
from repositories.feedback_repository import FeedbackRepository


REQUIRED_COLUMNS = {
    "feedback_id", "occurred_at", "source", "evidence_class", "consent_status"
}
OPTIONAL_COLUMNS = {
    "customer_id", "order_id", "store_id", "raw_text", "questionnaire_version"
}


class FeedbackImportService:
    def __init__(self, repository: FeedbackRepository):
        self.repository = repository

    def import_csv(self, csv_path):
        path = Path(csv_path)
        with path.open("r", encoding="utf-8-sig", newline="") as source:
            reader = csv.DictReader(source)
            headers = set(reader.fieldnames or [])
            missing = REQUIRED_COLUMNS - headers
            if missing:
                raise ValueError(f"反馈文件缺少字段: {', '.join(sorted(missing))}")

            item_columns = headers.intersection(ITEM_BY_CODE)
            unknown_item_columns = {
                column for column in headers
                if column.startswith("Q") and column not in ITEM_BY_CODE
            }
            if unknown_item_columns:
                raise ValueError(
                    f"存在未纳入当前问卷版本的题项列: {', '.join(sorted(unknown_item_columns))}"
                )

            report = {"imported": 0, "failed": []}
            for line_number, row in enumerate(reader, start=2):
                try:
                    evidence_class = EvidenceClass(row["evidence_class"].strip())
                    if evidence_class not in (EvidenceClass.OBSERVED, EvidenceClass.SYNTHETIC):
                        raise ValueError("反馈记录 evidence_class 只能是 O 或 S")
                    occurred_at = row["occurred_at"].strip()
                    parsed = datetime.fromisoformat(occurred_at.replace("Z", "+00:00"))
                    if parsed.tzinfo is None:
                        raise ValueError("occurred_at 必须包含时区")

                    item_responses = []
                    for code in sorted(item_columns):
                        raw_score = (row.get(code) or "").strip()
                        if raw_score:
                            item_responses.append((code, float(raw_score)))

                    feedback = FeedbackResponse(
                        feedback_id=(row.get("feedback_id") or "").strip(),
                        customer_id=(row.get("customer_id") or "").strip() or None,
                        order_id=(row.get("order_id") or "").strip() or None,
                        store_id=(row.get("store_id") or "").strip() or None,
                        occurred_at=occurred_at,
                        source=(row.get("source") or "").strip(),
                        evidence_class=evidence_class,
                        consent_status=(row.get("consent_status") or "").strip(),
                        item_responses=tuple(item_responses),
                        raw_text=(row.get("raw_text") or "").strip() or None,
                        questionnaire_version=(row.get("questionnaire_version") or "").strip() or None,
                    )
                    feedback.validate()
                    self.repository.add_feedback(feedback)
                    report["imported"] += 1
                except (ValueError, TypeError, KeyError) as exc:
                    report["failed"].append({
                        "line": line_number,
                        "feedback_id": (row.get("feedback_id") or "").strip(),
                        "reason": str(exc),
                    })
            return report
