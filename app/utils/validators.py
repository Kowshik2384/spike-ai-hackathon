ALLOWED_METRICS = {"screenPageViews", "sessions", "totalUsers"}
ALLOWED_DIMENSIONS = {"date", "pagePath"}


def validate_ga4_plan(plan):
for m in plan["metrics"]:
if m["name"] not in ALLOWED_METRICS:
raise ValueError("Invalid GA4 metric")
for d in plan["dimensions"]:
if d["name"] not in ALLOWED_DIMENSIONS:
raise ValueError("Invalid GA4 dimension")