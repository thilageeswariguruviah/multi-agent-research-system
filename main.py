import os
import asyncio
from dotenv import load_dotenv

from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.apps import App
from google.genai import types

from agents.search_agent import search_agent
from agents.analyst_agent import analyst_agent
from agents.writer_agent import writer_agent
from utils.report_generator import ReportGenerator
from utils.pipeline import MultiAgentPipeline

load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

async def run_multi_agent_pipeline(user_query: str):
    """
    Multi-Agent Research Pipeline:
    User Query → Search Agent → Analyst Agent → Writer Agent → Report
    """
    
    print("\n" + "="*80)
    print("🤖 MULTI-AGENT RESEARCH SYSTEM")
    print("="*80)
    print(f"\n📝 Query: {user_query}\n")
    
    # Initialize services
    session_service = InMemorySessionService()
    report_gen = ReportGenerator()
    pipeline = MultiAgentPipeline(session_service)
    
    # Step 1: Search Agent - Gather Information
    print("🔍 Step 1: Search Agent - Gathering information...")
    print("-" * 80)
    
    search_app = App(name="search_app", root_agent=search_agent)
    search_runner = Runner(app=search_app, session_service=session_service)
    
    await session_service.create_session(
        app_name="search_app",
        user_id="user1",
        session_id="search_session"
    )
    
    search_query = f"Research and gather detailed information about: {user_query}"
    search_content = types.Content(
        role="user",
        parts=[types.Part(text=search_query)]
    )
    
    search_events = search_runner.run(
        user_id="user1",
        session_id="search_session",
        new_message=search_content
    )
    
    search_results = pipeline.extract_text_from_events(search_events)
    print(search_results)
    print()
    
    # Step 2: Analyst Agent - Analyze Findings
    print("📊 Step 2: Analyst Agent - Analyzing findings...")
    print("-" * 80)
    
    analyst_app = App(name="analyst_app", root_agent=analyst_agent)
    analyst_runner = Runner(app=analyst_app, session_service=session_service)
    
    await session_service.create_session(
        app_name="analyst_app",
        user_id="user1",
        session_id="analyst_session"
    )
    
    analyst_query = f"""Analyze the following research findings and provide key insights:

Research Topic: {user_query}

Findings:
{search_results}

Provide a structured analysis with key points, insights, and patterns."""
    
    analyst_content = types.Content(
        role="user",
        parts=[types.Part(text=analyst_query)]
    )
    
    analyst_events = analyst_runner.run(
        user_id="user1",
        session_id="analyst_session",
        new_message=analyst_content
    )
    
    analysis_results = pipeline.extract_text_from_events(analyst_events)
    print(analysis_results)
    print()
    
    # Step 3: Writer Agent - Format Report
    print("✍️  Step 3: Writer Agent - Formatting final report...")
    print("-" * 80)
    
    writer_app = App(name="writer_app", root_agent=writer_agent)
    writer_runner = Runner(app=writer_app, session_service=session_service)
    
    await session_service.create_session(
        app_name="writer_app",
        user_id="user1",
        session_id="writer_session"
    )
    
    writer_query = f"""Create a professional research report based on the following:

Topic: {user_query}

Analysis:
{analysis_results}

Format this as a comprehensive markdown report with proper sections."""
    
    writer_content = types.Content(
        role="user",
        parts=[types.Part(text=writer_query)]
    )
    
    writer_events = writer_runner.run(
        user_id="user1",
        session_id="writer_session",
        new_message=writer_content
    )
    
    final_report = pipeline.extract_text_from_events(writer_events)
    print(final_report)
    print()
    
    # Step 4: Generate Reports
    print("💾 Step 4: Generating reports...")
    print("-" * 80)
    
    # Save markdown report
    md_path = report_gen.generate_markdown(final_report, user_query)
    print(f"✅ Markdown report saved: {md_path}")
    
    # Save aggregated results
    aggregated = report_gen.aggregate_results(search_results, analysis_results, final_report)
    agg_path = report_gen.save_aggregated_results(aggregated, user_query)
    print(f"✅ Aggregated results saved: {agg_path}")
    
    print("\n" + "="*80)
    print("✨ PIPELINE COMPLETE!")
    print("="*80 + "\n")

if __name__ == "__main__":
    # Example research query
    user_query = "What are the latest developments in AI agents and multi-agent systems in 2026?"
    
    asyncio.run(run_multi_agent_pipeline(user_query))
