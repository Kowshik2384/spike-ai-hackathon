import json
from services.llm_service import call_llm
from services.ga4_service import query_ga4
from utils.validators import validate_ga4_plan


SYSTEM_PROMPT = """
You are a GA4 expert.
Convert the query into a GA4 Data API plan.
Return ONLY valid JSON:
{
"metrics": [{"name": ""}],
"dimensions": [{"name": ""}],
"date_range": {"start_date": "", "end_date": ""}
}
"""


class AnalyticsAgent:
def run(self, query, property_id):
plan_text = call_llm([
{"role": "system", "content": SYSTEM_PROMPT},
{"role": "user", "content": query}
])


plan = json.loads(plan_text)
validate_ga4_plan(plan)


data = query_ga4(property_id, plan)
return {
"data": data,
"summary": "GA4 query executed successfully" if data else "No data available"
}