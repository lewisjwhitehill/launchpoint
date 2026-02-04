from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from .. import crud, schemas
from ..database import get_db
from ..scoring import recommend_creators

router = APIRouter(prefix="/campaigns", tags=["recommendations"])


@router.get(
    "/{campaign_id}/recommendations",
    response_model=list[schemas.RecommendationResult],
)
def get_recommendations(
    campaign_id: int,
    limit: int = Query(10, ge=1, le=100),
    school: str | None = Query(None),
    sport: str | None = Query(None),
    platform: str | None = Query(None),
    db: Session = Depends(get_db),
):
    campaign = crud.get_campaign(db, campaign_id)
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")

    creators = crud.get_creators(db, skip=0, limit=1000)

    if school:
        creators = [
            creator for creator in creators if creator.school.lower() == school.lower()
        ]
    if sport:
        creators = [creator for creator in creators if creator.sport.lower() == sport.lower()]
    if platform:
        creators = [
            creator
            for creator in creators
            if creator.primary_platform.lower() == platform.lower()
        ]

    recommendations = recommend_creators(creators, campaign, limit=limit)

    return [
        schemas.RecommendationResult(
            creator=schemas.CreatorRead.model_validate(creator),
            total_score=total_score,
            components=components,
        )
        for creator, total_score, components in recommendations
    ]
