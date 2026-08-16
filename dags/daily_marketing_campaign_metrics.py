from airflow.sdk import dag, task
from pendulum import datetime


@dag(
    start_date=datetime(2026, 8, 15),
    schedule="@daily",
    catchup=False,
    default_args={"owner": "marketing-team", "retries": 2},
    tags=["example", "marketing", "daily"],
)
def daily_marketing_campaign_metrics():
    """Calculate daily campaign performance metrics from sample marketing events."""

    @task
    def extract_campaign_events() -> list[dict]:
        return [
            {"campaign": "summer_launch", "impressions": 1200, "clicks": 96, "conversions": 12},
            {"campaign": "retention_offer", "impressions": 850, "clicks": 68, "conversions": 10},
            {"campaign": "brand_awareness", "impressions": 1500, "clicks": 45, "conversions": 3},
        ]

    @task
    def calculate_campaign_metrics(events: list[dict]) -> list[dict]:
        return [
            {
                "campaign": event["campaign"],
                "click_through_rate": round(event["clicks"] / event["impressions"], 4),
                "conversion_rate": round(event["conversions"] / event["clicks"], 4),
            }
            for event in events
        ]

    @task
    def rank_campaigns(metrics: list[dict]) -> list[dict]:
        return sorted(metrics, key=lambda metric: metric["conversion_rate"], reverse=True)

    @task
    def publish_campaign_report(ranked_campaigns: list[dict]) -> None:
        for rank, campaign in enumerate(ranked_campaigns, start=1):
            print(
                f"{rank}. {campaign['campaign']} - "
                f"CTR: {campaign['click_through_rate']:.2%}, "
                f"conversion: {campaign['conversion_rate']:.2%}"
            )

    publish_campaign_report(rank_campaigns(calculate_campaign_metrics(extract_campaign_events())))


daily_marketing_campaign_metrics()
