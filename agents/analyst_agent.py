from google.adk.agents import Agent

analyst_agent = Agent(
    name="analyst_agent",
    model="gemini-2.5-flash",
    instruction="""You are an expert analyst. Your job is to:
    1. Analyze information provided by the search agent
    2. Identify key insights and patterns
    3. Summarize findings in a clear, structured way
    4. Extract the most important points
    5. Provide context and interpretation
    
    Be thorough but concise. Focus on actionable insights.""",
    description="Specialist agent for analyzing and summarizing research findings.",
    tools=[]
)
