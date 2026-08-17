interface PromptPanelProps {
  prompt: string;
}

export function PromptPanel({ prompt }: PromptPanelProps) {
  return (
    <section className="mx-auto mt-8 w-full max-w-2xl">
      <div className="mb-8 rounded-3xl border border-gray-200 bg-white/70 p-8 shadow-sm backdrop-blur-sm">
        <div className="my-2">
          <p className="text-xs font-semibold uppercase tracking-[0.2em] text-gray-400">
            Prompt
          </p>

          <h2 className="mt-1 text-xl font-semibold tracking-tight text-gray-900">
            What the LLM received
          </h2>
        </div>

        <div className="overflow-hidden rounded-2xl border border-gray-200 bg-gray-950">
          <pre className="max-h-100 overflow-auto p-4 text-xs leading-5 text-gray-200">
            <code>{prompt}</code>
          </pre>
        </div>
      </div>
    </section>
  );
}