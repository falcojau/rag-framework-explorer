interface AnswerPanelProps {
  answer: string;
}

export function AnswerPanel({
  answer,
}: AnswerPanelProps) {
  return (
    <section className="mx-auto mt-8 w-full max-w-2xl">
      <div className="rounded-3xl border border-gray-200 bg-white/80 p-6 shadow-sm backdrop-blur-sm">
        <div className="flex items-start justify-between gap-4">
          <div>
            <p className="text-xs font-semibold uppercase tracking-[0.2em] text-gray-400">
              Answer
            </p>

            <h2 className="mt-1 text-xl font-semibold tracking-tight text-gray-900">
              Generated response
            </h2>
          </div>
        </div>

        <div className="mt-6 rounded-2xl bg-gray-50/80 px-5 py-5">
          <p className="whitespace-pre-wrap text-[15px] leading-7 text-gray-700">
            {answer}
          </p>
        </div>

        <p className="mt-4 text-xs text-gray-400">
          Generated using the retrieved context.
        </p>
      </div>
    </section>
  );
}
