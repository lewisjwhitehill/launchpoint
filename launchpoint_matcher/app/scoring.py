from __future__ import annotations

from .models import Campaign, Creator
from .schemas import ScoreComponents

FOLLOWER_FIT_WEIGHT = 0.1


def _parse_csv(value: str | None) -> set[str]:
    if not value:
        return set()
    return {item.strip().lower() for item in value.split(",") if item.strip()}


def _clamp(value: float, min_value: float = 0.0, max_value: float = 1.0) -> float:
    return max(min_value, min(max_value, value))


def _creator_total_followers(creator: Creator, preferred_platforms: set[str]) -> int:
    totals = {
        "tiktok": creator.followers_tiktok,
        "instagram": creator.followers_instagram,
        "youtube": creator.followers_youtube,
    }

    if preferred_platforms:
        return sum(
            count
            for platform, count in totals.items()
            if platform in preferred_platforms
        )

    return sum(totals.values())


def _follower_fit_score(
    total_followers: int,
    min_followers: int | None,
    max_followers: int | None,
) -> float:
    if min_followers is None and max_followers is None:
        return 1.0

    if min_followers is not None and max_followers is not None:
        if min_followers <= total_followers <= max_followers:
            return 1.0
        if total_followers < min_followers:
            return _clamp(total_followers / float(min_followers))
        return _clamp(max_followers / float(total_followers))

    if min_followers is not None:
        return _clamp(total_followers / float(min_followers))

    if max_followers is not None:
        return _clamp(max_followers / float(max(total_followers, 1)))

    return 0.0


def score_creator_for_campaign(
    creator: Creator,
    campaign: Campaign,
) -> tuple[float, ScoreComponents]:
    target_schools = _parse_csv(campaign.target_schools)
    target_sports = _parse_csv(campaign.target_sports)
    preferred_platforms = _parse_csv(campaign.preferred_platforms)

    school_match = 1.0 if creator.school.lower() in target_schools else 0.0
    sport_match = 1.0 if creator.sport.lower() in target_sports else 0.0

    engagement = _clamp(creator.avg_engagement_rate)
    fraud_penalty = _clamp(1.0 - creator.fraud_score)

    total_followers = _creator_total_followers(creator, preferred_platforms)
    follower_fit = _follower_fit_score(
        total_followers,
        campaign.min_followers,
        campaign.max_followers,
    )

    total_score = (
        campaign.weight_school_match * school_match
        + campaign.weight_sport_match * sport_match
        + campaign.weight_engagement * engagement
        + campaign.weight_fraud_penalty * fraud_penalty
        + FOLLOWER_FIT_WEIGHT * follower_fit
    )

    components = ScoreComponents(
        school_match=school_match,
        sport_match=sport_match,
        engagement=engagement,
        fraud_penalty=fraud_penalty,
        follower_fit=follower_fit,
    )

    return total_score, components


def recommend_creators(
    creators: list[Creator],
    campaign: Campaign,
    limit: int = 10,
) -> list[tuple[Creator, float, ScoreComponents]]:
    scored: list[tuple[Creator, float, ScoreComponents]] = []

    for creator in creators:
        if not creator.is_active:
            continue
        total_score, components = score_creator_for_campaign(creator, campaign)
        scored.append((creator, total_score, components))

    scored.sort(key=lambda item: item[1], reverse=True)
    return scored[:limit]
