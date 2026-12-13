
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
