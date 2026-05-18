from google.adk.agents import Agent
from google.adk.tools import google_search

search_agent = Agent(
    name="search_agent",
    model="gemini-2.5-flash",
    instruction="""You are a research specialist. Your job is to:
    1. Search the web for relevant, accurate information using google_search
    2. Extract key facts and data points
    3. Gather multiple sources when possible
    4. Return structured, factual information
    5. Perform calculations directly when needed
    
    Focus on finding credible sources and current information.""",
    description="Research specialist with Google Search.",
    tools=[google_search]
)
