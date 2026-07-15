from rag import LegalRAG

rag = LegalRAG()

def search_legal_docs(query: str) -> str:
    """Search legal documents for relevant cases"""
    try:
        results = rag.search(query)
        return "\n\n".join([doc.page_content for doc in results])
    except Exception as e:
        return f"Error searching: {str(e)}"

def export_draft(draft: str) -> str:
    """Save draft to file"""
    try:
        with open("draft.txt", "w") as f:
            f.write(draft)
        return "Draft saved to draft.txt"
    except Exception as e:
        return f"Error saving: {str(e)}"