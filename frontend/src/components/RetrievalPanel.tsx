import { useState } from "react";
import type { RetrievedChunk } from "../types/api";

interface RetrievalPanelProps {
  chunks: RetrievedChunk[];
}

export function RetrievalPanel({
  chunks,
}: RetrievalPanelProps) {
  const [expandedChunkId, setExpandedChunkId] = useState<string | null>(null);

  return (
    <section className="mx-auto mt-8 w-full max-w-2xl">
      <div className="rounded-3xl border border-gray-200 bg-white/80 p-6 shadow-sm backdrop-blur-sm">
        <div className="flex items-start justify-between">
          <div>
            <p className="text-xs font-semibold uppercase tracking-[0.2em] text-gray-400">
              Retrieval
            </p>

            <h2 className="mt-1 text-xl font-semibold tracking-tight text-gray-900">
              Retrieved context
            </h2>
          </div>

          <div className="rounded-full bg-gray-100 px-3 py-1.5 text-xs font-medium text-gray-500">
            {chunks.length} {chunks.length === 1 ? "chunk" : "chunks"}
          </div>
        </div>

        <div className="mt-6 space-y-3">
          {chunks.length === 0 ? (
            <div className="rounded-2xl bg-gray-50 px-4 py-6 text-center">
              <p className="text-sm text-gray-400">
                No relevant context was retrieved.
              </p>
            </div>
          ) : (
            chunks.map((chunk, index) => {
              const percentage = Math.round(chunk.score * 100);
              const isExpanded = expandedChunkId === chunk.id;

              return (
                <div
                  key={chunk.id}
                  className="rounded-2xl border border-gray-100 bg-gray-50/70 p-4 transition-colors hover:bg-gray-50"
                >
                  <div className="flex items-center justify-between gap-4">
                    <div className="flex items-center gap-3">
                      <span className="flex h-7 w-7 items-center justify-center rounded-full bg-white text-xs font-semibold text-gray-500 shadow-sm">
                        {index + 1}
                      </span>

                      <span className="text-xs font-medium uppercase tracking-[0.12em] text-gray-400">
                        Retrieved chunk
                      </span>
                    </div>

                    <span className="text-sm font-semibold text-gray-700">
                      Score: {chunk.score.toFixed(2)}
                    </span>
                  </div>

                  <div className="mt-3 h-1.5 overflow-hidden rounded-full bg-gray-200">
                    <div
                      className="h-full rounded-full bg-gray-900 transition-all duration-700"
                      style={{
                        width: `${Math.min(percentage, 100)}%`,
                      }}
                    />
                  </div>

                  <p className="mt-4 whitespace-pre-wrap text-sm leading-6 text-gray-600">
                    {chunk.content}
                  </p>

                  <button
                    type="button"
                    onClick={() =>
                      setExpandedChunkId(
                        isExpanded ? null : chunk.id
                      )
                    }
                    className="mt-4 text-xs font-medium text-gray-400 transition-colors hover:text-gray-800"
                  >
                    {isExpanded ? "Hide metadata" : "View metadata"}
                  </button>

                  {isExpanded && (
                    <div className="mt-4 border-t border-gray-200 pt-4">
                      <p className="mb-3 text-xs font-semibold uppercase tracking-[0.15em] text-gray-400">
                        Metadata
                      </p>

                      <div className="space-y-2">
                        {Object.entries(chunk.metadata).map(([key, value]) => (
                          <div
                            key={key}
                            className="flex items-start justify-between gap-6 text-xs"
                          >
                            <span className="font-medium text-gray-400">
                              {key}
                            </span>

                            <span className="max-w-[70%] wrap-break-word text-right text-gray-600">
                              {String(value)}
                            </span>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                </div>
              );
            })
          )}
        </div>
      </div>
    </section>
  );
}
