import { useRef, useState } from "react";
import { API_URL } from "../config";

interface UploadZoneProps {
  onUploadComplete: (documentId: string) => void;
}

export function UploadZone({
  onUploadComplete,
}: UploadZoneProps) {

  const inputRef = useRef<HTMLInputElement>(null);
  const [file, setFile] = useState<File | null>(null);
  const [error, setError] = useState("");
  const [isUploading, setIsUploading] = useState(false);
  const [uploadResult, setUploadResult] = useState<{
    document_id: string;
    filename: string;
    chunks_created: number;
    processing_time_ms: number;
  } | null>(null);

  const handleFileChange = (selectedFile?: File) => {
    if (!selectedFile) {
      return;
    }

    setError("");

    if (selectedFile.type !== "application/pdf") {
      setError("Please select a PDF file.");
      return;
    }

    if (selectedFile.size > 20 * 1024 * 1024) {
      setError("The file must be smaller than 20 MB.");
      return;
    }

    setFile(selectedFile);
  };

  const handleInputChange = (
    event: React.ChangeEvent<HTMLInputElement>,
  ) => {
    handleFileChange(event.target.files?.[0]);
  };

  const handleBrowse = () => {
    inputRef.current?.click();
  };

  const handleUpload = async () => {
    if (!file) {
      return;
    }

    setError("");
    setIsUploading(true);

    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await fetch(`${API_URL}/documents`, {
        method: "POST",
        body: formData,
      });

      if (!response.ok) {
        throw new Error("Failed to upload document.");
      }

      const data = await response.json();

      setUploadResult(data);
      onUploadComplete(data.document_id);

    } catch (error) {
      setError(
        error instanceof Error
          ? error.message
          : "Something went wrong.",
      );
    } finally {
      setIsUploading(false);
    }
  };

  const [isDragging, setIsDragging] = useState(false);

  const handleDragOver = (event: React.DragEvent<HTMLDivElement>) => {
    event.preventDefault();
    setIsDragging(true);
  };

  const handleDragLeave = (event: React.DragEvent<HTMLDivElement>) => {
    event.preventDefault();
    setIsDragging(false);
  };

  const handleDrop = (event: React.DragEvent<HTMLDivElement>) => {
    event.preventDefault();
    setIsDragging(false);

    const droppedFile = event.dataTransfer.files[0];

    handleFileChange(droppedFile);
  };

  return (
    <section className="mx-auto mt-12 w-full max-w-2xl rounded-3xl border border-gray-200 bg-white/80 p-6 shadow-sm backdrop-blur-sm">
      <div className="mb-5">
        <p className="text-xs font-semibold uppercase tracking-[0.2em] text-gray-400">
          Document
        </p>

        <h2 className="mt-1 text-xl font-semibold tracking-tight text-gray-900">
          Upload a document
        </h2>
      </div>

      <input
        ref={inputRef}
        type="file"
        accept="application/pdf"
        onChange={handleInputChange}
        className="hidden"
      />

      <div
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
        onDrop={handleDrop}
        onClick={!file ? handleBrowse : undefined}
        className={`group flex cursor-pointer flex-col items-center justify-center rounded-2xl border border-dashed px-6 py-10 text-center transition ${isDragging
          ? "border-gray-400 bg-gray-50"
          : "border-gray-300 bg-gray-50/70 hover:border-gray-400 hover:bg-gray-50"
          }`}
      >
        {!file ? (
          <>
            <div className="flex h-12 w-12 items-center justify-center rounded-full bg-white text-gray-500 shadow-sm transition group-hover:scale-105">
              ↑
            </div>

            <p className="mt-4 text-sm font-medium text-gray-700">
              Choose a PDF document
            </p>

            <p className="mt-1 text-xs text-gray-400">
              PDF files up to 20 MB
            </p>
          </>
        ) : (
          <>
            <div className="flex h-12 w-12 items-center justify-center rounded-full bg-white text-gray-500 shadow-sm">
              {isUploading ? "…" : "✓"}
            </div>

            <p className="mt-4 text-sm font-medium text-gray-700">
              {isUploading ? "Processing document..." : file.name}
            </p>

            <p className="mt-1 text-xs text-gray-400">
              {(file.size / 1024 / 1024).toFixed(2)} MB
            </p>

            <div
              className="mt-4 flex items-center gap-3"
              onClick={(event) => event.stopPropagation()}
            >
              <button
                type="button"
                onClick={handleUpload}
                disabled={isUploading}
                className="rounded-full bg-black px-5 py-2.5 text-sm font-medium text-white transition-transform duration-200 hover:scale-[1.02] disabled:cursor-not-allowed disabled:opacity-40"
              >
                {isUploading ? "Processing..." : "Process document"}
              </button>

              <button
                type="button"
                onClick={() => setFile(null)}
                className="rounded-full bg-neutral-100 px-4 py-2.5 text-sm text-neutral-500 transition-colors hover:bg-neutral-200 hover:text-neutral-700"
              >
                Choose another file
              </button>
            </div>
          </>
        )}
      </div>

      {uploadResult && (
        <div className="mt-4 flex items-center justify-between rounded-2xl bg-gray-50 px-4 py-3">
          <div>
            <p className="text-sm font-medium text-gray-800">
              {uploadResult.filename}
            </p>

            <p className="text-xs text-gray-400">
              Document ready · {uploadResult.chunks_created} chunks ·{" "}
              {uploadResult.processing_time_ms.toFixed(0)} ms
            </p>
          </div>

          <span className="text-xs font-semibold text-gray-500">
            ✓
          </span>
        </div>
      )}

      {error && (
        <p className="mt-4 text-sm text-red-500">
          {error}
        </p>
      )}
    </section>
  );
}