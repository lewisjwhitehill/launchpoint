from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class CreatorBase(BaseModel):
    name: str
    school: str
    sport: str
    primary_platform: str

    followers_tiktok: int = 0
    followers_instagram: int = 0
    followers_youtube: int = 0

    avg_views: float = 0.0
    avg_engagement_rate: float = Field(0.0, ge=0.0, le=1.0)
    fraud_score: float = Field(0.0, ge=0.0, le=1.0)
    is_active: bool = True


class CreatorCreate(CreatorBase):
    pass


class CreatorRead(CreatorBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class CampaignBase(BaseModel):
    brand_name: str
    name: str

    target_schools: str | None = None
    target_sports: str | None = None

    min_followers: int | None = None
    max_followers: int | None = None

    preferred_platforms: str | None = None

    weight_school_match: float = 0.4
    weight_sport_match: float = 0.3
    weight_engagement: float = 0.2
    weight_fraud_penalty: float = 0.1


class CampaignCreate(CampaignBase):
    pass


class CampaignRead(CampaignBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ScoreComponents(BaseModel):
    school_match: float
    sport_match: float
    engagement: float
    fraud_penalty: float
    follower_fit: float


class RecommendationResult(BaseModel):
    creator: CreatorRead
    total_score: float
    components: ScoreComponents
