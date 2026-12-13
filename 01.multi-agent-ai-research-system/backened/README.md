# Multi-Agent AI Research System – Backend

A Python-based multi-agent AI research system built using FastAPI and LangChain. It automates the research process by searching the web, extracting webpage content, generating structured research reports, and evaluating them using an AI critic.

## 🚀 Features

- **Web Search Agent:** Searches the web for recent and relevant information using Tavily.
- **Reader Agent:** Extracts useful information from webpages using Requests and BeautifulSoup.
- **Writer Chain:** Generates professional research reports using an LLM.
- **Critic Chain:** Evaluates the generated report and provides scores, strengths, and improvement suggestions.
- **Sequential Research Workflow:** Connects all four stages into one pipeline.
- **Server-Sent Events (SSE):** Streams agent progress updates to the frontend.
- **FastAPI Integration:** Provides an API endpoint for starting research.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | API development |
| LangChain | Agent and LLM orchestration |
| Groq | LLM inference |
| Tavily | Web search |
| Requests | Webpage requests |
| BeautifulSoup | HTML content extraction |
| Pydantic | Request validation |
| uv | Python dependency and environment management |
| SSE | Real-time progress streaming |

## 📁 Folder Structure

```text
backened/
│
├── app/
│   ├── main.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   └── llm.py
│   │
│   ├── tools/
│   │   ├── web_search.py
│   │   └── web_scraper.py
│   │
│   ├── agents/
│   │   ├── search_agent.py
│   │   ├── reader_agent.py
│   │   ├── writer_agent.py
│   │   └── critic_agent.py
│   │
│   ├── workflows/
│   │   └── research_pipeline.py
│   │
│   ├── api/
│   │   └── routes/
│   │       └── research.py
│   │
│   └── schemas/
│       └── research.py
│
├── .env
├── pyproject.toml
├── uv.lock
└── README.md
```

## 🤖 AI Agents and Components

### 1. Search Agent

- Uses the Tavily Search Tool.
- Searches for recent and relevant information.
- Collects source titles, URLs, and snippets.
- Returns search results for the Reader Agent.

### 2. Reader Agent

- Uses the Web Scraper Tool.
- Identifies relevant URLs from search results.
- Extracts webpage content.
- Provides detailed research information.

### 3. Writer Chain

- Receives the research topic and collected research data.
- Uses the Groq LLM to generate a structured report.
- Organizes information into sections such as:
  - Introduction
  - Key Developments
  - Current Trends
  - Challenges and Limitations
  - Future Outlook
  - Conclusion
  - Sources

### 4. Critic Chain

- Reviews the generated research report.
- Evaluates report quality.
- Identifies strengths and areas for improvement.
- Provides a score and final verdict.

**Note:** Writer and Critic are LangChain runnable chains, while Search and Reader use LangChain agents.

## ⚙️ Installation and Setup

### 1. Navigate to Backend

```bash
cd backened
```

### 2. Create Virtual Environment

```bash
uv venv
```

### 3. Activate Virtual Environment (Windows PowerShell)

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

If dependencies are already defined in `pyproject.toml`:

```bash
uv sync
```

### 5. Configure Environment Variables

Create a `.env` file in the backend root directory:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Get your API keys:

- Groq: https://console.groq.com/keys
- Tavily: https://app.tavily.com/

Never commit your `.env` file to GitHub.

## ▶️ Run the Backend

```bash
uv run uvicorn app.main:app --reload
```

Backend URL:

```text
http://localhost:8000
```

API documentation:

```text
http://localhost:8000/docs
```

## 🔄 Research Pipeline Workflow

```text
User Research Topic
        |
        v
    Search Agent
        |
        v
    Tavily Search
        |
        v
    Reader Agent
        |
        v
    Web Scraper
        |
        v
    Research Data
        |
        v
    Writer Chain
        |
        v
   Research Report
        |
        v
    Critic Chain
        |
        v
   Critic Feedback
        |
        v
   Final Response
```

## 🔌 API Endpoint

### Start Research

**Endpoint:**

```http
POST /api/research/stream
```

**Request Body:**

```json
{
  "topic": "Latest developments in Generative AI"
}
```

**Response:** Server-Sent Events (SSE).

Example events:

```json
{
  "type": "status",
  "agent": "search",
  "status": "running"
}
```

```json
{
  "type": "status",
  "agent": "search",
  "status": "completed"
}
```

```json
{
  "type": "report",
  "report": "Generated research report...",
  "feedback": "Critic evaluation..."
}
```

```json
{
  "type": "done"
}
```

## 🧠 How the System Works

1. The user submits a research topic.
2. FastAPI receives the request.
3. The Search Agent uses Tavily to find relevant webpages.
4. The Reader Agent scrapes selected webpages.
5. The Writer Chain generates a structured research report.
6. The Critic Chain evaluates the report.
7. FastAPI streams progress and final results using SSE.
8. The frontend displays the report and critic feedback.

---

**Note:** This project uses synchronous search, scraping, and LangChain operations inside a background thread to support asynchronous SSE streaming.





quantum computing breakthroughs in 2025