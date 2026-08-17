import type { ExecutionReport } from "../types/api";
import { RetrievalPanel } from "./RetrievalPanel";
import { PromptPanel } from "./PromptPanel";
import { AnswerPanel } from "./AnswerPanel";
import { TimingsPanel } from "./TimingsPanel";

interface RAGResultsProps {
  executionReport: ExecutionReport;
}

export function RAGResults({ executionReport }: RAGResultsProps) {
  return (
    <div className="space-y-5">
      <RetrievalPanel
        chunks={executionReport.retrieved_chunks}
      />

      <PromptPanel
        prompt={executionReport.prompt}
      />

      <AnswerPanel
        answer={executionReport.answer}
      />

      <TimingsPanel
        timings={executionReport.timings}
      />
    </div>
  );
}