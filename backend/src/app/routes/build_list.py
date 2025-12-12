"""
API routes for Build Lists.

Define endpoint for creating a build. Define endpoints to add parts to builds
"""
from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.auth import oauth2_scheme
from app.core.dependencies import get_current_user
from app.repository.build_list import BuildListRepository
from app.schemas.build_list import (
    BuildCreate,
    BuildOut,
    BuildPartOut,
    AddComponentRequest,
    BuildUpdate

)

router = APIRouter(
    prefix="/builds",
    tags=["builds"]
)


@router.post(
    "/",
    response_model=BuildOut,
    status_code=status.HTTP_201_CREATED,
)
def create_build(
    build: BuildCreate,
    db: Annotated[Session, Depends(get_db)],
    token: Annotated[str, Depends(oauth2_scheme)],

) -> BuildOut:
    """
    Create a new build.
    
    Args:
        build: Build creation data
        db: Database session
        
    Returns:
        BuildOut: Created build
    """
    user = get_current_user(token, db)
    new_build = BuildListRepository.create_build(db, build,user.id)
    return new_build

# Delete build via build ID

@router.delete(
    "/{build_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_build(
    build_id: int,
    db: Annotated[Session, Depends(get_db)],
    token: Annotated[str, Depends(oauth2_scheme)],
):
    """
    Delete a build and all its parts.
    
    Args:
        build_id: ID of the build to delete
        db: Database session
        
    Raises:
        HTTPException: If build not found
    """
    user = get_current_user(token, db)
    deleted = BuildListRepository.delete_build(db, build_id, user.id)
    
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Build with id {build_id} not found"
        )

@router.get(
    "/me",
    response_model=list[BuildOut],
)
def get_my_builds(
    db: Annotated[Session, Depends(get_db)],
    token: Annotated[str, Depends(oauth2_scheme)],
) -> list[BuildOut]:
    """
    Get all builds for the current user.
    
    Args:
        db: Database session
        token: OAuth2 token
        
    Returns:
        list[BuildOut]: List of all user's builds
    """
    user = get_current_user(token, db)
    builds = BuildListRepository.get_builds_by_user(db, user.id)
    return builds

# Route to get list of parts from build. Requires ID of build. 

@router.get(
    "/{build_id}",
    response_model=BuildOut,
)
def get_build(
    build_id: int,
    db: Annotated[Session, Depends(get_db)],
    token: Annotated[str, Depends(oauth2_scheme)],
) -> BuildOut:
    """
    Get a build with all its parts.
    
    Args:
        build_id: ID of build (int)
        db: Database session
        
    Returns:
        BuildOut: Build with all parts
        
    Raises:
        HTTPException: If build with given ID is not found
    """
    user = get_current_user(token, db)
    build = BuildListRepository.get_build_by_id(db, build_id, user.id)
    
    if not build:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Build with id {build_id} not found"
        )
    
    return build

from app.services import build_list as build_list_service

# Route to get total price of build. Requires user's build to in DB. Parts do not have to be in build
@router.get(
    "/{build_id}/total",
)
def get_build_total(
    build_id: int,
    db: Annotated[Session, Depends(get_db)],
    token: Annotated[str, Depends(oauth2_scheme)],
):
    """
    Get the total price of all parts in a build.
    
    Args:
        build_id: ID of the build (required)
        db: Database session
        
    Returns:
        dict: Build ID and total price
        
    Raises:
        HTTPException: If build with given ID is not found
    """
    user = get_current_user(token, db) 
    total = build_list_service.calculate_build_total_price(db, build_id, user.id)
    
    if total is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Build with id {build_id} not found"
        )
    
    return {"build_id": build_id, "total_price": total}

# Only has docstring for CPU. Args, Return, Raises are generally the same for all components

@router.post(
    "/{build_id}/cpu",
    response_model=BuildPartOut,
    status_code=status.HTTP_201_CREATED,
)
def add_cpu(
    build_id: int,
    request: AddComponentRequest,
    db: Annotated[Session, Depends(get_db)],token: Annotated[str, Depends(oauth2_scheme)],
) -> BuildPartOut:
    """
    Add a CPU to the build.
    
    Args:
        build_id: ID of the build
        request: Component data (part_id, optional pricing_id)
        db: Database session
        
    Returns:
        BuildPartOut: Created build part
        
    Raises:
        HTTPException: If build ID is invalid or part is not a CPU
    """
    user = get_current_user(token, db)
    result = BuildListRepository.add_cpu_to_build(
        db,
        build_id,
        request.part_id,
        user.id,
        request.selected_pricing_id
    )
    
    if not result:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid build ID or part is not a CPU or mismatched pricing ID"
        )
    
    return result


@router.post(
    "/{build_id}/motherboard",
    response_model=BuildPartOut,
    status_code=status.HTTP_201_CREATED,
)
def add_motherboard(
    build_id: int,
    request: AddComponentRequest,
    db: Annotated[Session, Depends(get_db)],token: Annotated[str, Depends(oauth2_scheme)],
) -> BuildPartOut:
    """
    Add a mobo to the build.
    
    Args:
        build_id: ID of the build
        request: Component data (part_id, optional pricing_id)
        db: Database session
        
    Returns:
        BuildPartOut: Created build part
        
    Raises:
        HTTPException: If build ID is invalid or part is not a mobo
    """
    user = get_current_user(token, db)
    result = BuildListRepository.add_motherboard_to_build(
        db,
        build_id,
        request.part_id,
        user.id,
        request.selected_pricing_id
    )
    
    if not result:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid build ID or part is not a Motherboard or mismatched pricing ID"
        )
    
    return result


@router.post(
    "/{build_id}/ram",
    response_model=BuildPartOut,
    status_code=status.HTTP_201_CREATED,
)
def add_ram(
    build_id: int,
    request: AddComponentRequest,
    db: Annotated[Session, Depends(get_db)],token: Annotated[str, Depends(oauth2_scheme)],
) -> BuildPartOut:
    """
    Add a ram to the build.
    
    Args:
        build_id: ID of the build
        request: Component data (part_id, optional pricing_id)
        db: Database session
        
    Returns:
        BuildPartOut: Created build part
        
    Raises:
        HTTPException: If build ID is invalid or part is not a ram
    """
    user = get_current_user(token, db)
    result = BuildListRepository.add_ram_to_build(
        db,
        build_id,
        request.part_id,
        user.id,
        request.selected_pricing_id
    )
    
    if not result:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid build ID or part is not RAM or mismatched pricing ID"
        )
    
    return result


@router.post(
    "/{build_id}/storage",
    response_model=BuildPartOut,
    status_code=status.HTTP_201_CREATED,
)
def add_storage(
    build_id: int,
    request: AddComponentRequest,
    db: Annotated[Session, Depends(get_db)],token: Annotated[str, Depends(oauth2_scheme)],
) -> BuildPartOut:
    """
    Add storage to the build.
    
    Args:
        build_id: ID of the build
        request: Component data (part_id, optional pricing_id)
        db: Database session
        
    Returns:
        BuildPartOut: Created build part
        
    Raises:
        HTTPException: If build ID is invalid or part is not a storage
    """
    user = get_current_user(token, db)
    result = BuildListRepository.add_storage_to_build(
        db,
        build_id,
        request.part_id,
        user.id,
        request.selected_pricing_id
    )
    
    if not result:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid build ID or part is not Storage or mismatched pricing ID"
        )
    
    return result


@router.post(
    "/{build_id}/gpu",
    response_model=BuildPartOut,
    status_code=status.HTTP_201_CREATED,
)
def add_gpu(
    build_id: int,
    request: AddComponentRequest,
    db: Annotated[Session, Depends(get_db)],token: Annotated[str, Depends(oauth2_scheme)],
) -> BuildPartOut:
    """
    Add a gpu to the build.
    
    Args:
        build_id: ID of the build
        request: Component data (part_id, optional pricing_id)
        db: Database session
        
    Returns:
        BuildPartOut: Created build part
        
    Raises:
        HTTPException: If build ID is invalid or part is not a gpu
    """
    user = get_current_user(token, db)
    result = BuildListRepository.add_gpu_to_build(
        db,
        build_id,
        request.part_id,
        user.id,
        request.selected_pricing_id
    )
    
    if not result:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid build ID or part is not a GPU or mismatched pricing ID"
        )
    
    return result


@router.post(
    "/{build_id}/case",
    response_model=BuildPartOut,
    status_code=status.HTTP_201_CREATED,
)
def add_case(
    build_id: int,
    request: AddComponentRequest,
    db: Annotated[Session, Depends(get_db)],token: Annotated[str, Depends(oauth2_scheme)],
) -> BuildPartOut:
    """
    Add a case to the build.
    
    Args:
        build_id: ID of the build
        request: Component data (part_id, optional pricing_id)
        db: Database session
        
    Returns:
        BuildPartOut: Created build part
        
    Raises:
        HTTPException: If build ID is invalid or part is not a case
    """
    user = get_current_user(token, db)
    result = BuildListRepository.add_case_to_build(
        db,
        build_id,
        request.part_id,
        user.id,
        request.selected_pricing_id
    )
    
    if not result:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid build ID or part is not a Case or mismatched pricing ID"
        )
    
    return result


@router.post(
    "/{build_id}/psu",
    response_model=BuildPartOut,
    status_code=status.HTTP_201_CREATED,
)
def add_psu(
    build_id: int,
    request: AddComponentRequest,
    db: Annotated[Session, Depends(get_db)],token: Annotated[str, Depends(oauth2_scheme)],
) -> BuildPartOut:
    """
    Add a psu to the build.
    
    Args:
        build_id: ID of the build
        request: Component data (part_id, optional pricing_id)
        db: Database session
        
    Returns:
        BuildPartOut: Created build part
        
    Raises:
        HTTPException: If build ID is invalid or part is not a psu
    """
    user = get_current_user(token, db)
    result = BuildListRepository.add_psu_to_build(
        db,
        build_id,
        request.part_id,
        user.id,
        request.selected_pricing_id
    )
    
    if not result:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid build ID or part is not a PSU or mismatched pricing ID"
        )
    
    return result

@router.delete(
    "/{build_id}/parts/{build_part_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def remove_part_from_build(
    build_id: int,
    build_part_id: int,
    db: Annotated[Session, Depends(get_db)],
    token: Annotated[str, Depends(oauth2_scheme)],
):
    """
    Remove a part from the build.
    
    Args:
        build_id: ID of the build
        build_part_id: ID of the build part to remove
        db: Database session
        
    Raises:
        HTTPException: If build part not found
    """
    user = get_current_user(token, db)
    deleted = BuildListRepository.remove_part_from_build(db, build_id,build_part_id,user.id,)
    
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Build not found or part not found in build"
        )
    
@router.put(
    "/{build_id}",
    response_model=BuildOut,
)
def update_build(
    build_id: int,
    build_update: BuildUpdate,
    db: Annotated[Session, Depends(get_db)],
    token: Annotated[str, Depends(oauth2_scheme)],
) -> BuildOut:
    """
    Update build name and description    
    Args:
        build_id: ID of the build to update
        build_update: New build data
        db: Database session
        
    Returns:
        BuildOut: Updated build
        
    Raises:
        HTTPException: If build not found
    """
    user = get_current_user(token, db)
    updated_build = BuildListRepository.update_build(db, build_id, build_update, user.id)
    
    if not updated_build:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Build with id {build_id} not found"
        )
    
    return updated_build

