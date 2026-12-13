# GENAI_projects
GEN AI projects 
venv             => Python virtual environment

.env             => Backend API keys

requirements.txt => Python dependencies, uv pip install -r requirements.txt

create venv      => uv venv

activate venv    => .venv\Scripts\activate

Tavily           => search agent

chatgroq         => LLM model

os               => The os module is used to interact with the operating system and access environment variables like API keys
use              => Read API keys from .env environment variables. 
example          =>api_key = os.getenv("API_KEY")

requests         => Requests is a Python library used to send HTTP requests and fetch data from APIs or websites.
use              => Send a GET request to a website.
example          =>response = requests.get("https://example.com")

docstring        => A docstring is a description written inside triple quotes to explain the purpose of a function, class, or module.
use              => Explain what the function does.
example          =>def add(a, b):
                   """Add two numbers and return the result."""
                return a + b


BeautifulSoup    => BeautifulSoup is a Python library used to parse HTML and extract specific information like text, links, and headings from webpages.
use              => Extract the webpage title from HTML.
example          =>from bs4 import BeautifulSoup

Remember:
- os            → Operating system and environment variables.
- requests      → Fetch data.
- docstring     → Explain code.
- BeautifulSoup → Extract data from HTML.


---------------------"Folder purpose"---------------------------
backened/app/
core/config.py   => Configuration
Purpose:          Load API keys and environment variables from .env.

core/llm.py      => LLM setup
Purpose:          Create the LLM once and reuse it in all agents and chains.

tools/web_search.py => Tool 1
Purpose: Search the web using Tavily and return titles, URLs, and snippets.
         Fetching real time data.

tools/scrape_url.py => Tool 2
Purpose             : Extract readable webpage text from a URL.
                      Extract data from url.

agents/search_agent.py =>
Purpose                : Create an AI agent that decides when to use the web search tool.

agents/reader_agent.py => 
Purpose                : Create an AI agent that selects and scrapes relevant research URLs.

agents/writer_agent.py =>
Purpose                : Convert search results and scraped content into a structured research report.

agents/critic_agent.py =>
Purpose                : Review the report and provide a quality score, strengths, and improvements.

workflows/research_pipeline.py => 
Purpose                         : Coordinate all agents and chains in the correct order.

backened/app/schemas/research.py =>
Purpose                           : API request aur response ka expected data format define karna.

backened/app/services/research_service.py=>
Purpose: Research pipeline ko call karke report return karna.
Note: run_research() ko apne existing pipeline function ke naam se replace karna.

backened/app/api/routes/research.py =>
Purpose: React se aane wale research topic ko receive karna aur final report return karna.

backened/app/main.py =>
Purpose: FastAPI application start karna, frontend access allow karna aur routes register karna.

- Frontend: React + Vite + Tailwind CSS + Axios
- Backend: Python + FastAPI + LangChain
- Agents / workflow: Search → Reader → Writer → Critic
- Communication: React sends a request to FastAPI, and FastAPI returns the research report.

Main UI sections:
1. Research topic input
2. Start Research button
3. Agent workflow progress
4. Generated research report
5. Research history





why not use load env in agents, why take tools in []