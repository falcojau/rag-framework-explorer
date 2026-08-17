from rag.chunking.base_chunker import BaseChunker
from rag.documents.document import Document


class RecursiveCharacterChunker(BaseChunker):

    def __init__(
        self,
        chunk_size: int = 500,
        chunk_overlap: int = 100,
        separators: list[str] | None = None,
    ):

        if chunk_size <= 0:
            raise ValueError("chunk_size must be greater than zero.")

        if chunk_overlap < 0:
            raise ValueError("chunk_overlap cannot be negative.")

        if chunk_overlap >= chunk_size:
            raise ValueError(
                "chunk_overlap must be smaller than chunk_size."
            )

        if separators is None:
            separators = [
                "\n\n",
                "\n",
                ". ",
                " ",
                "",
            ]

        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.separators = separators

    def split(self, documents: list[Document]) -> list[Document]:

        chunked_documents = []

        for document in documents:
            chunks = self._split_document(document)
            chunked_documents.extend(chunks)

        return chunked_documents

    def _split_document(
        self,
        document: Document,
    ) -> list[Document]:

        atomic_splits = self._recursive_split(
            document.page_content,
            self.separators,
        )

        chunks = self._merge_splits(atomic_splits)

        chunks = [
            chunk
            for chunk in chunks
            if chunk.strip()
        ]

        chunked_documents = []

        for chunk_index, chunk in enumerate(chunks):

            metadata = document.metadata.copy()

            metadata["parent_id"] = document.id
            metadata["chunk_index"] = chunk_index
            metadata["chunk_size"] = len(chunk)

            chunked_documents.append(
                Document(
                    page_content=chunk,
                    metadata=metadata,
                )
            )

        return chunked_documents

    def _recursive_split(
        self,
        text: str,
        separators: list[str],
    ) -> list[str]:

        # Descompone `text` en piezas atómicas <= chunk_size.
        # No fusiona piezas ni aplica overlap: eso lo hace
        # `_merge_splits`, una única vez, sobre el resultado
        # final aplanado (ver `_split_document`). Fusionar en
        # cada nivel de esta recursión duplicaba el overlap
        # cada vez que un nivel superior volvía a fusionar
        # piezas que ya venían fusionadas de un nivel inferior.

        if len(text) <= self.chunk_size:
            return [text.strip()]

        separator = self._find_separator(
            text,
            separators,
        )

        if separator == "":
            return self._split_by_length(text)

        parts = text.split(separator)

        # Conservamos el separador para no destruir
        # la estructura del texto.
        parts = [
            part + separator
            for part in parts[:-1]
        ] + [parts[-1]]

        chunks = []

        for part in parts:

            if not part.strip():
                continue

            if len(part) <= self.chunk_size:
                chunks.append(part)

            else:

                separator_index = separators.index(separator)

                sub_chunks = self._recursive_split(
                    part,
                    separators[separator_index + 1:],
                )

                chunks.extend(sub_chunks)

        return chunks

    def _find_separator(
        self,
        text: str,
        separators: list[str],
    ) -> str:

        for separator in separators:

            if separator == "":
                return separator

            if separator in text:
                return separator

        return ""

    def _merge_splits(
        self,
        splits: list[str],
    ) -> list[str]:

        # Nota: cada `split` que llega aquí ya viene acotado a
        # <= chunk_size por `_recursive_split`. Este merge es
        # deliberadamente iterativo (sin recursión) para que no
        # pueda entrar en un ciclo infinito reconstruyendo el
        # mismo bloque "overlap + split" una y otra vez.

        chunks = []
        current_chunk = ""

        for split in splits:

            split = split.strip()

            if not split:
                continue

            if len(split) > self.chunk_size:

                if current_chunk:
                    chunks.append(current_chunk)
                    current_chunk = ""

                chunks.extend(self._split_by_length(split))
                continue

            if not current_chunk:

                current_chunk = split
                continue

            candidate = f"{current_chunk} {split}"

            if len(candidate) <= self.chunk_size:

                current_chunk = candidate

            else:

                chunks.append(current_chunk)

                overlap = self._create_overlap(
                    current_chunk
                )

                current_chunk = (
                    f"{overlap} {split}".strip()
                )

                # Si el overlap por sí solo ya hace que el
                # siguiente chunk se pase de tamaño, lo
                # descartamos en este punto en vez de recursar:
                # `split` solo, por la comprobación de arriba,
                # ya cabe dentro de chunk_size.
                if len(current_chunk) > self.chunk_size:
                    current_chunk = split

        if current_chunk:
            chunks.append(current_chunk)

        return chunks

    def _create_overlap(
        self,
        text: str,
    ) -> str:

        if self.chunk_overlap == 0:
            return ""

        return text[
            -self.chunk_overlap:
        ]

    def _split_by_length(
        self,
        text: str,
    ) -> list[str]:

        # Sin overlap aquí: es descomposición atómica pura.
        # El overlap entre piezas lo añade `_merge_splits`
        # una única vez sobre el resultado final.

        return [
            text[i:i + self.chunk_size]
            for i in range(
                0,
                len(text),
                self.chunk_size,
            )
        ]