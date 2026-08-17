import { useState } from "react";
import type { ExecutionReport, QueryPanelProps } from "../types/api";
import { API_URL } from "../config";

export function QueryPanel({
  documentId,
  onQueryComplete,
}: QueryPanelProps) {
  const [query, setQuery] = useState("");
  const [isQuerying, setIsQuerying] = useState(false);
  const [error, setError] = useState("");

  const handleSubmit = async (
    event: React.FormEvent<HTMLFormElement>,
  ) => {
    event.preventDefault();

    if (!query.trim()) {
      return;
    }

    setError("");
    setIsQuerying(true);

    try {
      const response = await fetch(
        `${API_URL}/documents/${documentId}/query`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            query: query.trim(),
          }),
        },
      );

      if (!response.ok) {
        throw new Error("Failed to process query.");
      }

      const data: ExecutionReport = await response.json();

      onQueryComplete(data);
    } catch (error) {
      setError(
        error instanceof Error
          ? error.message
          : "Something went wrong.",
      );
    } finally {
      setIsQuerying(false);
    }
  };

  return (
    <section className="mx-auto mt-8 w-full max-w-2xl">
      <div className="rounded-3xl border border-gray-200 bg-white/80 p-6 shadow-sm backdrop-blur-sm">
        <div className="mb-5">
          <p className="text-xs font-semibold uppercase tracking-[0.2em] text-gray-400">
            Question
          </p>

          <h2 className="mt-1 text-xl font-semibold tracking-tight text-gray-900">
            What would you like to know?
          </h2>
        </div>

        <form onSubmit={handleSubmit}>
          <textarea
            value={query}
            onChange={(event) => setQuery(event.target.value)}
            placeholder="Ask a question about your document..."
            rows={4}
            disabled={isQuerying}
            className="w-full resize-none rounded-2xl border border-gray-200 bg-gray-50/70 p-4 text-sm text-gray-900 outline-none transition placeholder:text-gray-400 focus:border-gray-300 focus:bg-white focus:ring-4 focus:ring-gray-100 disabled:cursor-not-allowed disabled:opacity-60"
          />

          <div className="mt-4 flex items-center justify-between">
            <span className="text-xs text-gray-400">
              {isQuerying
                ? "Retrieving context and generating answer..."
                : "Ask anything about your document"}
            </span>

            <button
              type="submit"
              disabled={!query.trim() || isQuerying}
              className="rounded-full bg-black px-5 py-2.5 text-sm font-medium text-white transition-transform duration-200 hover:scale-[1.02] disabled:cursor-not-allowed disabled:opacity-40"
            >
              {isQuerying ? "Thinking..." : "Ask question"}
            </button>
          </div>

          {error && (
            <p className="mt-4 text-sm text-red-500">
              {error}
            </p>
          )}
        </form>
      </div>
    </section>
  );
}