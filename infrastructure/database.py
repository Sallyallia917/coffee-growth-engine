"""SQLite initialization for the Coffee 2.0 feedback foundation."""
import sqlite3
from pathlib import Path
from typing import Union

PathLike = Union[str, Path]


def connect_database(database_path: PathLike) -> sqlite3.Connection:
    path = Path(database_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialize_database(database_path: PathLike) -> None:
    with connect_database(database_path) as connection:
        connection.executescript(
            """
            CREATE TABLE IF NOT EXISTS research_evidence (
                evidence_id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                construct TEXT NOT NULL,
                statistic TEXT NOT NULL,
                value TEXT NOT NULL,
                sample_size INTEGER,
                source_file TEXT NOT NULL,
                source_location TEXT NOT NULL,
                evidence_class TEXT NOT NULL CHECK (evidence_class = 'R')
            );

            CREATE TABLE IF NOT EXISTS research_dimensions (
                dimension_id TEXT PRIMARY KEY,
                taxonomy_version TEXT NOT NULL,
                name TEXT NOT NULL,
                description TEXT NOT NULL,
                cronbach_alpha REAL
            );

            CREATE TABLE IF NOT EXISTS research_items (
                item_code TEXT NOT NULL,
                taxonomy_version TEXT NOT NULL,
                dimension_id TEXT NOT NULL,
                wording TEXT NOT NULL,
                rotated_loading REAL,
                source_location TEXT NOT NULL,
                included_in_final_model INTEGER NOT NULL DEFAULT 1,
                PRIMARY KEY (item_code, taxonomy_version),
                FOREIGN KEY (dimension_id) REFERENCES research_dimensions(dimension_id)
            );

            CREATE TABLE IF NOT EXISTS customer_feedback (
                feedback_id TEXT PRIMARY KEY,
                customer_id TEXT,
                order_id TEXT,
                store_id TEXT,
                occurred_at TEXT NOT NULL,
                source TEXT NOT NULL,
                evidence_class TEXT NOT NULL CHECK (evidence_class IN ('O', 'S')),
                consent_status TEXT NOT NULL,
                raw_text TEXT,
                questionnaire_version TEXT,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS feedback_item_responses (
                feedback_id TEXT NOT NULL,
                item_code TEXT NOT NULL,
                score REAL NOT NULL CHECK (score >= 1 AND score <= 7),
                PRIMARY KEY (feedback_id, item_code),
                FOREIGN KEY (feedback_id) REFERENCES customer_feedback(feedback_id)
                    ON DELETE CASCADE
            );

            CREATE INDEX IF NOT EXISTS idx_feedback_customer_time
                ON customer_feedback(customer_id, occurred_at);
            CREATE INDEX IF NOT EXISTS idx_feedback_store_time
                ON customer_feedback(store_id, occurred_at);
            """
        )
