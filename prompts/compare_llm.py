import json
import re

from dotenv import load_dotenv

from llm.providers import ask

load_dotenv()

INPUT_TEXT = """
On July 12th, 2023, Andrew Petrov and John Smith arrived in Singapore.
Later, they met with Maria at a conference held at Marina Bay Sands.
The next meeting is scheduled for August 20th.
"""

PROMPT = f"""Extract from the text:
1. All PERSON NAMES
2. All DATES (in any format)
3. All LOCATIONS (cities, countries, venues)

Return only JSON: {{"names": [...], "dates": [...], "places": [...]}}

Text:
\"\"\"{INPUT_TEXT}\"\"\"
"""


def parse_json(raw: str) -> dict:
    match = re.search(r"\{.*\}", raw, re.DOTALL)
    return json.loads(match.group(0)) if match else {"names": [], "dates": [], "places": []}


def normalize(data: dict) -> dict:
    return {
        "names": sorted({n.strip().title() for n in data.get("names", [])}),
        "dates": sorted({d.strip() for d in data.get("dates", [])}),
        "places": sorted({p.strip() for p in data.get("places", [])}),
    }


if __name__ == "__main__":
    results = {p: normalize(parse_json(ask(p, PROMPT))) for p in ("openai", "claude")}
    print(json.dumps(results, indent=2))
    for key in ("names", "dates", "places"):
        diff = set(results["openai"][key]) ^ set(results["claude"][key])
        print(f"{key}: {'match' if not diff else 'differ: ' + ', '.join(sorted(diff))}")
