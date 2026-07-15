from utils import get_llm

llm = get_llm()

def research_executor(query):
    """Research using direct LLM call"""
    try:
        print(f"🔍 Researching: {query}")
        response = llm.invoke(f"Research this legal question and provide key findings: {query}")
        return {"output": response}
    except Exception as e:
        return {"output": f"Error: {str(e)}"}

def analysis_executor(research):
    """Analyze using direct LLM call"""
    try:
        print(f"📊 Analyzing research results...")
        response = llm.invoke(f"Analyze this legal research and extract key principles: {research}")
        return {"output": response}
    except Exception as e:
        return {"output": f"Error: {str(e)}"}

def drafting_executor(analysis):
    """Draft using direct LLM call"""
    try:
        print(f"📝 Drafting legal memo...")
        response = llm.invoke(f"Based on this analysis, draft a professional legal memo: {analysis}")
        return {"output": response}
    except Exception as e:
        return {"output": f"Error: {str(e)}"}