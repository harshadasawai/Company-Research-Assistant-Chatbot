# 🔍 Company Research Assistant - AI-Powered Account Plan Generator

An intelligent multi-agent AI system that researches companies and generates comprehensive account plans using LangGraph, Google Gemini, and multiple data sources.

## 📺 Demo Video

[Demo video link will be added here]

---

## 🎯 Features

### Core Capabilities
- **Multi-Source Research**: Aggregates data from Tavily Search, Alpha Vantage, Wikipedia, and Google News
- **AI-Powered Analysis**: Uses Google Gemini 2.5 Flash for intelligent content generation  
- **User Personas**: Adapts responses based on user style (Efficient, Confused, Chatty, Deep-dive)
- **Interactive Chat**: Natural language conversation for follow-up questions
- **Section Editing**: Edit specific sections of the generated account plan
- **Live Research Updates**: Real-time progress tracking showing agentic behavior
- **Export Options**: Download as Text, Markdown, or PDF

### Account Plan Sections
1. Executive Summary
2. Company Overview
3. Financial Snapshot
4. Leadership
5. Products & Services
6. Recent News
7. SWOT Analysis
8. Opportunities for Engagement
9. Risks / Objections
10. Next Steps
11. Sources & Evidence

---

## 🏗️ Architecture

### Multi-Agent System Architecture

```
┌─────────────────────────────────────────────────────┐
│                    Streamlit UI                      │
│           (User Input & Interaction Layer)           │
└─────────────────────┬───────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────┐
│              Supervisor Agent                        │
│        (Orchestrates workflow & routing)             │
└─────────────────────┬───────────────────────────────┘
                      │
          ┌───────────┴───────────┐
          ▼                       ▼
┌──────────────────┐    ┌──────────────────┐
│  Research Agent  │    │ Synthesis Agent  │
│                  │    │                  │
│ • Tavily Search  │    │ • LLM Generation │
│ • Alpha Vantage  │    │ • Content Format │
│ • Wikipedia      │    │ • Section Edit   │
│ • Google News    │    │ • Chat Response  │
└──────────────────┘    └──────────────────┘
          │                       │
          └───────────┬───────────┘
                      ▼
┌─────────────────────────────────────────────────────┐
│              State Management                        │
│         (Shared state across agents)                 │
└─────────────────────────────────────────────────────┘
```

### Technology Stack

**Frontend:**
- Streamlit (Interactive UI)
- Custom CSS (Professional styling)

**AI & LLM:**
- Google Gemini 2.5 Flash (Content generation)
- LangGraph (Multi-agent orchestration)

**Data Sources:**
- Tavily API (Web search)
- Alpha Vantage API (Financial data)
- Wikipedia API (Company information)
- Google News (Recent developments)

**Backend:**
- Python 3.10+
- LangChain (Agent framework)

---

## 🚀 Setup Instructions

### Prerequisites
- Python 3.10 or higher
- Git
- API Keys (see below)

### 1. Clone Repository
```bash
git clone https://github.com/harshadasawai/Company-Research-Assistant-Chatbot.git
cd Company-Research-Assistant-Chatbot
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Get API Keys

You need three API keys:

#### **Google Gemini API** (Required)
1. Visit: https://makersuite.google.com/app/apikey
2. Create a new API key
3. Copy the key

#### **Tavily API** (Required)
1. Visit: https://tavily.com/
2. Sign up for a free account
3. Copy your API key from dashboard

#### **Alpha Vantage API** (Required)
1. Visit: https://www.alphavantage.co/support/#api-key
2. Get a free API key
3. Copy the key

### 5. Configure Environment Variables

Create a `.env` file in the project root:

```bash
# Copy example file
cp .env.example .env
```

Edit `.env` and add your API keys:

```env
GEMINI_API_KEY=your_gemini_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
ALPHA_VANTAGE_API_KEY=your_alpha_vantage_api_key_here
```

### 6. Run the Application

```bash
streamlit run app_simple.py
```

The application will open in your browser at `http://localhost:8501`

---

## 💡 Usage Guide

### Basic Workflow

1. **Enter Company Name** (Required)
   - Example: Microsoft, Tesla, Zomato, Infosys

2. **Select User Persona** (Optional)
   - **Efficient user**: Short, concise responses
   - **Confused user**: Clear answers with clarifying questions
   - **Chatty user**: Detailed, conversational responses
   - **Deep-dive user**: Comprehensive, in-depth analysis

3. **Add Focus Areas** (Optional)
   - Example: "Financials, SWOT, leadership, tech stack"

4. **Click "Start Research"**
   - Watch live research updates showing agentic behavior
   - AI gathers data from multiple sources
   - Detects and resolves data conflicts

5. **Review Generated Account Plan**
   - 11 comprehensive sections
   - Each section is expandable

6. **Interactive Chat**
   - Ask follow-up questions
   - Use quick action buttons (CEO Details, Financials, Products, Risks)
   - Click "Dig Deeper" for comprehensive analysis

7. **Edit Sections** (Optional)
   - Click "Edit this section" on any section
   - Provide editing instructions
   - AI regenerates only that section

8. **Export**
   - Download as Text or Markdown
   - Share or present the account plan

---

## 🎨 Design Decisions

### 1. **Multi-Agent Architecture**
- **Why**: Separation of concerns - Research agents focus on data collection, Synthesis agents on content generation
- **Benefit**: Scalable, maintainable, and allows parallel processing

### 2. **User Personas**
- **Why**: Different users have different needs (sales reps want quick summaries, analysts want deep dives)
- **Benefit**: Personalized experience, better user satisfaction

### 3. **Live Research Updates**
- **Why**: Demonstrates agentic behavior and builds user trust
- **Benefit**: Users see the AI "thinking" and working, not just a black box

### 4. **Section-by-Section Editing**
- **Why**: Users rarely need to regenerate the entire plan
- **Benefit**: Saves time, API costs, and provides granular control

### 5. **Multiple Data Sources**
- **Why**: Single sources can be incomplete or biased
- **Benefit**: More comprehensive, accurate, and reliable information

### 6. **Conflict Detection**
- **Why**: Different sources may provide conflicting data (e.g., revenue numbers)
- **Benefit**: Transparent handling of data discrepancies

### 7. **Streamlit UI**
- **Why**: Fast prototyping, built-in components, Python-native
- **Benefit**: Professional UI without complex frontend framework

---

## 🧠 Agentic Workflow

The system demonstrates true agentic behavior through:

### 1. **Autonomous Decision Making**
- Supervisor agent routes tasks to appropriate specialized agents
- Research agent decides which sources to query based on company type
- Synthesis agent determines content structure based on available data

### 2. **Goal-Oriented Behavior**
- Primary goal: Generate comprehensive, accurate account plan
- Sub-goals: Gather data, resolve conflicts, format content

### 3. **Dynamic Planning**
- Adjusts research strategy based on data availability
- Handles missing data gracefully
- Adapts content depth based on user persona

### 4. **Reflection & Self-Correction**
- Detects data conflicts and resolves them
- Validates financial data formats
- Ensures all required sections are complete

### 5. **Tool Usage**
- Strategically uses multiple APIs and data sources
- Selects appropriate tools for specific information needs

---

## 📁 Project Structure

```
Company-Research-Assistant-Chatbot/
│
├── app_simple.py              # Main Streamlit application
├── workflow.py                # LangGraph workflow definition
├── prompts.py                 # LLM prompt templates
├── research_utils.py          # Research helper functions
├── requirements.txt           # Python dependencies
├── .env                       # API keys (not in repo)
├── .env.example              # Example environment file
├── .gitignore                # Git ignore rules
│
├── agents/                    # Agent implementations
│   ├── __init__.py
│   ├── supervisor.py         # Supervisor agent
│   ├── research.py           # Research agent
│   └── synthesis.py          # Synthesis agent
│
├── utils/                     # Utility modules
│   ├── __init__.py
│   └── state.py              # State management
│
└── README.md                  # This file
```

---

## 🧪 Testing

### Manual Testing
```bash
# Test basic functionality
streamlit run app_simple.py
```

Test cases to verify:
1. ✅ Company research completes successfully
2. ✅ All 11 sections are generated
3. ✅ Chat responses work for all personas
4. ✅ Section editing updates correctly
5. ✅ Export downloads work
6. ✅ Live updates display during research

---

## 🔧 Troubleshooting

### Common Issues

**Issue**: `ModuleNotFoundError: No module named 'streamlit'`
- **Solution**: Install dependencies: `pip install -r requirements.txt`

**Issue**: `404 models/gemini-x.x-xxx is not found`
- **Solution**: Model names change. Current working model: `gemini-2.5-flash`

**Issue**: `GEMINI_API_KEY not found`
- **Solution**: Create `.env` file with your API keys

**Issue**: Financial data shows "N/A"
- **Solution**: Alpha Vantage may not have data for all companies (especially private ones)

**Issue**: Chat not responding
- **Solution**: Check API keys are valid and have quota remaining

---

## 📊 Performance Considerations

- **Average research time**: 15-30 seconds per company
- **API calls per research**: 4-6 calls
- **Token usage**: ~5,000-10,000 tokens per account plan
- **Cost estimate**: $0.02-0.05 per account plan (using Gemini 2.5 Flash)

---

## 🚀 Future Enhancements

- [ ] PDF export with custom branding
- [ ] Multi-company comparison reports
- [ ] Integration with CRM systems (Salesforce, HubSpot)
- [ ] Historical data tracking and trend analysis
- [ ] Competitive intelligence module
- [ ] Email summary notifications
- [ ] API endpoint for programmatic access

---

## 📝 License

This project is for educational purposes as part of an AI agent assignment.

---

## 👤 Author

**Harshada Sawai**
- GitHub: [@harshadasawai](https://github.com/harshadasawai)
- Repository: [Company-Research-Assistant-Chatbot](https://github.com/harshadasawai/Company-Research-Assistant-Chatbot)

---

## 🙏 Acknowledgments

- Google Gemini API for powerful LLM capabilities
- Tavily for comprehensive web search
- Alpha Vantage for financial data
- LangChain & LangGraph for agent orchestration framework
- Streamlit for rapid UI development

---

## 📞 Support

For issues or questions:
1. Check the [Troubleshooting](#-troubleshooting) section
2. Review API documentation
3. Open an issue on GitHub

---

**Built with ❤️ using AI Agents**
