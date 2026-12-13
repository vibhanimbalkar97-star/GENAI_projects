
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

export default function ReportView({ report, feedback }) {
  if (!report) {
    return (
      <div className="rounded-xl border border-slate-800 bg-slate-900 p-8 text-center">
        <div className="text-xl font-semibold text-white">📄</div>

        <h2 className="text-xl font-semibold text-white">
          Research Report
        </h2>

        <p className="mt-2 text-slate-400">
          Your research report will appear here.
        </p>
      </div>
    );
  }

  
return (
  <div className="space-y-6">

    {/* Empty Report */}
    {!report && (
      <div className="rounded-xl border border-slate-700 bg-[#0b1120] p-8 text-center">
        <div className="text-3xl">📄</div>

        <h2 className="mt-3 text-xl font-semibold text-slate-100">
          Research Report
        </h2>

        <p className="mt-2 text-slate-400">
          Your research report will appear here.
        </p>
      </div>
    )}

    {/* Research Report */}
    {report && (
      <section className="overflow-hidden rounded-2xl border border-slate-700 bg-[#0b1120] shadow-lg">

        {/* Report Header */}
        <div className="border-b border-slate-700 bg-[#111827] px-6 py-5">
          <div className="flex items-center gap-3">

            <div className="rounded-xl bg-blue-500/15 p-3 text-xl">
              📑
            </div>

            <div>
              <h2 className="text-xl font-bold text-slate-100">
                Research Report
              </h2>

              <p className="mt-1 text-sm text-slate-400">
                AI-generated research and insights
              </p>
            </div>

          </div>
        </div>

        {/* Report Content */}
        <div className="research-markdown px-6 py-8 md:px-10">
          <ReactMarkdown
            remarkPlugins={[remarkGfm]}
            components={{
              h1: () => null,
              a: ({ ...props }) => (
      <a
        {...props}
        target="_blank"
        rel="noopener noreferrer"
        className="text-blue-400 underline decoration-blue-400/40 underline-offset-4 hover:text-blue-300 hover:decoration-blue-300 transition-colors"
      />
    ),
  }}
          >
            {report}
          </ReactMarkdown>
        </div>

      </section>
    )}

    {/* Critic Feedback */}
    {feedback && (
      <section className="overflow-hidden rounded-2xl border border-amber-500/20 bg-[#0b1120] shadow-lg">

        <div className="border-b border-amber-500/20 bg-[#111827] px-6 py-5">

          <h2 className="text-xl font-bold text-amber-400">
            🧐 Critic Feedback
          </h2>

          <p className="mt-1 text-sm text-slate-400">
            AI review, quality score and suggestions
          </p>

        </div>

        <div className="research-markdown px-6 py-6">
          <ReactMarkdown
            remarkPlugins={[remarkGfm]}
            components={{
              h1: () => null,
            }}
          >
            {feedback}
          </ReactMarkdown>
        </div>

      </section>
    )}

  </div>
);

}
