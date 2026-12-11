# **AI Agent – Beginner Explanation (Your Project Example)**

## **1. What is an AI Agent?**

**An AI Agent is a system that uses an LLM to understand a task, decide what action to take, use tools, and work toward completing the task.**

Hindi: AI Agent ek smart system hai jo task samajhta hai, decide karta hai kya karna hai, tools use karta hai aur task complete karta hai.

## **2. Why do we use AI Agents?**

- To automate tasks.
- To make decisions based on user instructions.
- To use external tools like search APIs and web scrapers.
- To perform multiple steps without requiring the user to guide every step.

Hindi: Agent manual kaam automate karta hai aur multiple steps khud handle kar sakta hai.

## **3. Your Multi-Agent AI Research System example**

Suppose the user enters:

**"Research the latest AI Agent trends and generate a report."**

**User**

Research latest AI Agent trends

**1. Search Agent**

Searches the web using Tavily

Web par information search karta hai

**2. Reader Agent**

Reads webpages using requests + BeautifulSoup

Webpages se useful content nikalta hai

**3. Writer Chain**

LLM creates a research report

Collected data se report banata hai

**4. Critic Chain**

LLM reviews the report for quality

Report ko check aur evaluate karta hai

**Final Report**

Research result is returned to the user

Final report user ko milti hai

## **4. Simple real-world understanding**

Without an agent:

You search Google, open websites, read content, write a report, and check it yourself.

Hindi: Saara kaam manually khud karna padta hai.

With your AI research system:

You give one research topic, and the system performs the different steps using agents, tools, and LLM chains.

Hindi: Ek topic do aur system multiple steps automatically perform karta hai.

## **5. Interview-ready answer**

**What is an AI Agent and why do we use it?**

"An AI Agent is an LLM-powered system that can understand a task, make decisions, and use tools to complete the task. We use agents to automate multi-step workflows. For example, in my Multi-Agent AI Research System, the Search Agent collects web information, the Reader Agent extracts webpage content, and the Writer and Critic chains generate and review the final report."

Hindi: AI Agent task samajhkar tools use karta hai aur kaam complete karne ke liye multiple steps perform karta hai.

**Important for your project:** Search and Reader are agents; Writer and Critic are currently LLM chains, not autonomous agents. Together, they form your multi-step AI research workflow.


### **Steps to Create an AI Agent**

1\. **Define the task** – Decide what the agent should do.\


Hindi: Agent ka kaam decide karo.

2\. **Initialize LLM** – Connect an AI model like Groq.\


Hindi: AI model connect karo.

3\. **Create Tools** – Define functions the agent can use.\


Hindi: Agent ke liye tools banao.

4\. **Create Prompt** – Give instructions to the agent.\


Hindi: Agent ko instructions do.

5\. **Create Agent** – Combine the LLM, tools, and instructions.\


Hindi: LLM, tools aur instructions ko combine karo.

6\. **Execute Agent** – Give input and let it perform the task.\


Hindi: Input do aur agent run karo.

7\. **Get Result** – Receive the final output.\


Hindi: Final result lo.

### **Example: Weather AI Agent**

**Task:** User asks, "What is the weather in Pune?"

1\. **Define Task:** Agent's job is to provide weather information.\


Hindi: Weather batana hai.

2\. **Initialize LLM:** Connect Groq or another LLM.\


Hindi: AI model connect karo.

3\. **Create Tool:** Create a Python function to fetch weather using a Weather API.\


Hindi: Weather API se data lane wala function banao.

4\. **Create Prompt:** Tell the agent to use the weather tool when asked about weather.\


Hindi: Agent ko instructions do ki weather ke liye tool use kare.

5\. **Create Agent:** Connect the LLM, tool, and prompt.\


Hindi: Sabko combine karke agent banao.

6\. **Execute Agent:** User asks, "Weather in Pune?"\


Hindi: User question deta hai.

7\. **Get Result:** Agent calls the tool and returns the weather information.\


Hindi: Tool data lata hai aur agent answer deta hai.

**Flow:**

**User Question**

**LLM understands**

**Agent selects Weather Tool**

**Weather API returns data**

**LLM generates answer**

Final Weather Response

### **Common Ways to Create AI Agents (Real-World)**

1\. **From Scratch (Custom Agent Loop)** – Build the agent manually using LLM + tools + Python logic.\
**Why:** Full control over agent behaviour.\
*Hindi:* Agent ka pura logic khud likhna.

2\. **LangChain&#x20;**`create_agent()` – Create agents using LangChain's built-in agent framework.\
**Why:** Easy tool integration and less boilerplate code.\
*Hindi:* Kam code mein agent banana aur tools connect karna.

3\. **LangGraph** – Build agents using nodes, edges, and workflows.\
**Why:** Manage complex workflows, memory, loops, and human approval.\
*Hindi:* Complex agents ka flow control karna.

4\. **Multi-Agent System** – Create multiple specialized agents that work together.\
**Why:** Divide large tasks into smaller responsibilities.\
*Hindi:* Bade task ko alag-alag agents mein divide karna.

5\. **AI Agent Frameworks (e.g. CrewAI, AutoGen)** – Build teams of agents with assigned roles and tasks.\
**Why:** Coordinate multiple agents with less manual orchestration.\
*Hindi:* Multiple agents ki team banana aur unka kaam manage karna.

**Real-world usage:**

- Customer support automation
- AI research and report generation
- Data analysis
- Coding assistants
- Business process automation

**For your project:** You're using a multi-step research workflow with LangChain agents and chains. LangGraph can be useful later if you need more control over the workflow.

Yes, exactly! **The type and number of agents depend on the task and its complexity.**

\- **Simple task:** One agent may be enough.\
Hindi: Simple kaam ke liye ek agent.

\- **Complex task:** Multiple specialized agents may be needed.\
Hindi: Bade kaam ke liye multiple agents.

\- **Tool requirement:** Add tools depending on what the agent needs to do.\
Hindi: Kaam ke hisaab se tools add karo.

\- **Framework selection:** Choose LangChain, LangGraph, or another framework based on workflow complexity.\
Hindi: Requirement ke hisaab se framework choose karo.

**Example: Your Research Project**

- Search Agent → Finds information.
- Reader Agent → Reads webpages.
- Writer Chain → Creates report.
- Critic Chain → Reviews report.

**Remember:** First understand the task, then decide the agents, tools, and workflow.

# **Which Type of Agent Is Used for Which Task?**

Different tasks need different agent designs. Here are common real-world scenarios:

| Agent type                  | Real-world task                   | Why choose it?                                                   |
| --------------------------- | --------------------------------- | ---------------------------------------------------------------- |
| **Single Agent**            | Customer support chatbot          | One agent can handle simple questions and answers.               |
| **Tool-Calling Agent**      | Weather or news assistant         | It can call APIs to get real-time information.                   |
| **ReAct Agent**             | Web research assistant            | It can think, take an action, observe results, and repeat.       |
| **RAG Agent**               | Company document chatbot          | It retrieves relevant information from company documents.        |
| **Multi-Agent System**      | AI research and report generation | Different agents handle search, reading, writing, and reviewing. |
| **Planning Agent**          | Travel planning assistant         | It breaks a large task into smaller steps.                       |
| **Conversational Agent**    | Personal AI assistant             | It handles ongoing conversations and context.                    |
| **Human-in-the-Loop Agent** | Banking payment approval          | It requests human approval before sensitive actions.             |
| **Coding Agent**            | Software development assistant    | It can write, test, and debug code using tools.                  |
| **Autonomous Agent**        | Automated monitoring system       | It can perform predefined tasks with less human intervention.    |

## **How to choose an agent?**

1. Simple question-answering → Single Agent.
2. Need external API or functions → Tool-Calling Agent.
3. Need repeated tool usage → ReAct Agent.
4. Need answers from documents → RAG Agent.
5. Need multiple responsibilities → Multi-Agent System.
6. Need task planning → Planning Agent.
7. Need human approval → Human-in-the-Loop Agent.

**Important:** These are common agent patterns, not completely separate categories. One agent can combine multiple patterns.

**Your project example:** Your AI Research System uses a Multi-Agent approach because research requires multiple responsibilities: searching, reading, writing, and reviewing.

### **Difference between&#x20;**`create_react_agent`**&#x20;and&#x20;**`create_agent`

| `create_react_agent`                          | `create_agent`                                                         |
| --------------------------------------------- | ---------------------------------------------------------------------- |
| Older LangChain agent creation API.           | Newer LangChain agent creation API.                                    |
| Explicitly creates a ReAct-style agent.       | Creates an agent using the newer unified API.                          |
| Uses the Thought → Action → Observation loop. | Supports tool calling and agent reasoning through the newer framework. |

**Interview-ready answer:**

"`create_react_agent` is an older API specifically for creating ReAct agents, whereas `create_agent` is the newer unified LangChain API for building tool-using agents."

**Hindi:**

- `create_react_agent`: ReAct pattern wala agent banata hai.
- `create_agent`: New API se tool-using agent banata hai.

**Note:** In newer LangChain versions, prefer `create_agent` for new projects.