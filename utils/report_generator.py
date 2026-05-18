import os
from datetime import datetime
from typing import Dict, Any

class ReportGenerator:
    """Generates reports in Markdown and optionally PDF format"""
    
    def __init__(self, output_dir: str = "reports"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    def generate_markdown(self, content: str, query: str) -> str:
        """Generate a markdown report"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"report_{timestamp}.md"
        filepath = os.path.join(self.output_dir, filename)
        
        # Add metadata header
        report = f"""---
Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
Query: {query}
---

{content}
"""
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(report)
        
        return filepath
    
    def aggregate_results(self, search_results: str, analysis: str, report: str) -> Dict[str, Any]:
        """Aggregate results from all agents"""
        return {
            "search_findings": search_results,
            "analysis": analysis,
            "final_report": report,
            "timestamp": datetime.now().isoformat()
        }
    
    def save_aggregated_results(self, results: Dict[str, Any], query: str) -> str:
        """Save aggregated results to a file"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"aggregated_{timestamp}.txt"
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(f"RESEARCH QUERY: {query}\n")
            f.write(f"TIMESTAMP: {results['timestamp']}\n")
            f.write("\n" + "="*80 + "\n")
            f.write("SEARCH FINDINGS:\n")
            f.write("="*80 + "\n")
            f.write(results['search_findings'])
            f.write("\n\n" + "="*80 + "\n")
            f.write("ANALYSIS:\n")
            f.write("="*80 + "\n")
            f.write(results['analysis'])
            f.write("\n\n" + "="*80 + "\n")
            f.write("FINAL REPORT:\n")
            f.write("="*80 + "\n")
            f.write(results['final_report'])
        
        return filepath
