import os
from dotenv import load_dotenv
from langchain_community.graphs import Neo4jGraph
from langchain_community.vectorstores import Neo4jVector
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.tools import tool

load_dotenv()

# 1. Connect to your Database
graph = Neo4jGraph(
    url=os.getenv("NEO4J_URI"),
    username=os.getenv("NEO4J_USERNAME"),
    password=os.getenv("NEO4J_PASSWORD")
)

# 2. Setup the AI Reader (Runs on your laptop)
print("Loading AI model... please wait...")
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# 3. Create Search Index for COMPANIES
# This tells the AI to look at "description" to understand what a company does.
vector_index = Neo4jVector.from_existing_graph(
    embedding=embeddings,
    url=os.getenv("NEO4J_URI"),
    username=os.getenv("NEO4J_USERNAME"),
    password=os.getenv("NEO4J_PASSWORD"),
    index_name="finance_index",
    node_label="Company",
    text_node_properties=["description", "name"], 
    embedding_node_property="embedding",
)

# --- DEFINE TOOLS ---

@tool
def find_company_by_description(query: str):
    """
    Useful for finding companies based on what they DO.
    e.g., 'Find me a company that does AI' or 'Green energy companies'.
    """
    try:
        results = vector_index.similarity_search(query, k=3)
        return "\n".join([f"Company: {r.page_content}" for r in results])
    except Exception as e:
        return f"Error: {e}"

@tool
def get_company_financials(company_name: str):
    """
    Useful for finding the CEO, Revenue, or Ticker of a specific company.
    Input must be an exact company name (e.g., TechNova).
    """
    query = f"""
    MATCH (c:Company {{name: '{company_name}'}})
    OPTIONAL MATCH (c)<-[:IS_CEO_OF]-(p:Person)
    RETURN c.revenue as Revenue, c.ticker as Ticker, p.name as CEO
    """
    result = graph.query(query)
    if not result:
        return "Company not found."
    return f"Data for {company_name}: {result}"

my_tools = [find_company_by_description, get_company_financials]