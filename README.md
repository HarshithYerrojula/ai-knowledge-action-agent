# AI Knowledge & Action Agent

An LLM-powered knowledge and action assistant that combines **Retrieval-Augmented Generation (RAG)** with **LLM tool calling** to answer questions from documents and interact with structured employee data.

The application uses **React** for the frontend, **FastAPI** for the backend API, **LangGraph** for agent orchestration, **ChromaDB** for vector-based document retrieval, and **PostgreSQL** for structured data and actions.

---

## 🚀 Overview

Most basic AI chatbots can only generate responses from the knowledge encoded in their language model.

This project extends that idea by giving the LLM access to two different sources of information:

### 1. Unstructured knowledge

Documents are processed through a RAG pipeline:

```text
PDF Document
     ↓
Text Extraction
     ↓
Chunking
     ↓
Embeddings
     ↓
ChromaDB
     ↓
Semantic Retrieval
     ↓
LLM
```

### 2. Structured/action data

The agent can use Python tools connected to PostgreSQL:

```text
User Question
     ↓
LLM
     ↓
Tool Selection
     ↓
Python Tool
     ↓
PostgreSQL
     ↓
Tool Result
     ↓
LLM
     ↓
Final Answer
```

The agent therefore acts as both a **knowledge assistant** and an **action-oriented assistant**.

---

## 🏗️ System Architecture

```text
                         USER
                           │
                           ▼
                    React Frontend
                           │
                         HTTP
                           │
                           ▼
                    FastAPI Backend
                           │
                           ▼
                    LangGraph Agent
                           │
                           ▼
                          LLM
                           │
              ┌────────────┴────────────┐
              │                         │
              ▼                         ▼
       Document Knowledge          Action / Data
              │                         │
              ▼                         ▼
      search_documents             Employee Tools
              │                         │
              ▼                         ▼
          ChromaDB                  PostgreSQL
              │                         │
              └────────────┬────────────┘
                           │
                           ▼
                          LLM
                           │
                           ▼
                     Final Response
                           │
                           ▼
                    React Frontend
```

---

## ✨ Key Features

* LLM-powered conversational assistant
* Retrieval-Augmented Generation (RAG)
* PDF/document ingestion
* Text chunking and embeddings
* Semantic document retrieval using ChromaDB
* LLM tool calling
* LangGraph-based agent workflow
* PostgreSQL integration
* Employee database tools
* FastAPI REST API
* React + Vite frontend
* Markdown rendering for assistant responses
* Separation between document knowledge and structured database actions

---

## 🧠 RAG Pipeline

The document knowledge pipeline processes documents before they are queried.

```text
Document
   ↓
Text Loader
   ↓
Chunker
   ↓
Embedding Model
   ↓
Vector Store
   ↓
ChromaDB
```

When a user asks a knowledge-based question:

```text
User Question
      ↓
Retriever
      ↓
Relevant Document Chunks
      ↓
Context
      ↓
LLM
      ↓
Grounded Answer
```

For example:

> What programming languages does Harshith know?

The agent can retrieve relevant information from the resume stored in the document knowledge base instead of relying only on the LLM's internal knowledge.

---

## 🤖 Agent & LangGraph

The agent is orchestrated using LangGraph.

The workflow follows an agent/tool loop:

```text
              ┌─────────────┐
              │    Agent    │
              │     LLM     │
              └──────┬──────┘
                     │
                Tool needed?
                  /       \
                YES        NO
                 │          │
                 ▼          ▼
             ToolNode      END
                 │
                 ▼
               Agent
```

The agent maintains message state and can:

1. Receive the user message
2. Reason about the required operation
3. Decide whether a tool is needed
4. Call the appropriate tool
5. Receive the tool result
6. Continue the workflow
7. Generate the final response

This allows the application to combine multiple capabilities in a single agent workflow.

---

## 🔧 Tool Calling

The LLM does not directly execute SQL or Python code.

Instead, it selects an available tool and provides its arguments.

```text
LLM
 ↓
Tool Call
 ↓
Python Function
 ↓
SQL Query
 ↓
PostgreSQL
 ↓
Tool Result
 ↓
LLM
```

The implemented employee tools include:

* `employee_by_id`
* `employees_by_department`
* `employees_above_salary`

Example:

```text
User:
What is employee E101's salary?

        ↓

LLM selects:
employee_by_id(employee_id="E101")

        ↓

PostgreSQL

        ↓

Employee record

        ↓

LLM generates final response
```

This keeps database access inside controlled application tools rather than allowing the LLM to directly execute arbitrary SQL.

---

## 🗄️ PostgreSQL

PostgreSQL is used for structured employee information.

The employee data includes fields such as:

```text
id
name
department
salary
```

The application connects to PostgreSQL through Python database functions and exposes database operations through agent tools.

---

## 🧮 ChromaDB

ChromaDB is used as the vector store for document retrieval.

The overall flow is:

```text
PDF
 ↓
Extract Text
 ↓
Split Into Chunks
 ↓
Generate Embeddings
 ↓
Store Vectors
 ↓
Similarity Search
```

The local ChromaDB data is intentionally excluded from Git through `.gitignore`.

---

## ⚡ FastAPI Backend

FastAPI provides the HTTP interface between the frontend and the AI agent.

Main API functionality includes:

```text
GET  /health
POST /chat
```

The `/chat` endpoint receives a user message and sends it through the LangGraph agent.

```text
React
  ↓
POST /chat
  ↓
FastAPI
  ↓
LangGraph
  ↓
LLM
  ↓
RAG / Tools
  ↓
Final Response
  ↓
FastAPI
  ↓
React
```

---

## 🎨 React Frontend

The frontend is built using:

* React
* Vite
* JavaScript
* React Markdown

The interface provides a conversational experience with:

* User messages
* Assistant responses
* Loading state
* Input field
* Send button
* Markdown-formatted responses

---

## 📁 Project Structure

```text
ai-knowledge-action-agent/
│
├── backend/
│   ├── agent.py
│   ├── llm.py
│   ├── main.py
│   │
│   ├── database/
│   │   ├── connection.py
│   │   ├── employee.py
│   │   └── tests
│   │
│   ├── ingestion/
│   │   ├── loader.py
│   │   ├── chunker.py
│   │   └── tests
│   │
│   ├── rag/
│   │   ├── context.py
│   │   ├── embeddings.py
│   │   ├── generator.py
│   │   ├── prompt.py
│   │   ├── rag_chain.py
│   │   ├── retriever.py
│   │   ├── vectorstore.py
│   │   └── tests
│   │
│   └── tools/
│       ├── employee_tools.py
│       ├── rag_tools.py
│       └── tests
│
├── data/
│   └── documents/
│
├── chroma_db/
│   └── Local vector database
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   │
│   ├── package.json
│   └── vite.config.js
│
├── .gitignore
└── README.md
```

---

## 🛠️ Tech Stack

| Layer               | Technology                         |
| ------------------- | ---------------------------------- |
| Frontend            | React, Vite                        |
| Backend             | Python, FastAPI                    |
| LLM Orchestration   | LangChain, LangGraph               |
| LLM API             | OpenAI-compatible API / OpenRouter |
| RAG                 | Embeddings, Retrieval              |
| Vector Database     | ChromaDB                           |
| Relational Database | PostgreSQL                         |
| Database Driver     | psycopg                            |
| Document Processing | PDF/Text ingestion                 |
| Version Control     | Git, GitHub                        |

---

## ⚙️ Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/HarshithYerrojula/ai-knowledge-action-agent.git
cd ai-knowledge-action-agent
```

### 2. Create a Python virtual environment

```bash
python -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

### 3. Install backend dependencies

```bash
pip install -r backend/requirements.txt
```

If dependencies are maintained differently in the project, install the packages specified by the backend environment.

### 4. Configure environment variables

Create a `.env` file for secrets and configuration.

Example:

```env
OPENROUTER_API_KEY=your_api_key
DATABASE_URL=your_database_url
```

Never commit `.env` to GitHub.

### 5. Configure PostgreSQL

Create the required PostgreSQL database and employee table, then configure the connection details through environment variables.

### 6. Start the backend

From the project root:

```bash
uvicorn backend.main:app --reload
```

The API will be available locally at:

```text
http://127.0.0.1:8000
```

### 7. Start the frontend

```bash
cd frontend
npm install
npm run dev
```

Vite will provide the local frontend URL.

---

## 🧪 Example Queries

### Document Knowledge

```text
What programming languages does Harshith know?
```

The agent can retrieve the relevant information from the document knowledge base.

### Database Action

```text
What is employee E101's salary?
```

The agent can select the employee database tool and retrieve the corresponding PostgreSQL record.

### Department Query

```text
Show me the employees in Engineering.
```

The agent can use the department tool to retrieve the required structured data.

---

## 🔄 End-to-End Request Flow

### Knowledge Request

```text
User
 ↓
React
 ↓
FastAPI
 ↓
LangGraph Agent
 ↓
LLM
 ↓
search_documents
 ↓
ChromaDB
 ↓
Relevant Context
 ↓
LLM
 ↓
Final Answer
 ↓
React
```

### Action Request

```text
User
 ↓
React
 ↓
FastAPI
 ↓
LangGraph Agent
 ↓
LLM
 ↓
Employee Tool
 ↓
PostgreSQL
 ↓
Tool Result
 ↓
LLM
 ↓
Final Answer
 ↓
React
```

---

## 🔐 Security Considerations

Secrets and local/generated data are excluded from version control.

The `.gitignore` includes entries for:

```text
.env
.venv/
__pycache__/
*.pyc
chroma_db/
node_modules/
```

API keys and database credentials should always be provided through environment variables rather than hard-coded into source code.

---

## 🎯 Engineering Concepts Demonstrated

This project demonstrates practical understanding of:

* LLM application development
* Prompt and context management
* Retrieval-Augmented Generation
* Embeddings
* Vector search
* Vector databases
* LLM tool calling
* Agent workflows
* LangGraph state management
* Database-backed tools
* PostgreSQL integration
* REST APIs
* Full-stack AI application development
* Git and GitHub
* Component-level testing and debugging

---

## 🚧 Future Improvements

Potential next steps include:

* Dockerizing the application
* Cloud deployment
* Authentication and authorization
* Streaming LLM responses
* Production vector database
* Improved observability and logging
* Evaluation pipelines for RAG quality
* More robust tool validation
* Persistent conversation history
* CI/CD automation
* Production monitoring

---

## 👨‍💻 Author

**Harshith Yerrojula**

AI / ML Engineer focused on Generative AI, LLM applications, RAG, agentic systems, and AI engineering.

---

## 📌 Project Status

**Working end-to-end locally.**

The current implementation successfully connects:

```text
React
  ↓
FastAPI
  ↓
LangGraph
  ↓
LLM
  ├── RAG → ChromaDB
  └── Tools → PostgreSQL
```

The next stage is productionization through **Docker, cloud deployment, environment configuration, and CI/CD**.
