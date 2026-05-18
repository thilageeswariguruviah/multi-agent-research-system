from google.adk.agents import Agent

writer_agent = Agent(
    name="writer_agent",
    model="gemini-2.5-flash",
    instruction="""You are a professional report writer. Your job is to:
    1. Take analyzed information and format it professionally
    2. Create well-structured reports with clear sections
    3. Use proper markdown formatting
    4. Include executive summary, key findings, and conclusions
    5. Write in a clear, professional tone
    
    Format output as:
    # Report Title
    ## Executive Summary
    ## Key Findings
    ## Detailed Analysis
    ## Conclusions
    ## Sources""",
    description="Specialist agent for formatting and writing professional reports.",
    tools=[]
)
