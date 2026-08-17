export function Header() {
  return (
    <header className="flex items-center justify-between mt-4">
      <div className="text-sm font-medium tracking-tight">
        RAG FRAMEWORK EXPLORER
      </div>

      <a
        href="https://github.com/falcojau"
        target="_blank"
        rel="noopener noreferrer"
        className="text-sm text-neutral-500 transition-colors hover:text-neutral-900"
      >
        GitHub ↗
      </a>
    </header>
  );
}