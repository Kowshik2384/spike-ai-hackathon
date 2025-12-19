import os
import time
from openai import OpenAI, APIError


client = OpenAI(
api_key=os.getenv("LITELLM_API_KEY"),
base_url="http://3.110.18.218"
)


MODEL = "gemini-2.5-flash"


def call_llm(messages, max_retries=5):
delay = 1
for _ in range(max_retries):
try:
res = client.chat.completions.create(
model=MODEL,
messages=messages,
temperature=0.2
)
return res.choices[0].message.content
except APIError as e:
if e.status_code == 429:
time.sleep(delay)
delay *= 2
else:
raise e
raise RuntimeError("LiteLLM failed after retries")