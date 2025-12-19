from google.analytics.data_v1beta import BetaAnalyticsDataClient
from google.analytics.data_v1beta.types import RunReportRequest
from google.oauth2 import service_account


SCOPES = ["https://www.googleapis.com/auth/analytics.readonly"]


credentials = service_account.Credentials.from_service_account_file(
"credentials.json", scopes=SCOPES
)


client = BetaAnalyticsDataClient(credentials=credentials)


def query_ga4(property_id, plan):
request = RunReportRequest(
property=f"properties/{property_id}",
metrics=plan["metrics"],
dimensions=plan["dimensions"],
date_ranges=[plan["date_range"]]
)


response = client.run_report(request)
results = []
for row in response.rows:
results.append({
"dimensions": [d.value for d in row.dimension_values],
"metrics": [m.value for m in row.metric_values]
})
return results