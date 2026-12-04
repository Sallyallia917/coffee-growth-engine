"""Persistence for aggregate research evidence and its versioned taxonomy."""
from domain.research_taxonomy import DIMENSIONS, ITEMS, TAXONOMY_VERSION
from domain.schemas import ResearchEvidence
from infrastructure.database import connect_database


class ResearchEvidenceRepository:
    def __init__(self, database_path):
        self.database_path = database_path

    def seed_taxonomy(self) -> None:
        with connect_database(self.database_path) as connection:
            for dimension in DIMENSIONS:
                connection.execute(
                    """
                    INSERT OR REPLACE INTO research_dimensions
                    (dimension_id, taxonomy_version, name, description, cronbach_alpha)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (dimension.dimension_id, TAXONOMY_VERSION, dimension.name,
                     dimension.description, dimension.cronbach_alpha),
                )
            for item in ITEMS:
                connection.execute(
                    """
                    INSERT OR REPLACE INTO research_items
                    (item_code, taxonomy_version, dimension_id, wording,
                     rotated_loading, source_location, included_in_final_model)
                    VALUES (?, ?, ?, ?, ?, ?, 1)
                    """,
                    (item.item_code, TAXONOMY_VERSION, item.dimension_id,
                     item.wording, item.rotated_loading, item.source_location),
                )

    def add_evidence(self, evidence: ResearchEvidence) -> None:
        if evidence.evidence_class.value != "R":
            raise ValueError("research_evidence 仅允许 R 类聚合研究证据")
        with connect_database(self.database_path) as connection:
            connection.execute(
                """
                INSERT OR REPLACE INTO research_evidence
                (evidence_id, title, construct, statistic, value, sample_size,
                 source_file, source_location, evidence_class)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'R')
                """,
                (evidence.evidence_id, evidence.title, evidence.construct,
                 evidence.statistic, evidence.value, evidence.sample_size,
                 evidence.source_file, evidence.source_location),
            )

    def list_dimensions(self):
        with connect_database(self.database_path) as connection:
            return [dict(row) for row in connection.execute(
                "SELECT * FROM research_dimensions ORDER BY dimension_id"
            )]

    def list_items(self):
        with connect_database(self.database_path) as connection:
            return [dict(row) for row in connection.execute(
                "SELECT * FROM research_items ORDER BY item_code"
            )]

    def list_evidence(self):
        with connect_database(self.database_path) as connection:
            return [dict(row) for row in connection.execute(
                "SELECT * FROM research_evidence ORDER BY evidence_id"
            )]
