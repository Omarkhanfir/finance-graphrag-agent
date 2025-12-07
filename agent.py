import os
from langgraph.graph import StateGraph, MessagesState, START, END
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from tools import my_tools
from dotenv import load_dotenv

load_dotenv()

# --- 1. SETUP THE LLM ---
llm = ChatGroq(
    model="llama-3.3-70b-versatile", 
    temperature=0,
    api_key=os.getenv("GROQ_API_KEY")
)

# --- 2. DEFINE THE AGENTS ---

# Agent 1: The Researcher (Has access to Tools)
# Its job is ONLY to fetch data. It cannot talk to the user directly.
researcher_llm = llm.bind_tools(my_tools)

def researcher_node(state: MessagesState):
    """
    The Researcher looks at the question and decides if it needs to use tools.
    """
    return {"messages": [researcher_llm.invoke(state["messages"])]}


# Agent 2: The Publisher (No Tools)
# Agent 2: The Publisher (No Tools)
def publisher_node(state: MessagesState):
    """
    The Publisher reviews the conversation and writes the final answer.
    """
    # Get the last message (which is the output from the Researcher)
    last_message = state["messages"][-1]
    
    # --- SMART PROMPT ---
    publisher_prompt = f"""
    You are a helpful Financial AI Assistant.
    
    INPUT CONTEXT:
    The previous agent (Researcher) passed this text: "{last_message.content}"
    
    YOUR INSTRUCTIONS:
    1. IF the input is just a greeting (like "hello", "hi", "thanks"), respond naturally and briefly. 
       Example: "Hello! I am your Finance Agent. Ask me about companies like TechNova or GreenEnergy."
       
    2. IF the input is actual data or an answer to a question, summarize it professionally and directly.
       - Do NOT use "Dear Client" or "Best Regards".
       - Do NOT sign off with a name.
       - Just give the answer clearly.

    Make your response human-like and direct.
    """
    
    # Generate the final response
    response = llm.invoke([HumanMessage(content=publisher_prompt)])
    return {"messages": [response]}
# --- 3. BUILD THE MULTI-AGENT GRAPH ---

builder = StateGraph(MessagesState)

# Add Nodes
builder.add_node("researcher", researcher_node)
builder.add_node("tools", ToolNode(my_tools))
builder.add_node("publisher", publisher_node)

# Add Edges ( The Logic Flow )

# Start -> Researcher
builder.add_edge(START, "researcher")

# Researcher -> Check Logic
# If Researcher calls a tool -> Go to Tools
# If Researcher is done finding data -> Go to Publisher (Handover)
builder.add_conditional_edges(
    "researcher",
    tools_condition,
    {"tools": "tools", END: "publisher"} 
)

# Tools -> Back to Researcher (to see if more info is needed)
builder.add_edge("tools", "researcher")

# Publisher -> End (Final Answer)
builder.add_edge("publisher", END)

# Compile the Graph
agent_app = builder.compile()