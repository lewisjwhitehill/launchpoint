from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from .. import crud, schemas
from ..database import get_db

router = APIRouter(prefix="/creators", tags=["creators"])


@router.post("", response_model=schemas.CreatorRead)
def create_creator(
    creator: schemas.CreatorCreate,
    db: Session = Depends(get_db),
):
    return crud.create_creator(db, creator)


@router.get("", response_model=list[schemas.CreatorRead])
def list_creators(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
):
    return crud.get_creators(db, skip=skip, limit=limit)


@router.get("/{creator_id}", response_model=schemas.CreatorRead)
def get_creator(
    creator_id: int,
    db: Session = Depends(get_db),
):
    creator = crud.get_creator(db, creator_id)
    if not creator:
        raise HTTPException(status_code=404, detail="Creator not found")
    return creator
