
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
