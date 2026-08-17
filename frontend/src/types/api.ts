export interface RetrievedChunk {
  id: string;
  content: string;
  score: number;
  metadata: Record<string, unknown>;
}

export interface ExecutionTimings {
  retrieval_ms: number;
  prompt_building_ms: number;
  generation_ms: number;
  total_ms: number;
}

export interface ExecutionReport {
  document_id: string;
  query: string;
  retrieved_chunks: RetrievedChunk[];
  prompt: string;
  answer: string;
  timings: ExecutionTimings;
}

export interface QueryPanelProps {
  documentId: string;
  onQueryComplete: (result: ExecutionReport) => void;
}