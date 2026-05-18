# Multi-Agent AI Research System

A sophisticated multi-agent AI system built with Google's Agent Development Kit (ADK) that orchestrates specialized agents to conduct research, analyze findings, and generate professional reports.

## 🏗️ Architecture

```
User Query
    ↓
Orchestrator (Coordinator)
    ↓         ↓         ↓
Search      Analyst    Writer
Agent       Agent      Agent
(Google)    (Analyze)  (Format)
    ↓         ↓         ↓
Result Aggregator
    ↓
Final MD/PDF Report
```

## ✨ Features

- **Multi-Agent Orchestration**: Coordinated pipeline of specialized AI agents
- **Intelligent Research**: Web search with Google Search integration
- **Code Execution**: Run Python code for data analysis and computations
- **Calculator Tool**: Perform mathematical calculations
- **Deep Analysis**: Automated analysis and insight extraction
- **Professional Reports**: Auto-generated markdown reports with structured formatting
- **Result Aggregation**: Combines outputs from all agents
- **Async Pipeline**: Efficient async execution with event streaming
- **Session Management**: Maintains context across agent interactions
- **Web UI**: Beautiful chat interface for interacting with agents

## 🤖 Agent Roles

### 1. Search Agent (`agents/search_agent.py`)
- **Purpose**: Web research, calculations, and data analysis
- **Tools**: 
  - Google Search (web research)
  - Code Execution (Python code for data analysis)
  - Calculator (mathematical operations)
- **Output**: Research findings, calculations, and analysis results

### 2. Analyst Agent (`agents/analyst_agent.py`)
- **Purpose**: Analyze and summarize findings
- **Tools**: Advanced reasoning (Gemini 2.5 Flash)
- **Output**: Structured analysis with key insights

### 3. Writer Agent (`agents/writer_agent.py`)
- **Purpose**: Format professional reports
- **Tools**: Professional writing capabilities
- **Output**: Well-formatted markdown reports

### 4. Orchestrator Agent (`agents/orchestrator_agent.py`)
- **Purpose**: Master coordinator
- **Role**: Routes tasks and manages workflow
- **Output**: Coordinated multi-agent execution

## 📁 Project Structure

```
.
├── agents/
│   ├── search_agent.py        # Research specialist (Search + Code + Calculator)
│   ├── analyst_agent.py       # Analysis specialist
│   ├── writer_agent.py        # Report writing specialist
│   └── orchestrator_agent.py  # Master coordinator
├── tools/
│   ├── code_executor.py       # Python code execution tool
│   └── calculator.py          # Mathematical calculator tool
├── utils/
│   ├── report_generator.py    # Report generation utilities
│   └── pipeline.py           # Multi-agent pipeline orchestration
├── reports/                   # Generated reports (auto-created)
├── .adk/                     # ADK artifacts and cache
├── .env                      # Environment variables
├── config.py                 # Configuration loader
├── main.py                   # Multi-agent pipeline entry point
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

## 🚀 Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure API Key
Add your Google API key to `.env`:
```
GOOGLE_API_KEY=your_api_key_here
```

### 3. Run the System

#### Option A: Web UI (Recommended) 🌐

**Method 1: Using the agents directory (Multi-Agent Orchestrator)**
```bash
adk web agents
```

**Method 2: Using the research_system app**
```bash
adk web
```

**Method 3: Using the helper script (Windows)**
```bash
run_web.bat
```

Then open `http://localhost:8000` in your browser and chat with the agents!

**Important**: When running from the project root with `adk web`, make sure you're selecting the correct app. The system will scan all directories. Use `adk web agents` to specifically load the multi-agent orchestrator.

#### Option B: Interactive Terminal
```bash
python interactive.py
```

#### Option C: Single Run
```bash
python main.py
```

## 💡 How It Works

### Pipeline Flow:

1. **User Query** → System receives research question
2. **Search Agent** → Gathers information from the web using Google Search
3. **Analyst Agent** → Analyzes findings and extracts key insights
4. **Writer Agent** → Formats professional markdown report
5. **Report Generator** → Saves markdown and aggregated results
6. **Output** → Professional reports in `reports/` directory

### Example Query:
```python
user_query = "What are the latest developments in AI agents and multi-agent systems in 2026?"
```

### Output Files:
- `reports/report_YYYYMMDD_HHMMSS.md` - Final formatted report
- `reports/aggregated_YYYYMMDD_HHMMSS.txt` - Complete pipeline results

## 🛠️ Customization

### Modify Agent Behavior
Edit agent instructions in respective files:
- `agents/search_agent.py` - Change research approach
- `agents/analyst_agent.py` - Adjust analysis style
- `agents/writer_agent.py` - Customize report format

### Change Research Query
Edit `main.py`:
```python
user_query = "Your research question here"
```

### Add More Agents
1. Create new agent file in `agents/`
2. Define agent with specific instructions
3. Integrate into pipeline in `main.py`

## 📊 Example Output

```
🤖 MULTI-AGENT RESEARCH SYSTEM
================================================================================

📝 Query: What are the latest developments in AI agents?

🔍 Step 1: Search Agent - Gathering information...
[Search results with sources and facts]

📊 Step 2: Analyst Agent - Analyzing findings...
[Structured analysis with key insights]

✍️  Step 3: Writer Agent - Formatting final report...
[Professional markdown report]

💾 Step 4: Generating reports...
✅ Markdown report saved: reports/report_20260513_143022.md
✅ Aggregated results saved: reports/aggregated_20260513_143022.txt

✨ PIPELINE COMPLETE!
```

## 🔧 Dependencies

- **google-adk**: Google Agent Development Kit (includes code execution)
- **python-dotenv**: Environment variable management
- **reportlab**: PDF generation (optional)

All tools are built-in or custom - no additional API keys needed!

## 🎯 Use Cases

- **Research Reports**: Automated research on any topic with calculations
- **Market Analysis**: Gather data, perform calculations, analyze trends
- **Data Analysis**: Execute Python code for statistical analysis
- **Technical Research**: Research technologies with code examples
- **Scientific Research**: Web research + mathematical calculations
- **Financial Analysis**: Research + calculate metrics and ratios
- **Competitive Intelligence**: Research competitors with data analysis

## 🌟 Key Highlights for Portfolio

- ✅ Multi-agent orchestration (trending AI architecture)
- ✅ Multiple tool integration (Search + Code + Calculator)
- ✅ Production-ready pipeline with error handling
- ✅ Clean, modular code structure
- ✅ Custom tool development
- ✅ Code execution capabilities for data analysis
- ✅ Async/await patterns for scalability
- ✅ Professional report generation
- ✅ Web UI for easy interaction
- ✅ Session management and state handling
- ✅ Demonstrates AI/ML engineering skills

## 📝 Notes

- Reports are saved in the `reports/` directory (auto-created)
- Each run generates timestamped files
- Sessions are in-memory (reset on restart)
- Agents use Gemini 2.5 Flash model
- Pipeline is fully async for efficiency

## 🚀 Future Enhancements

- [ ] Add PDF generation capability
- [ ] Implement persistent session storage
- [ ] Add more specialized agents (Code, Data, etc.)
- [ ] Web UI for interactive queries
- [ ] Export to multiple formats (JSON, HTML)
- [ ] Agent performance metrics and logging
- [ ] Parallel agent execution for speed

---

**Built with Google ADK | Multi-Agent AI Systems | Production-Ready Architecture**
