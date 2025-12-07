# 💰 Finance Agentic RAG System

## 📌 Project Overview
This project implements an **Agentic AI System** capable of answering financial questions by reasoning over a **Neo4j Knowledge Graph**. It uses a Multi-Agent architecture (Researcher + Publisher) to ensure accurate retrieval and professional formatting.

## 🛠️ Tech Stack
- **Orchestrator:** LangGraph (StateGraph)
- **LLM:** Llama 3 (via Groq Cloud)
- **Database:** Neo4j (Graph + Vector Store)
- **Embeddings:** HuggingFace (`all-MiniLM-L6-v2`)
- **Backend:** FastAPI
- **Frontend:** Streamlit

## 🏗️ Architecture
The system follows a Router-Solver pattern:
1. **User Query** -> Streamlit UI.
2. **LangGraph Agent** -> Decides if the query needs:
   - **Vector Search:** For fuzzy matching (e.g., "companies doing AI").
   - **Graph Search:** For structured facts (e.g., "CEO of TechNova").
3. **Publisher Agent** -> Formats the raw data into a professional response.
4. **Response** -> Sent back to User.

## 🗄️ Graph Schema
- **Nodes:** `Company`, `Person`
- **Relationships:** `IS_CEO_OF`, `INVESTED_IN`, `BOARD_MEMBER_OF`, `PARTNERED_WITH`

![Schema](schema.png)

## 🚀 How to Run locally

1. **Clone the Repo**
   ```bash
   git clone <YOUR_GITHUB_LINK_HERE>