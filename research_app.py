"""
Standalone Research System App for ADK Web UI - Simplified with Google Search only
"""
import os
from dotenv import load_dotenv
from google.adk.apps import App
from google.adk.agents import Agent
from google.adk.tools import google_search

# Load environment variables
load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

# Create the research agent with Google Search
root_agent = Agent(
    name="research_agent",
    model="gemini-2.5-flash",
    instruction="""You are a powerful research assistant with web search capabilities.

Use google_search to find current information, news, facts, and data from the internet.

When a user asks a question:
- Search for relevant, up-to-date information
- Provide comprehensive answers with sources
- Be clear, accurate, and well-structured in your responses
- If calculations are needed, perform them directly in your response

Always provide helpful, accurate information based on your search results.""",
    description="Research assistant with Google Search",
    tools=[google_search]
)

# Create the app
app = App(
    name="research_system",
    root_agent=root_agent,
    description="AI Research System with Google Search"
)
