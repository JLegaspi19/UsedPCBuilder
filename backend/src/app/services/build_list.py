"""
Build List services.

Business Logic to return total cost of build
"""
from sqlalchemy.orm import Session
from app.repository.build_list import BuildListRepository

BUILD_NOT_FOUND_MSG = "Build not found."

def calculate_build_total_price(db: Session, build_id: int, user_id: int) -> float | None:
    """
    Calculate the total price of all parts in a build.

    Args:
        db: Database session
        build_id: ID of the build
        user_id: ID of the user (to verify ownership)

    Returns:
        float | None: Total price if build found and belongs to user, None otherwise
    """
    build = BuildListRepository.get_build_by_id(db, build_id, user_id)  # ← Added user_id

    if not build:
        return None

    total_price = 0.0

    for build_part in build.build_parts:
        # Using Selected Pricing from user
        if build_part.selected_pricing:
            price = build_part.selected_pricing.price
        # If none selected, use first available price in DB
        elif build_part.part.pricing:
            price = build_part.part.pricing[0].price
        else:
            # If there is no price in the DB, skip
            continue

        # Multiply by quantity. Simple accumulator 
        total_price += price * build_part.quantity

    return total_price