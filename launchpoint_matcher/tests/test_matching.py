from app.models import Campaign, Creator
from app.scoring import recommend_creators, score_creator_for_campaign


def test_scoring_prefers_target_match():
    campaign = Campaign(
        brand_name="Launchpoint",
        name="Campus Drop",
        target_schools="UCLA",
        target_sports="Basketball",
        min_followers=5000,
        max_followers=200000,
        preferred_platforms="tiktok",
        weight_school_match=0.4,
        weight_sport_match=0.3,
        weight_engagement=0.2,
        weight_fraud_penalty=0.1,
    )

    good_creator = Creator(
        name="Jordan Lee",
        school="UCLA",
        sport="Basketball",
        primary_platform="tiktok",
        followers_tiktok=120000,
        followers_instagram=45000,
        followers_youtube=0,
        avg_views=38000.0,
        avg_engagement_rate=0.12,
        fraud_score=0.1,
        is_active=True,
    )

    random_creator = Creator(
        name="Casey Kim",
        school="Arizona",
        sport="Swimming",
        primary_platform="instagram",
        followers_tiktok=800,
        followers_instagram=3200,
        followers_youtube=0,
        avg_views=900.0,
        avg_engagement_rate=0.04,
        fraud_score=0.1,
        is_active=True,
    )

    good_score, _ = score_creator_for_campaign(good_creator, campaign)
    random_score, _ = score_creator_for_campaign(random_creator, campaign)

    assert good_score > random_score


def test_high_fraud_is_penalized():
    campaign = Campaign(
        brand_name="Launchpoint",
        name="Campus Drop",
        target_schools="UCLA",
        target_sports="Basketball",
        min_followers=5000,
        max_followers=200000,
        preferred_platforms="tiktok",
        weight_school_match=0.4,
        weight_sport_match=0.3,
        weight_engagement=0.2,
        weight_fraud_penalty=0.1,
    )

    trustworthy = Creator(
        name="Taylor Green",
        school="UCLA",
        sport="Basketball",
        primary_platform="tiktok",
        followers_tiktok=80000,
        followers_instagram=12000,
        followers_youtube=0,
        avg_views=25000.0,
        avg_engagement_rate=0.1,
        fraud_score=0.05,
        is_active=True,
    )

    sketchy = Creator(
        name="Morgan Ray",
        school="UCLA",
        sport="Basketball",
        primary_platform="tiktok",
        followers_tiktok=80000,
        followers_instagram=12000,
        followers_youtube=0,
        avg_views=25000.0,
        avg_engagement_rate=0.1,
        fraud_score=0.9,
        is_active=True,
    )

    trustworthy_score, _ = score_creator_for_campaign(trustworthy, campaign)
    sketchy_score, _ = score_creator_for_campaign(sketchy, campaign)

    assert trustworthy_score > sketchy_score


def test_recommendations_are_sorted():
    campaign = Campaign(
        brand_name="Launchpoint",
        name="Campus Drop",
        target_schools="UCLA",
        target_sports="Basketball",
        min_followers=5000,
        max_followers=200000,
        preferred_platforms="tiktok",
        weight_school_match=0.4,
        weight_sport_match=0.3,
        weight_engagement=0.2,
        weight_fraud_penalty=0.1,
    )

    creators = [
        Creator(
            name="Jordan Lee",
            school="UCLA",
            sport="Basketball",
            primary_platform="tiktok",
            followers_tiktok=120000,
            followers_instagram=45000,
            followers_youtube=0,
            avg_views=38000.0,
            avg_engagement_rate=0.12,
            fraud_score=0.1,
            is_active=True,
        ),
        Creator(
            name="Casey Kim",
            school="Arizona",
            sport="Swimming",
            primary_platform="instagram",
            followers_tiktok=800,
            followers_instagram=3200,
            followers_youtube=0,
            avg_views=900.0,
            avg_engagement_rate=0.04,
            fraud_score=0.1,
            is_active=True,
        ),
    ]

    recommendations = recommend_creators(creators, campaign, limit=2)

    assert recommendations[0][0].name == "Jordan Lee"
