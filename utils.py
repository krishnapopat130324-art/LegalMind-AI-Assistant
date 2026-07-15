from langchain_community.llms import Ollama
import os
from dotenv import load_dotenv

load_dotenv()

def get_llm():
    try:
        model = os.getenv("LLM_MODEL", "llama3.2:1b")
        print(f"✅ Using model: {model}")
        return Ollama(model=model)
    except Exception as e:
        print(f"⚠️ Error loading LLM: {e}")
        print("Make sure Ollama is installed and running!")
        return None

def get_embeddings():
    return None