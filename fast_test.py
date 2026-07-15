from utils import get_llm

llm = get_llm()

def main():
    print("⚖️ LegalMind - Fast Mode")
    print("-" * 40)
    
    query = input("🔍 Enter your legal question: ")
    
    # Single direct call - super fast!
    response = llm.invoke(f"Answer this legal question concisely: {query}")
    
    print(f"\n✅ Response:\n{response}")

if __name__ == "__main__":
    main()