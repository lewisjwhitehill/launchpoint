from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from .. import crud, schemas
from ..database import get_db

router = APIRouter(prefix="/campaigns", tags=["campaigns"])


@router.post("", response_model=schemas.CampaignRead)
def create_campaign(
    campaign: schemas.CampaignCreate,
    db: Session = Depends(get_db),
):
    return crud.create_campaign(db, campaign)


@router.get("", response_model=list[schemas.CampaignRead])
def list_campaigns(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
):
    return crud.get_campaigns(db, skip=skip, limit=limit)


@router.get("/{campaign_id}", response_model=schemas.CampaignRead)
def get_campaign(
    campaign_id: int,
    db: Session = Depends(get_db),
):
    campaign = crud.get_campaign(db, campaign_id)
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")
    return campaign
