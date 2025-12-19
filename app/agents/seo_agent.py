from services.sheets_service import load_sheet


class SEOAgent:
def run(self, query):
df = load_sheet()
q = query.lower()


if "https" in q:
df = df[~df["Address"].str.startswith("https")]
if "title" in q:
df = df[df["Title 1 Length"] > 60]


return {
"count": len(df),
"urls": df["Address"].head(10).tolist()
}