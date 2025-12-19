from utils.intent_detector import detect_intent
from agents.analytics_agent import AnalyticsAgent
from agents.seo_agent import SEOAgent
from services.llm_service import call_llm


class Orchestrator:
def __init__(self):
self.analytics_agent = AnalyticsAgent()
self.seo_agent = SEOAgent()


def handle(self, query, property_id=None):
intent = detect_intent(query)


if intent == "ga4":
if not property_id:
raise ValueError("propertyId required for GA4 queries")
return self.analytics_agent.run(query, property_id)


if intent == "seo":
return self.seo_agent.run(query)


ga = self.analytics_agent.run(query, property_id)
seo = self.seo_agent.run(query)


explanation = call_llm([
{"role": "user", "content": f"Explain insights from this data. GA4: {ga} SEO: {seo}"}
])


return {
"analytics": ga,
"seo": seo,
"explanation": explanation
}