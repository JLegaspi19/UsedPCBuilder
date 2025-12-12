"""
Parts Repo. Routes will call repo functions for parts section
"""
from sqlalchemy.orm import Session, joinedload
from app.models.parts import Part


class PartsRepository:
    """Repository for parts data access."""

    @staticmethod
    def get_all_parts(db: Session) -> list[Part]:
        """
        Get all parts from database.

        Args:
            db: Database session

        Returns:
            Parts list
        """
        return db.query(Part).options(joinedload(Part.pricing)).all()

    @staticmethod
    def get_part_by_id(db: Session, part_id: int) -> Part | None:
        """
        Get part by ID.

        Args:
            db: Database session
            part_id: ID of the part to retrieve

        Returns:
            Part | Or nothing if ID not found
        """
        return (
            db.query(Part)
            .options(joinedload(Part.pricing))
            .filter(Part.id == part_id)
            .first()
        )

    @staticmethod
    def get_parts_by_category(db: Session, category: str) -> list[Part]:
        """
        Get all parts in a specific category.

        Args:
            db: Database session
            category: Category to filter by (CPU, GPU, etc.)

        Returns:
            List of Parts in specific category
        """
        return (
            db.query(Part)
            .options(joinedload(Part.pricing))
            .filter(Part.category == category)
            .all()
        )