from google import genai
from google.genai import types
from agents.tools import AVAILABLE_TOOLS # Import the tools

class ContentStrategistAgent:
    def __init__(self, client: genai.Client):
        self.client = client
        self.model = 'gemini-2.5-pro' # Use a capable model for complex reasoning
        self.system_instruction = "You are a professional football club content strategist. Your goal is to analyze raw news/match data and plan a week's worth of social media content for a major platform (e.g., X/Twitter). You must identify key narratives, prioritize engagement, and create a clear content schedule."

    def plan_content(self, raw_news_data: str):
        # 1. Prepare the prompt for the LLM
        prompt = (
            f"Here is the raw football data/news:\n\n---\n{raw_news_data}\n---\n\n"
            "Generate a structured, daily content plan for the next 7 days based on this data. "
            "Output a JSON list where each object has 'day', 'theme', and 'target_platform' (e.g., 'Twitter')."
        )

        # 2. Call the LLM with the prompt and tools
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=self.system_instruction,
                response_mime_type="application/json", # Crucial for structured output!
                response_schema={
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "day": {"type": "string"},
                            "theme": {"type": "string"},
                            "content_type": {"type": "string", "enum": ["Highlight", "Poll", "Player Spotlight", "Injury Update"]},
                            "action_for_copy_generator": {"type": "string", "description": "A detailed instruction for the Copy Generator agent."}
                        },
                        "required": ["day", "theme", "content_type", "action_for_copy_generator"]
                    }
                }
            )
        )
        return response.text # Returns the JSON schedule
