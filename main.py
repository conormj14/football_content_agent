# main.py
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.types import (
    Tool,
    GenerateContentConfig,
    GoogleSearch,
)
from agents.tools import get_recent_football_news, AVAILABLE_TOOLS
from agents.content_strategist import ContentStrategistAgent
from agents.copy_generator import CopyGeneratorAgent
import json

# --- Initialization ---
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file.")

client = genai.Client(api_key=API_KEY)
team_name = input("Enter the football team name: ")
date_range = input("Enter the date range for the news (e.g., 'past 7 days'): ")


## 1. Agent 1: News Scout (Tool Call in Orchestrator)
print(f"\n📢 Step 1: Orchestrator calls News Scout tool...")
tool_input = get_recent_football_news(team_name, date_range) # This returns the query
tool_call = f"recent football news for {tool_input} over the {date_range}"

response = client.models.generate_content(
    model = "gemini-2.5-flash",
    contents= f"Search for news relating to {team_name} during the last {date_range}",
    config= GenerateContentConfig(
        tools=[Tool(google_search=GoogleSearch())]
    )
)

# The orchestrator executes the search using the Google Search tool
# (The system will handle this search execution and return the results)
# The actual execution happens in the next step when the orchestrator presents
# the search results back to the Strategist Agent.


## 2. Agent 2: Content Strategist
print(f"⚽ Step 2: Content Strategist Agent starts planning...")

# Placeholder for the actual search result from the executed tool call
# In a real run with the live search tool, the orchestrator would feed
# the search results back here.
raw_news_data = response.text

strategist = ContentStrategistAgent(client)
content_plan_json = strategist.plan_content(raw_news_data)

print("\n✅ Content Plan Generated (JSON):")
print(content_plan_json)


## 3. Agent 3: Copy Generator
print("\n📝 Step 3: Copy Generator Agent drafting content...")

# Parse the JSON output from the Strategist
try:
    content_plan = json.loads(content_plan_json)
except json.JSONDecodeError:
    print("Error: Strategist did not return valid JSON.")
    content_plan = []

copy_generator = CopyGeneratorAgent(client, team_name=team_name)

# Iterate through the plan and generate copy for each task
final_content = []
for task in content_plan:
    platform = "Twitter" # You can make this dynamic later
    copy = copy_generator.generate_copy(task, platform=platform)

    final_content.append({
        "Day": task.get("day"),
        "Theme": task.get("theme"),
        "Platform": platform,
        "Copy": copy
    })
    print(f"   -> Copy for {task.get('day')} ({task.get('content_type')}) drafted.")

# --- Final Output ---
print("\n--- ⚽ FINAL CONTENT CALENDAR ---")
for item in final_content:
    print(f"\n## {item['Day']} - {item['Platform']} ({item['Theme']})")
    print("---------------------------------------")
    print(item['Copy'])
