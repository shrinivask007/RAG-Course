#app.py
from src.data_loader import load_all_documents
from src.embedding import EmbeddingPipeline
from src.vectorstore import FaissVectorStore
from src.search import RAGSearch

if __name__ == "__main__":
    docs = load_all_documents("data")
    # print(f"Data from documents {len(docs)}")

    # emb_pipe = EmbeddingPipeline()
    # chunks = emb_pipe.chunk_documents(docs)
    # embeddings = emb_pipe.embed_chunks(chunks)
    # print("[INFO] Example embedding:", embeddings[0] if len(embeddings) > 0 else None)

    store = FaissVectorStore("faiss_store")
    # store.build_from_documents(docs) # Run only for first time it will build store
    store.load()
    # print(store.query("Why MCP is necessary? ", top_k=3))

    rag_search = RAGSearch()
    query = "What MCP servers typically provide?"
    summary = rag_search.search_and_summarize(query, top_k=3)
    print("Summary:", summary)

    