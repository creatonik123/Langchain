from tools.doc_retriever import create_retriever

def chat_with_rag():
    retriever = create_retriever()
    print("Retriever created. You can now query it!")

    while True:
        query = input("Ask something (or 'exit' to quit): ").strip()
        if query.lower() == 'exit':
            break
        results = retriever.get_relevant_documents(query)
        print("\nRelevant Documents:\n")
        for i, doc in enumerate(results, 1):
            print(f"[{i}] {doc.page_content}\n---\n")

if __name__ == "__main__":
    chat_with_rag()
