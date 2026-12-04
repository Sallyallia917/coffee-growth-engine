"""Persistence for customer-linked or synthetic feedback observations."""
from domain.schemas import FeedbackResponse
from infrastructure.database import connect_database


class FeedbackRepository:
    def __init__(self, database_path):
        self.database_path = database_path

    def add_feedback(self, feedback: FeedbackResponse) -> None:
        feedback.validate()
        with connect_database(self.database_path) as connection:
            connection.execute(
                """
                INSERT INTO customer_feedback
                (feedback_id, customer_id, order_id, store_id, occurred_at,
                 source, evidence_class, consent_status, raw_text, questionnaire_version)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (feedback.feedback_id, feedback.customer_id, feedback.order_id,
                 feedback.store_id, feedback.occurred_at, feedback.source,
                 feedback.evidence_class.value, feedback.consent_status,
                 feedback.raw_text, feedback.questionnaire_version),
            )
            connection.executemany(
                """
                INSERT INTO feedback_item_responses (feedback_id, item_code, score)
                VALUES (?, ?, ?)
                """,
                [(feedback.feedback_id, code, score)
                 for code, score in feedback.item_responses],
            )

    def list_feedback(self, customer_id=None):
        with connect_database(self.database_path) as connection:
            if customer_id is None:
                rows = connection.execute(
                    "SELECT * FROM customer_feedback ORDER BY occurred_at DESC"
                )
            else:
                rows = connection.execute(
                    "SELECT * FROM customer_feedback WHERE customer_id = ? ORDER BY occurred_at DESC",
                    (customer_id,),
                )
            results = []
            for row in rows:
                item_rows = connection.execute(
                    "SELECT item_code, score FROM feedback_item_responses WHERE feedback_id = ? ORDER BY item_code",
                    (row["feedback_id"],),
                )
                record = dict(row)
                record["item_responses"] = [
                    dict(item_row) for item_row in item_rows
                ]
                results.append(record)
            return results
