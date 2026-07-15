from langgraph.graph import StateGraph, END
from typing import TypedDict, List
from agents import research_executor, analysis_executor, drafting_executor

class State(TypedDict):
    query: str
    research_results: List[str]
    analysis: str
    draft: str
    approval: str
    status: str

def research_node(state):
    print(f"🔍 Researching: {state['query']}")
    result = research_executor(state['query'])
    state["research_results"] = [result["output"]]
    state["status"] = "research_complete"
    return state

def analysis_node(state):
    print(f"📊 Analyzing...")
    result = analysis_executor(str(state["research_results"]))
    state["analysis"] = result["output"]
    state["status"] = "analysis_complete"
    return state

def drafting_node(state):
    print(f"📝 Drafting memo...")
    result = drafting_executor(state["analysis"])
    state["draft"] = result["output"]
    state["status"] = "draft_complete"
    return state

def human_approval_node(state):
    print(f"\n📝 Draft Memo:\n{state['draft']}\n")
    approval = input("Approve? (yes/revision/no): ").lower()
    state["approval"] = approval
    return state

builder = StateGraph(State)
builder.add_node("research", research_node)
builder.add_node("analysis", analysis_node)
builder.add_node("drafting", drafting_node)
builder.add_node("human_approval", human_approval_node)

builder.set_entry_point("research")
builder.add_edge("research", "analysis")
builder.add_edge("analysis", "drafting")
builder.add_edge("drafting", "human_approval")

def should_continue(state):
    if state["approval"] == "yes":
        return END
    elif state["approval"] == "revision":
        return "research"
    else:
        return "drafting"

builder.add_conditional_edges("human_approval", should_continue)
workflow = builder.compile()