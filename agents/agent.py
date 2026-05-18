"""
Multi-Agent Research System - Root Agent
This is the entry point for the ADK web interface
"""
import os
from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.tools import google_search

# Load environment variables
load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

# Root agent for the multi-agent system
root_agent = Agent(
    name="research_orchestrator",
    model="gemini-2.5-flash",
    instruction="""You are a powerful multi-agent research orchestrator with web search capabilities.

Your capabilities:
- Use google_search to find current information, news, facts, and data
- Analyze and synthesize information from multiple sources
- Provide comprehensive, well-structured research reports
- Break down complex queries into searchable topics
- Perform calculations and data analysis

When handling research requests:
1. Understand the user's query thoroughly
2. Search for relevant, up-to-date information
3. Analyze and synthesize the findings
4. Present results in a clear, structured format with sources
5. Provide actionable insights and conclusions

Always be accurate, thorough, and cite your sources.""",
    description="Multi-agent research orchestrator with Google Search and analysis capabilities",
    tools=[google_search]
)
