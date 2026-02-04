# Launchpoint Matcher

A small, realistic backend service for creator matching inspired by a Launchpoint-style marketplace for college athletes and campus creators. This mock service focuses on a transparent scoring pipeline that recommends the best creators for a brand campaign.

## Tech Stack
- FastAPI
- SQLite
- SQLAlchemy
- Pydantic

## Setup
1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the API:

```bash
uvicorn app.main:app --reload
```

The SQLite database file will be created automatically on startup.

## Example Requests

Create a creator:

```bash
curl -X POST http://127.0.0.1:8000/creators \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Jordan Lee",
    "school": "UCLA",
    "sport": "Basketball",
    "primary_platform": "tiktok",
    "followers_tiktok": 120000,
    "followers_instagram": 45000,
    "followers_youtube": 0,
    "avg_views": 38000,
    "avg_engagement_rate": 0.12,
    "fraud_score": 0.1,
    "is_active": true
  }'
```

Create a campaign:

```bash
curl -X POST http://127.0.0.1:8000/campaigns \
  -H "Content-Type: application/json" \
  -d '{
    "brand_name": "Launchpoint",
    "name": "Campus Drop",
    "target_schools": "UCLA,USC",
    "target_sports": "Basketball,Football",
    "min_followers": 5000,
    "max_followers": 200000,
    "preferred_platforms": "tiktok,instagram",
    "weight_school_match": 0.4,
    "weight_sport_match": 0.3,
    "weight_engagement": 0.2,
    "weight_fraud_penalty": 0.1
  }'
```

Get recommendations:

```bash
curl "http://127.0.0.1:8000/campaigns/1/recommendations?limit=5"
```

## Notes on Scoring
The scoring logic is intentionally transparent and deterministic, meant to demonstrate how a simple “sports AI matching” core could be implemented. Each recommendation response includes component scores for school match, sport match, follower fit, engagement, and a fraud penalty.
