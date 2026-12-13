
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
  const [feedback, setFeedback] = useState("");

  const handleResearch = async () => {
    if (!topic.trim() || loading) return;

    setLoading(true);
    setReport("");
    setError("");
    setFeedback("");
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
          setFeedback(event.feedback);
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
          <ReportView report={report}   feedback={feedback}/>
        </div>

        <p className="mt-6 text-center text-sm text-slate-500">
          Powered by LangChain, FastAPI, and React
        </p>
      </main>
    </div>
  );
}
