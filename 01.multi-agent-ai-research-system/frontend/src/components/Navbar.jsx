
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
