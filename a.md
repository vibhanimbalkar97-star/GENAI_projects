# **Complete React Frontend – Multi-Agent AI Research System**

We'll build your frontend using **React + Vite + Tailwind CSS + Axios + SSE streaming**.

The UI will allow users to:

- Enter a research topic.
- Start the research pipeline.
- View live Search, Reader, Writer, and Critic progress.
- See the final report.
- Handle loading and error states.

**Important:** Since your research request needs a POST body containing the topic, we'll use `fetch()` with SSE stream reading instead of `EventSource`, which natively supports GET requests only.

## **1. Frontend folder structure**

```
frontend/
├── public/
├── src/
│   ├── components/
│   │   ├── Navbar.jsx
│   │   ├── ResearchForm.jsx
│   │   ├── AgentProgress.jsx
│   │   └── ReportView.jsx
│   │
│   ├── pages/
│   │   └── Home.jsx
│   │
│   ├── services/
│   │   └── researchApi.js
│   │
│   ├── App.jsx
│   ├── main.jsx
│   └── index.css
│
├── .env
├── package.json
└── vite.config.js
```

## **2.&#x20;**`components/Navbar.jsx`

Purpose: Displays the app logo, title, and project description.

```

export default function Navbar() {
  return (
    <nav className="border-b border-slate-800 bg-slate-950">
      <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-4">
        <div className="flex items-center gap-3">
          <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-blue-600 text-xl">
            ✦
          </div>

          <div>
            <h1 className="text-lg font-bold text-white">
              ResearchAI
            </h1>
            <p className="text-xs text-slate-400">
              Multi-Agent Research Assistant
            </p>
          </div>
        </div>

        <span className="rounded-full border border-blue-500/30 bg-blue-500/10 px-3 py-1 text-xs text-blue-400">
          AI Powered
        </span>
      </div>
    </nav>
  );
}

```

## **3.&#x20;**`components/ResearchForm.jsx`

Purpose: Takes the research topic from the user and triggers research.

```

export default function ResearchForm({
  topic,
  setTopic,
  onSubmit,
  loading,
}) {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <h2 className="text-xl font-semibold text-white">
        Start New Research
      </h2>

      <p className="mt-2 text-sm text-slate-400">
        Enter a topic and let AI agents research it for you.
      </p>

      <textarea
        value={topic}
        onChange={(e) => setTopic(e.target.value)}
        placeholder="Example: Latest trends in Generative AI..."
        rows={4}
        disabled={loading}
        className="mt-5 w-full resize-none rounded-xl border border-slate-700 bg-slate-950 p-4 text-white outline-none placeholder:text-slate-500 focus:border-blue-500"
      />

      <button
        onClick={onSubmit}
        disabled={loading || !topic.trim()}
        className="mt-4 flex w-full items-center justify-center gap-2 rounded-xl bg-blue-600 px-5 py-3 font-medium text-white transition hover:bg-blue-700 disabled:cursor-not-allowed disabled:opacity-50"
      >
        {loading ? (
          <>
            <span className="animate-spin">⟳</span>
            Researching...
          </>
        ) : (
          <>
            ✦ Start Research
          </>
        )}
      </button>
    </section>
  );
}

```

## **4.&#x20;**`components/AgentProgress.jsx`

Purpose: Displays the live status of each research stage received through SSE.

```

const agents = [
  {
    id: "search",
    name: "Search Agent",
    description: "Searching the web for relevant information",
    icon: "🔍",
  },
  {
    id: "reader",
    name: "Reader Agent",
    description: "Extracting useful content from webpages",
    icon: "📖",
  },
  {
    id: "writer",
    name: "Writer",
    description: "Generating the research report",
    icon: "✍️",
  },
  {
    id: "critic",
    name: "Critic",
    description: "Reviewing report quality",
    icon: "🧠",
  },
];

export default function AgentProgress({ statuses }) {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <h2 className="text-xl font-semibold text-white">
        Research Workflow
      </h2>

      <p className="mt-2 text-sm text-slate-400">
        Live progress of your AI research agents
      </p>

      <div className="mt-6 space-y-4">
        {agents.map((agent) => {
          const status = statuses[agent.id] || "pending";

          return (
            <div
              key={agent.id}
              className="flex items-center gap-4 rounded-xl border border-slate-800 bg-slate-950 p-4"
            >
              <div className="flex h-11 w-11 items-center justify-center rounded-lg bg-slate-800 text-xl">
                {agent.icon}
              </div>

              <div className="flex-1">
                <h3 className="font-medium text-white">
                  {agent.name}
                </h3>

                <p className="mt-1 text-xs text-slate-400">
                  {agent.description}
                </p>
              </div>

              <span
                className={`rounded-full px-3 py-1 text-xs ${
                  status === "completed"
                    ? "bg-green-500/10 text-green-400"
                    : status === "running"
                    ? "bg-blue-500/10 text-blue-400"
                    : status === "error"
                    ? "bg-red-500/10 text-red-400"
                    : "bg-slate-800 text-slate-400"
                }`}
              >
                {status}
              </span>
            </div>
          );
        })}
      </div>
    </section>
  );
}

```

## **5.&#x20;**`components/ReportView.jsx`

Purpose: Displays the final research report received from FastAPI.

```

export default function ReportView({ report }) {
  if (!report) {
    return (
      <section className="flex min-h-60 items-center justify-center rounded-2xl border border-dashed border-slate-700 bg-slate-900 p-6 text-center">
        <div>
          <div className="text-4xl">📄</div>

          <h2 className="mt-4 font-semibold text-white">
            Your Research Report
          </h2>

          <p className="mt-2 text-sm text-slate-400">
            Your generated report will appear here.
          </p>
        </div>
      </section>
    );
  }

  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <div className="flex items-center justify-between">
        <h2 className="text-xl font-semibold text-white">
          Research Report
        </h2>

        <span className="rounded-full bg-green-500/10 px-3 py-1 text-xs text-green-400">
          Completed
        </span>
      </div>

      <article className="mt-6 whitespace-pre-wrap break-words leading-7 text-slate-300">
        {report}
      </article>
    </section>
  );
}

```

## **6.&#x20;**`services/researchApi.js`

Purpose: Sends the topic to FastAPI and reads SSE events as they arrive.

```

const API_URL = import.meta.env.VITE_API_URL;

export async function startResearch(topic, onEvent) {
  const response = await fetch(`${API_URL}/api/research/stream`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Accept: "text/event-stream",
    },
    body: JSON.stringify({ topic }),
  });

  if (!response.ok) {
    throw new Error(`Research failed: ${response.status}`);
  }

  if (!response.body) {
    throw new Error("Streaming response is not supported.");
  }

  const reader = response.body.getReader();
  const decoder = new TextDecoder();

  let buffer = "";

  try {
    while (true) {
      const { value, done } = await reader.read();

      if (done) break;

      buffer += decoder.decode(value, { stream: true });

      const events = buffer.split("\n\n");
      buffer = events.pop() || "";

      for (const eventText of events) {
        const dataLine = eventText
          .split("\n")
          .find((line) => line.startsWith("data:"));

        if (!dataLine) continue;

        const jsonData = dataLine.slice(5).trim();

        const event = JSON.parse(jsonData);

        onEvent(event);

        if (event.type === "done" || event.type === "error") {
          return;
        }
      }
    }

    buffer += decoder.decode();

    if (buffer.trim()) {
      const dataLine = buffer
        .split("\n")
        .find((line) => line.startsWith("data:"));

      if (dataLine) {
        onEvent(JSON.parse(dataLine.slice(5).trim()));
      }
    }
  } finally {
    reader.releaseLock();
  }
}

```

## **7.&#x20;**`pages/Home.jsx`

Purpose: Manages UI state, starts research, receives progress, and combines all components.

```

import { useState } from "react";

import Navbar from "../components/Navbar";
import ResearchForm from "../components/ResearchForm";
import AgentProgress from "../components/AgentProgress";
import ReportView from "../components/ReportView";

import { startResearch } from "../services/researchApi";

const initialStatuses = {
  search: "pending",
  reader: "pending",
  writer: "pending",
  critic: "pending",
};

export default function Home() {
  const [topic, setTopic] = useState("");
  const [report, setReport] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [statuses, setStatuses] = useState(initialStatuses);

  const handleResearch = async () => {
    if (!topic.trim() || loading) return;

    setLoading(true);
    setReport("");
    setError("");
    setStatuses(initialStatuses);

    try {
      await startResearch(topic, (event) => {
        if (event.type === "status") {
          setStatuses((prev) => ({
            ...prev,
            [event.agent]: event.status,
          }));
        }

        if (event.type === "report") {
          setReport(event.report);
        }

        if (event.type === "error") {
          setError(event.message);
        }
      });
    } catch (err) {
      setError(err.message || "Something went wrong.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-slate-950">
      <Navbar />

      <main className="mx-auto max-w-7xl px-6 py-10">
        <div className="mb-10">
          <h1 className="text-3xl font-bold text-white md:text-4xl">
            AI Research Workspace
          </h1>

          <p className="mt-3 max-w-2xl text-slate-400">
            Research any topic with AI agents that search,
            read, write, and review information automatically.
          </p>
        </div>

        <div className="grid gap-6 lg:grid-cols-2">
          <ResearchForm
            topic={topic}
            setTopic={setTopic}
            onSubmit={handleResearch}
            loading={loading}
          />

          <AgentProgress statuses={statuses} />
        </div>

        {error && (
          <div className="mt-6 rounded-xl border border-red-500/30 bg-red-500/10 p-4 text-red-400">
            {error}
          </div>
        )}

        <div className="mt-8">
          <ReportView report={report} />
        </div>

        <p className="mt-6 text-center text-sm text-slate-500">
          Powered by LangChain, FastAPI, and React
        </p>
      </main>
    </div>
  );
}

```

## **8.&#x20;**`App.jsx`

Purpose: Loads the Home dashboard as the main page.

```

import Home from "./pages/Home";

export default function App() {
  return <Home />;
}

```

## **9.&#x20;**`main.jsx`

Purpose: Mounts the React application to the HTML root element.

```

import React from "react";
import ReactDOM from "react-dom/client";

import App from "./App";
import "./index.css";

ReactDOM.createRoot(document.getElementById("root")).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);

```

## **10.&#x20;**`index.css`

Purpose: Imports Tailwind CSS and sets global styling.

```

@import "tailwindcss";

:root {
  font-family: Inter, system-ui, sans-serif;
  color: #f8fafc;
  background: #020617;
}

* {
  box-sizing: border-box;
}

body {
  margin: 0;
  min-width: 320px;
  min-height: 100vh;
}

```

## **11. Frontend&#x20;**`.env`

```
VITE_API_URL=http://localhost:8000
```

## **12. FastAPI SSE event format**

Your frontend expects the backend to send JSON events in this format:

**Agent status event:**

```
yield 'data: {"type":"status","agent":"search","status":"running"}\n\n'
```

**Agent completed event:**

```
yield 'data: {"type":"status","agent":"search","status":"completed"}\n\n'
```

**Final report event:**

```
yield f'data: {json.dumps({"type": "report", "report": report})}\n\n'
```

**Research completed event:**

```
yield 'data: {"type":"done"}\n\n'
```

**Error event:**

```
yield f'data: {json.dumps({"type": "error", "message": str(e)})}\n\n'
```

Backend needs to return a `StreamingResponse` with:

```
media_type="text/event-stream"
```

## **13. How the frontend works**

**ResearchForm.jsx**

User enters topic and clicks button

**Home.jsx**

Manages topic, loading, report, progress, and errors

**researchApi.js**

POST request and read streamed SSE events

**FastAPI + Research Pipeline**

Search → Reader → Writer → Critic

**AgentProgress.jsx + ReportView\.jsx**

Show live agent status and final report

## **14. Install and run**

From the `frontend` folder:

```
npm install
npm run dev
```

Backend from your `backened` folder:

```
uv run uvicorn app.main:app --reload
```

**Important:** The frontend is ready to connect, but the backend must implement `/api/research/stream` and send the SSE events above. Your existing normal `/api/research` endpoint won't provide live progress by itself.

I can next give you the complete **FastAPI SSE route + research pipeline integration** so these React components work with your actual Search, Reader, Writer, and Critic workflow.