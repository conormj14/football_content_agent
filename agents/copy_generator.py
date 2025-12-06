from google import genai
from google.genai import types
import json
from typing import Dict, Any

class CopyGeneratorAgent:
    """
    Agent responsible for generating final, compelling, platform-specific social
    media copy based on a strategic plan from the ContentStrategistAgent.
    """
    def __init__(self, client: genai.Client, team_name: str):
        self.client = client
        self.team_name = team_name
        self.model = 'gemini-2.5-flash' # Flash is often fast and sufficient for creative writing tasks

    def generate_copy(self, task: Dict[str, Any], platform: str = "Twitter") -> str:
        """
        Generates the social media post text based on a specific task object.

        Args:
            task: A dictionary representing a single content task from the
                  ContentStrategist (e.g., {'day': 'Monday', 'theme': '...', ...}).
            platform: The target social media platform (e.g., "Twitter", "Instagram").

        Returns:
            The generated social media copy as a string.
        """

        # Unpack key components from the task dictionary
        day = task.get("day", "Today")
        theme = task.get("theme", "General update")
        content_type = task.get("content_type", "Text Post")
        action = task.get("action_for_copy_generator", "Write a short, engaging post.")

        # --- High-Quality Prompt Construction ---

        # 1. Define the Persona (System Instruction)
        system_instruction = (
            "You are a highly creative and engaging Social Media Copywriter for a professional "
            f"football club, **{self.team_name}**. Your tone must be energetic, enthusiastic, and "
            "appeal directly to the club's passionate fanbase. Use relevant football terminology "
            "and strong calls to action. Use emojis appropriate for the content and platform."
        )

        # 2. Define the User Goal (The Specific Task)
        prompt = f"""
        **Marketing Copy Generation Task**

        **Target Platform:** {platform}
        **Day of the Week:** {day}
        **Content Theme:** {theme} ({content_type})

        **Specific Instruction from Strategist:** "{action}"

        **Constraints:**
        1. Keep the copy concise and optimized for the {platform} audience.
        2. Ensure the copy drives engagement (e.g., asks a question or uses a call to action).
        3. Do not exceed the length of a typical, effective post for this platform.

        Generate ONLY the final social media copy. Do not include any introductory or concluding remarks.
        """

        # 3. Generate the Content
        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt,
                config = types.GenerateContentConfig(
                    system_instruction=system_instruction,
                )
            )
            return response.text
        except Exception as e:
            return f"Error generating copy for task '{theme}': {e}"
