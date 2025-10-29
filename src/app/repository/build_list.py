"""
Build List repository.

This module provides data access layer for build list operations.
"""
from sqlalchemy.orm import Session
from app.models.build_list import Build, BuildPart
from app.models.parts import Part, PartCategory, Pricing
from app.schemas.build_list import BuildCreate


class BuildListRepository:
    """Repository for build list data access."""

    @staticmethod
    def create_build(db: Session, build: BuildCreate) -> Build:
        """
        Create a new build.

        Args:
            db: Database session
            build: Build creation data

        Returns:
            Build: Created build
        """
        new_build = Build(
            name=build.name,
            description=build.description
        )
        db.add(new_build)
        db.commit()
        db.refresh(new_build)
        return new_build

# Only have Docstring for create build and CPU. The rest of the components will have similar Args and returns

    @staticmethod
    def add_cpu_to_build(
        db: Session,
        build_id: int,
        part_id: int,
        selected_pricing_id: int | None = None
    ) -> BuildPart | None:
        """
        Add a CPU to the build.

        Args:
            db: Database session
            build_id: ID of the build
            part_id: ID of the CPU part
            selected_pricing_id: Optional pricing ID

        Returns:
            BuildPart | None: Created build part if successful, None otherwise
        """
        build = db.query(Build).filter(Build.id == build_id).first()
        if not build:
            return None

        part = db.query(Part).filter(Part.id == part_id).first()
        if not part or part.category != PartCategory.CPU:
            return None

        if selected_pricing_id:
            pricing = (
                db.query(Pricing)
                .filter(Pricing.id == selected_pricing_id)
                .first()
            )
            if not pricing or pricing.part_id != part_id:
                return None

        new_build_part = BuildPart(
            build_id=build_id,
            part_id=part_id,
            selected_pricing_id=selected_pricing_id,
            quantity=1
        )

        db.add(new_build_part)
        db.commit()
        db.refresh(new_build_part)
        return new_build_part

    @staticmethod
    def add_motherboard_to_build(
        db: Session,
        build_id: int,
        part_id: int,
        selected_pricing_id: int | None = None
    ) -> BuildPart | None:
        build = db.query(Build).filter(Build.id == build_id).first()
        if not build:
            return None

        part = db.query(Part).filter(Part.id == part_id).first()
        if not part or part.category != PartCategory.MOTHERBOARD:
            return None

        if selected_pricing_id:
            pricing = (
                db.query(Pricing)
                .filter(Pricing.id == selected_pricing_id)
                .first()
            )
            if not pricing or pricing.part_id != part_id:
                return None

        new_build_part = BuildPart(
            build_id=build_id,
            part_id=part_id,
            selected_pricing_id=selected_pricing_id,
            quantity=1
        )

        db.add(new_build_part)
        db.commit()
        db.refresh(new_build_part)
        return new_build_part

    @staticmethod
    def add_ram_to_build(
        db: Session,
        build_id: int,
        part_id: int,
        selected_pricing_id: int | None = None
    ) -> BuildPart | None:
        build = db.query(Build).filter(Build.id == build_id).first()
        if not build:
            return None

        part = db.query(Part).filter(Part.id == part_id).first()
        if not part or part.category != PartCategory.RAM:
            return None

        if selected_pricing_id:
            pricing = (
                db.query(Pricing)
                .filter(Pricing.id == selected_pricing_id)
                .first()
            )
            if not pricing or pricing.part_id != part_id:
                return None

        new_build_part = BuildPart(
            build_id=build_id,
            part_id=part_id,
            selected_pricing_id=selected_pricing_id,
            quantity=1
        )

        db.add(new_build_part)
        db.commit()
        db.refresh(new_build_part)
        return new_build_part

    @staticmethod
    def add_storage_to_build(
        db: Session,
        build_id: int,
        part_id: int,
        selected_pricing_id: int | None = None
    ) -> BuildPart | None:
        build = db.query(Build).filter(Build.id == build_id).first()
        if not build:
            return None

        part = db.query(Part).filter(Part.id == part_id).first()
        if not part or part.category != PartCategory.STORAGE:
            return None

        if selected_pricing_id:
            pricing = (
                db.query(Pricing)
                .filter(Pricing.id == selected_pricing_id)
                .first()
            )
            if not pricing or pricing.part_id != part_id:
                return None

        new_build_part = BuildPart(
            build_id=build_id,
            part_id=part_id,
            selected_pricing_id=selected_pricing_id,
            quantity=1
        )

        db.add(new_build_part)
        db.commit()
        db.refresh(new_build_part)
        return new_build_part

    @staticmethod
    def add_gpu_to_build(
        db: Session,
        build_id: int,
        part_id: int,
        selected_pricing_id: int | None = None
    ) -> BuildPart | None:
        build = db.query(Build).filter(Build.id == build_id).first()
        if not build:
            return None

        part = db.query(Part).filter(Part.id == part_id).first()
        if not part or part.category != PartCategory.GPU:
            return None

        if selected_pricing_id:
            pricing = (
                db.query(Pricing)
                .filter(Pricing.id == selected_pricing_id)
                .first()
            )
            if not pricing or pricing.part_id != part_id:
                return None

        new_build_part = BuildPart(
            build_id=build_id,
            part_id=part_id,
            selected_pricing_id=selected_pricing_id,
            quantity=1
        )

        db.add(new_build_part)
        db.commit()
        db.refresh(new_build_part)
        return new_build_part

    @staticmethod
    def add_case_to_build(
        db: Session,
        build_id: int,
        part_id: int,
        selected_pricing_id: int | None = None
    ) -> BuildPart | None:
        build = db.query(Build).filter(Build.id == build_id).first()
        if not build:
            return None

        part = db.query(Part).filter(Part.id == part_id).first()
        if not part or part.category != PartCategory.CASE:
            return None

        if selected_pricing_id:
            pricing = (
                db.query(Pricing)
                .filter(Pricing.id == selected_pricing_id)
                .first()
            )
            if not pricing or pricing.part_id != part_id:
                return None

        new_build_part = BuildPart(
            build_id=build_id,
            part_id=part_id,
            selected_pricing_id=selected_pricing_id,
            quantity=1
        )

        db.add(new_build_part)
        db.commit()
        db.refresh(new_build_part)
        return new_build_part

    @staticmethod
    def add_psu_to_build(
        db: Session,
        build_id: int,
        part_id: int,
        selected_pricing_id: int | None = None
    ) -> BuildPart | None:
        build = db.query(Build).filter(Build.id == build_id).first()
        if not build:
            return None

        part = db.query(Part).filter(Part.id == part_id).first()
        if not part or part.category != PartCategory.PSU:
            return None

        if selected_pricing_id:
            pricing = (
                db.query(Pricing)
                .filter(Pricing.id == selected_pricing_id)
                .first()
            )
            if not pricing or pricing.part_id != part_id:
                return None

        new_build_part = BuildPart(
            build_id=build_id,
            part_id=part_id,
            selected_pricing_id=selected_pricing_id,
            quantity=1
        )

        db.add(new_build_part)
        db.commit()
        db.refresh(new_build_part)
        return new_build_part