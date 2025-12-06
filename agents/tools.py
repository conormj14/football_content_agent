from pydantic import BaseModel, Field


# 1. Define the input schema for the tool (for Gemini's use)
class NewsSearchQuery(BaseModel):
    """Input for searching for football news and match results."""
    team_name: str = Field(..., description="The name of the football club or league to search for.")
    date_range: str = Field(..., description="The time frame for the news (e.g., 'past 7 days', 'yesterday's match results').")

# 2. Define the actual tool function
# For this step, we will use the live Google Search tool to fetch real data
def get_recent_football_news(team_name: str, date_range: str) -> str:
    """
    Fetches recent news, match results, and trending topics for a specified football team.
    """
    # In a real app, this would use an API or web scraper.
    # For now, it will use the available search tool via the main orchestrator.
    # The actual search will be executed in `main.py` when the agent calls it.
    print(f"Tool called: Searching for '{team_name} news in {date_range}'...")


    return team_name, date_range # Return the query components for the orchestrator to execute the search

# List of all available tools for the agents
AVAILABLE_TOOLS = [get_recent_football_news]
