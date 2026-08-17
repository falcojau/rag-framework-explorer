import type { ExecutionTimings } from "../types/api";

interface TimingsPanelProps {
  timings: ExecutionTimings;
}

export function TimingsPanel({
  timings,
}: TimingsPanelProps) {
  const metrics = [
    {
      label: "Retrieval",
      value: timings.retrieval_ms,
    },
    {
      label: "Prompt",
      value: timings.prompt_building_ms,
    },
    {
      label: "Generation",
      value: timings.generation_ms,
    },
    {
      label: "Total",
      value: timings.total_ms,
    },
  ];

  return (
    <section className="mx-auto mt-8 w-full max-w-2xl">
      <div className="rounded-3xl border border-gray-200 bg-white/80 p-6 shadow-sm backdrop-blur-sm">
        <div>
          <p className="text-xs font-semibold uppercase tracking-[0.2em] text-gray-400">
            Performance
          </p>

          <h2 className="mt-1 text-xl font-semibold tracking-tight text-gray-900">
            Execution timings
          </h2>
        </div>

        <div className="mt-6 grid grid-cols-2 gap-3 sm:grid-cols-4">
          {metrics.map((metric) => (
            <div
              key={metric.label}
              className="rounded-2xl bg-gray-50/80 px-4 py-4"
            >
              <p className="text-xs font-medium text-gray-400">
                {metric.label}
              </p>

              <p className="mt-2 text-lg font-semibold tracking-tight text-gray-800">
                {metric.value.toFixed(0)}
                <span className="ml-1 text-xs font-normal text-gray-400">
                  ms
                </span>
              </p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
