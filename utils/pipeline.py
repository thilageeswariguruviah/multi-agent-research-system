from typing import Dict, Any
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

class MultiAgentPipeline:
    """Orchestrates the multi-agent research pipeline"""
    
    def __init__(self, session_service: InMemorySessionService):
        self.session_service = session_service
    
    async def run_agent(self, runner: Runner, user_id: str, session_id: str, 
                       query: str, agent_name: str) -> str:
        """Run a single agent and return its response"""
        content = types.Content(
            role="user",
            parts=[types.Part(text=query)]
        )
        
        events = runner.run(
            user_id=user_id,
            session_id=session_id,
            new_message=content
        )
        
        response_text = ""
        for event in events:
            if hasattr(event, "content") and event.content:
                if hasattr(event.content, "parts") and event.content.parts:
                    for part in event.content.parts:
                        if hasattr(part, "text"):
                            response_text += part.text
        
        return response_text
    
    def extract_text_from_events(self, events) -> str:
        """Extract text from event stream"""
        response_text = ""
        for event in events:
            if hasattr(event, "content") and event.content:
                if hasattr(event.content, "parts") and event.content.parts:
                    for part in event.content.parts:
                        if hasattr(part, "text"):
                            response_text += part.text
        return response_text
