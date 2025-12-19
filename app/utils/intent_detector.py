from services.llm_service import call_llm


def detect_intent(query):
result = call_llm([
{"role": "user", "content": f"Classify this query as ga4, seo, or both: {query}"}
])
return result.strip().lower()