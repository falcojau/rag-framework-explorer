import { useState } from "react";
import type { ExecutionReport } from "./types/api";
import { UploadZone } from "./components/UploadZone";
import { QueryPanel } from "./components/QueryPanel";
import { RAGResults } from "./components/RAGResults";

function App() {

  const handleQueryComplete = (result: ExecutionReport) => {
    console.log("Execution report:", result);
    setExecutionReport(result);
  };

  const [documentId, setDocumentId] = useState<string | null>(null);
  const [executionReport, setExecutionReport] =
    useState<ExecutionReport | null>(null);

  return (
    <main className="min-h-screen bg-white text-gray-900">
      <div className="relative isolate overflow-hidden">
        {/* Background */}
        <div className="pointer-events-none absolute inset-0 -z-10">
          <div className="absolute left-1/2 top-0 h-[500px] w-[700px] -translate-x-1/2 rounded-full bg-blue-100/40 blur-3xl" />

          <div className="absolute right-0 top-32 h-[400px] w-[500px] rounded-full bg-pink-100/30 blur-3xl" />
        </div>

        <div className="mx-auto max-w-5xl px-6 py-16 sm:px-8 lg:px-10">
          {/* Hero */}
          <header className="mb-16 text-center">
            <p className="text-xs font-semibold uppercase tracking-[0.3em] text-gray-400">
              AI Engineering Project
            </p>

            <h1 className="mt-4 text-5xl font-semibold tracking-tight text-gray-950 sm:text-6xl">
              RAG Framework
            </h1>

            <p className="mx-auto mt-5 max-w-2xl text-lg leading-8 text-gray-500">
              Understand what happens inside a Retrieval-Augmented Generation
              system.
            </p>
          </header>

          <div className="space-y-8">
            <UploadZone onUploadComplete={setDocumentId} />

            {documentId && (
              <QueryPanel
                documentId={documentId}
                onQueryComplete={handleQueryComplete}
              />
            )}
          </div>

          {/* Results */}
          {executionReport && (
            <div className="mt-12">
              <RAGResults executionReport={executionReport} />
            </div>
          )}
        </div>
      </div>
    </main>
  );
}

export default App;