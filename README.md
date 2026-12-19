# NexusAI – Agentic Research Assistant

**Video DEMO link:**: (https://drive.google.com/drive/folders/1nSV83Qzz6KQfzvMBl6bmTHfJeIwNNfUn?usp=sharing)

NexusAI is an Agentic RAG-based research assistant built using the MultiHop-RAG dataset. Unlike conventional RAG systems that typically retrieve information in a single retrieval cycle, NexusAI can perform multiple searches, gather evidence from different documents, and combine the findings to answer complex questions.

The system uses LangChain's agent framework and Google's Gemini model to investigate questions through iterative retrieval.

**Supported Operating Systems:** Windows, macOS and Linux.

## Features

- **Iterative Retrieval:** The agent can perform multiple searches when additional information is required.
- **Hybrid Search:** Combines semantic search and BM25 keyword search to retrieve relevant documents.
- **Reranking:** Uses a Cross-Encoder to improve the relevance of retrieved passages.
- **Multi-Hop Question Answering:** Connects information from multiple documents to answer complex questions.
- **Evidence-Based Responses:** Generates answers using retrieved information and provides source references.
- **Interactive Interface:** Allows users to submit questions, view answers, and inspect the searches and passages retrieved by the agent.

## How the Agent Works

NexusAI uses LangChain's `create_agent()` framework to build an agent equipped with a document search tool.

The workflow is as follows:

1. **Question Input:** The user submits a question through the Streamlit interface.
2. **Initial Search:** Gemini analyses the question and generates a search query. It can invoke the document search tool to retrieve relevant passages.
3. **Hybrid Retrieval:** The retrieval pipeline combines semantic search using ChromaDB and keyword search using BM25.
4. **Reranking:** A Cross-Encoder reranks the retrieved passages, and the most relevant passages are returned to the agent.
5. **Iterative Retrieval:** The agent examines the retrieved information and can generate additional search queries when more evidence is required.
6. **Final Answer:** Once sufficient information is available, the agent combines the findings and generates an answer supported by the retrieved documents.

The embedding model used is `all-mpnet-base-v2`, while `cross-encoder/ms-marco-MiniLM-L-6-v2` is used for reranking.

## Setup and Execution

### 1. Clone the repository

```bash
git clone https://github.com/KKAKASHI06/NEXUSAI_AGENTIC_RAG_VaibhavTolani.git
cd NEXUSAI_AGENTIC_RAG_VaibhavTolani
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows (Command Prompt):**

```bash
.venv\Scripts\activate
```

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure the API key

Create a `.env` file in the project root and add your Google Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

### 6. Run the application

Launch the Streamlit interface:

```bash
streamlit run app.py
```

The application allows users to enter questions, view generated answers, inspect the search queries made by the agent, and explore the retrieved passages.

The command-line version can also be launched using:

```bash
python src/main.py
```

**Note:** The persisted ChromaDB vector store must be available in the project directory before running the application.
