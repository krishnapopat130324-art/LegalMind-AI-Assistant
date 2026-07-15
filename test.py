from workflow import workflow

def main():
    print("⚖️ LegalMind - AI Legal Research Assistant")
    print("-" * 40)
    
    query = input("🔍 Enter your legal question: ")
    
    result = workflow.invoke({
        "query": query,
        "research_results": [],
        "analysis": "",
        "draft": "",
        "approval": "",
        "status": "start"
    })
    
    print(f"\n✅ Final Draft:\n{result['draft']}")

if __name__ == "__main__":
    main()