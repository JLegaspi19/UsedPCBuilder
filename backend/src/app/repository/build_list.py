"""
Build List repository.

Layer between database and API endpoints
"""
from sqlalchemy.orm import Session
from app.models.build_list import Build, BuildPart
from app.models.parts import Part, PartCategory, Pricing
from app.schemas.build_list import BuildCreate, BuildUpdate


class BuildListRepository:
    """Repository for build list data access."""

# Create a new build. Using string for name and description. Saved in DB as int

    @staticmethod
    def create_build(db: Session, build: BuildCreate, user_id: int) -> Build:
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
            description=build.description,
            user_id=user_id
        )
        db.add(new_build)
        db.commit()
        db.refresh(new_build)
        return new_build
    
# Delete build via Build ID

    @staticmethod
    def delete_build(db: Session, build_id: int,user_id: int) -> bool:
        """
        Delete a build and all its parts via build ID

        Args:
            db: Database session
            build_id: ID of the build to delete

        Returns:
            bool: True if deleted successfully, False if not found
        """
        build = db.query(Build).filter(Build.id == build_id,Build.user_id == user_id).first()
    
        if not build:
            return False
    
        db.delete(build)
        db.commit()
        return True
    
# Get Build with Parts List

    @staticmethod
    def get_build_by_id(db: Session, build_id: int, user_id: int) -> Build | None:
        """
            Get build by ID with all its parts.

        Args:
            db: Database session
            build_id: ID of the build to retrieve

        Returns:
            Build | None: Build with all parts if found, None otherwise
        """
        return (
        db.query(Build)
        .filter(Build.id == build_id,Build.user_id == user_id)
        .first()
    )

# Only have Docstring for create build and CPU. The rest of the components will have similar Args and returns

    @staticmethod
    def add_cpu_to_build(
        db: Session,
        build_id: int,
        part_id: int,
        user_id: int,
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
        build = db.query(Build).filter(Build.id == build_id,Build.user_id == user_id,).first()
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
        user_id: int,
        selected_pricing_id: int | None = None
    ) -> BuildPart | None:
        """
        Add a Mobo to the build.

        Args:
            db: Database session
            build_id: ID of the build
            part_id: ID of the mobo part
            selected_pricing_id: Optional pricing ID

        Returns:
            BuildPart | None: Created build part if successful, None otherwise
        """
        build = db.query(Build).filter(Build.id == build_id,Build.user_id == user_id,).first()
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
        user_id: int,
        selected_pricing_id: int | None = None
    ) -> BuildPart | None:
        """
        Add a Ram to the build.

        Args:
            db: Database session
            build_id: ID of the build
            part_id: ID of the Ram part
            selected_pricing_id: Optional pricing ID

        Returns:
            BuildPart | None: Created build part if successful, None otherwise
        """
        build = db.query(Build).filter(Build.id == build_id,Build.user_id == user_id,).first()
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
        user_id: int,
        selected_pricing_id: int | None = None
    ) -> BuildPart | None:
        """
        Add a storage to the build.

        Args:
            db: Database session
            build_id: ID of the build
            part_id: ID of the storage part
            selected_pricing_id: Optional pricing ID

        Returns:
            BuildPart | None: Created build part if successful, None otherwise
        """
        build = db.query(Build).filter(Build.id == build_id,Build.user_id == user_id,).first()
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
        user_id: int,
        selected_pricing_id: int | None = None
    ) -> BuildPart | None:
        """
        Add a GPU to the build.

        Args:
            db: Database session
            build_id: ID of the build
            part_id: ID of the GPU part
            selected_pricing_id: Optional pricing ID

        Returns:
            BuildPart | None: Created build part if successful, None otherwise
        """
        build = db.query(Build).filter(Build.id == build_id,Build.user_id == user_id,).first()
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
        user_id: int,
        selected_pricing_id: int | None = None
    ) -> BuildPart | None:
        """
        Add a case to the build.

        Args:
            db: Database session
            build_id: ID of the build
            part_id: ID of the case part
            selected_pricing_id: Optional pricing ID

        Returns:
            BuildPart | None: Created build part if successful, None otherwise
        """
        build = db.query(Build).filter(Build.id == build_id,Build.user_id == user_id,).first()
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
        user_id: int,
        selected_pricing_id: int | None = None
    ) -> BuildPart | None:
        """
        Add a PSU to the build.

        Args:
            db: Database session
            build_id: ID of the build
            part_id: ID of the PSU part
            selected_pricing_id: Optional pricing ID

        Returns:
            BuildPart | None: Created build part if successful, None otherwise
        """
        build = db.query(Build).filter(Build.id == build_id,Build.user_id == user_id,).first()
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
    
# Delete part from build using build_part_id

    @staticmethod
    def remove_part_from_build(db: Session, build_id: int, build_part_id: int, user_id: int,) -> bool:
        """
        Remove a part from a build via PartID

        Args:
            db: Database session
            build_part_id: ID of the build part to remove

        Returns:
            bool: True if deleted successfully, False if not found
        """
        build_part = (
            db.query(BuildPart)
            .join(Build, BuildPart.build_id == Build.id)
            .filter(BuildPart.id == build_part_id,BuildPart.build_id == build_id,Build.user_id == user_id,)
            .first()
    )
    
        if not build_part:
            return False
        
        db.delete(build_part)
        db.commit()
        return True   

    @staticmethod
    def update_build(
        db: Session,
        build_id: int,
        build_update: BuildUpdate,
        user_id: int
    ) -> Build | None:
        """
        Update a build's name and/or description.

        Args:
            db: Database session
            build_id: ID of the build to update
            build_update: New build data

        Returns:
            Build | None: Updated build if found, None otherwise
        """
        build = db.query(Build).filter(Build.id == build_id,Build.user_id == user_id).first()
    
        if not build:
            return None
    
        if build_update.name is not None:
            build.name = build_update.name
        if build_update.description is not None:
            build.description = build_update.description
    
        db.commit()
        db.refresh(build)
        return build
    
    @staticmethod
    def get_builds_by_user(db: Session, user_id: int) -> list[Build]:
        """
        Get all builds for a specific user.

        Args:
            db: Database session
            user_id: ID of the user

        Returns:
            list[Build]: List of all builds belonging to the user
        """
        return (
        db.query(Build)
        .filter(Build.user_id == user_id)
        .order_by(Build.created_at.desc())
        .all()
    )