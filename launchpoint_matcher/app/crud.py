from sqlalchemy.orm import Session

from . import models, schemas


def get_creator(db: Session, creator_id: int) -> models.Creator | None:
    return db.query(models.Creator).filter(models.Creator.id == creator_id).first()


def get_creators(db: Session, skip: int = 0, limit: int = 100) -> list[models.Creator]:
    return db.query(models.Creator).offset(skip).limit(limit).all()


def create_creator(db: Session, creator_create: schemas.CreatorCreate) -> models.Creator:
    creator = models.Creator(**creator_create.model_dump())
    db.add(creator)
    db.commit()
    db.refresh(creator)
    return creator


def get_campaign(db: Session, campaign_id: int) -> models.Campaign | None:
    return db.query(models.Campaign).filter(models.Campaign.id == campaign_id).first()


def get_campaigns(db: Session, skip: int = 0, limit: int = 100) -> list[models.Campaign]:
    return db.query(models.Campaign).offset(skip).limit(limit).all()


def create_campaign(db: Session, campaign_create: schemas.CampaignCreate) -> models.Campaign:
    campaign = models.Campaign(**campaign_create.model_dump())
    db.add(campaign)
    db.commit()
    db.refresh(campaign)
    return campaign
