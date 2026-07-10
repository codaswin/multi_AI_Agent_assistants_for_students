

# CAT Mentorship AI System

### *Enterprise Multi-Agent Orchestration & Autonomous Hybrid RAG Kernel*

---

## 🧭 Architectural Vision & Design Philosophy

The **CAT Mentorship AI System** is a decoupled, full-stack ecosystem engineered to automate complex academic pipelines, multi-channel marketing routing, dynamic lead scoring, and live knowledge base synchronization. The architecture shifts away from rigid rule-based logic toward an **autonomous multi-agent state matrix** orchestrated via CrewAI.

```
                                  +---------------------------------------+
                                  |         React / Vite Client           |
                                  |       (Tailwind CSS UI Frame)         |
                                  +-------------------+-----------+-------+
                                                      |           ^
                                         REST Payload |           | 180s Timeout Barrier
                                                      v           |
+-----------------------------------------------------+-----------+-------+
|  FastAPI Backend Kernel (Decoupled Microservice Layout)                  |
|                                                                         |
|  +---------------------------+       +-------------------------------+  |
|  |   Local RAG Controller    |       |  Multi-Agent Routing Engine   |  |
|  |  (FAISS Matrix Weights)   |       |       (CrewAI Framework)      |  |
|  +-------------+-------------+       +---------------+---------------+  |
|                |                                     |                  |
+----------------v-------------------------------------v------------------+
                 |                                     |
    +------------v------------+           +------------v------------+
    |   Local Embedding Pool  |           |   External Service Mesh |
    |   (OpenAI text-embed)   |           |    (Serper Dev Search)  |
    +-------------------------+           +------------+------------+
                                                       |
                                                       v
                                          +------------v------------+
                                          |    Google Workspace API |
                                          |     (OAuth2 Persistence)|
                                          +-------------------------+

```

### Key Architectural Pillars

* **Modular Decoupling:** Complete separation of routers, agent profiles, Pydantic data schemas, and backend scripting to entirely eliminate circular runtime dependencies.


* **Hybrid Memory Fabric:** Integrates static vector databases (FAISS) with structured external runtime workflows to guarantee precise contextual output.


* **Concurrency Isolation:** Heavy multi-agent execution routines run isolated within explicit thread pools to prevent Event-Loop starvation inside FastAPI.



---

## 🛠️ System Directory Topology

The workspace layout enforces a clean code isolation matrix, ensuring that front-end assets, vector schemas, secure cloud keys, and configuration layers are securely bound.

```text
cat-mentorship-ai/
├── backend/
│   ├── app/
│   │   ├── agents/          # CrewAI Autonomous agent configurations & execution personas[cite: 1]
│   │   ├── api/             # FastAPI Endpoint routers and API version controllers[cite: 1]
│   │   │   └── v1/
│   │   ├── core/            # Global settings initialization, environment bindings, logging configurations[cite: 1]
│   │   │   └── credentials/ # Secure JSON storage engine for Google Cloud Service Account Keys[cite: 1]
│   │   ├── models/          # Strict Pydantic interface schemas (Request/Response validation)[cite: 1]
│   │   ├── rag/             # Local Document loaders, semantic splitters, and FAISS vector index files[cite: 1]
│   │   ├── services/        # Orchestrators, tool frameworks, and external platform abstractions[cite: 1]
│   │   └── main.py          # Unified application kernel entry point[cite: 1]
│   ├── data/                # Document ingestion pool for raw training PDFs[cite: 1]
│   ├── scripts/             # System workflows and background indexing automated modules[cite: 1]
│   └── Dockerfile           # Optimized Python runtime virtualization manifest[cite: 1]
├── frontend/
│   ├── public/              # Global static assets, icons, and system matrices
│   ├── src/                 # Scalable React Single Page Application infrastructure[cite: 1]
│   │   ├── components/      # Atomic, reusable UI layout elements
│   │   └── services/        # Axios network abstractions and interception configuration
│   ├── package.json         # Node runtime dependency manifest[cite: 1]
│   └── vite.config.js       # Vite bundle optimization blueprints[cite: 1]
├── docker-compose.yml       # Virtual network orchestration matrix[cite: 1]
└── README.md                # System engineering ledger

```

---

## 🖼️ Application Interfaces & Visual Previews

### 🏛️ System Core Architecture Map

The interface relies on an asymmetric execution logic pool. If an internal lookup confidence score falls beneath a threshold of $0.8$, a fallback routing matrix hands the task context off to real-time search layers.


*Figure 1: High-throughput async routing state matrix showing edge fallback workflows.*

### 🖥️ Real-Time Production Workspace Dashboard

The frontend SPA incorporates interactive data telemetry, continuous query status monitoring, source verification links, and a deep persistent storage log tracker.


*Figure 2: Active React Client Framework processing long-running multi-agent pipelines.*

---

## 🤖 Deep Dive: Multi-Agent CrewAI Topology

The system deploys three distinct, highly independent personas wrapped in strict input/output verification contracts.

```
                +---------------------------------------+
                |         Inbound Student Query         |
                +-------------------+-------------------+
                                    |
                                    v
                 +------------------+------------------+
                 |    Agent 1: Senior Student Support  |
                 |      (Queries Local FAISS Matrix)   |
                 +------------------+------------------+
                                    |
                     Confidence >= 0.8 / Score?
                                    |
                    +---------------+---------------+
                    |                               |
                 YES|                             NO| (Fallback Triggered)[cite: 1]
                    v                               v
         [Return RAG Context]        +--------------+--------------+
                                     |  Agent 2: Senior Internet   |
                                     |      Research Specialist    |
                                     |   (Live Search Execution)   |
                                     +--------------+--------------+
                                                    |
                                                    v
                                     +--------------+--------------+
                                     | Agent 3: Technical KB       |
                                     |      Knowledge Manager      |
                                     | (OAuth Workspace Injection) |
                                     +-----------------------------+

```

### 1. Senior Student Support Specialist



* **Core Mandate:** Instantly resolve inbound user queries by querying context blocks within the static local vector space.


* **Operational Constraints:** If the computed vector matching confidence drops below **$0.8$**, it drops its inner confidence rating to `0.0` and triggers `needs_web_search = True`.



### 2. Senior Internet Research Specialist



* **Core Mandate:** Triggered dynamically upon local vector mismatch.


* **Execution Strategy:** Leverages the `SerperDevTool` API to scrape live global indexes while safely bypassing automated bot-blocking measures.



### 3. Technical Knowledge Base Manager



* **Core Mandate:** Captures freshly validated knowledge data generated by the research layer.


* **Execution Strategy:** Spins up isolated Google API workspace channels using secure OAuth2 service accounts to write the structured records directly into live knowledge assets.



---

## 🧬 RAG Processing & Mathematical Chunk Optimization

The ingestion pipeline applies structural splitters over raw data assets to eliminate chunk boundary context fragmentation.

### The Mathematical Framework

To preserve logical continuity at splitting boundaries, the processing layer uses a token-sliding optimization window:

$$\text{Chunk Size } (C_s) = 1000 \text{ characters}$$

$$\text{Overlap Slide } (C_o) = 200 \text{ characters}$$

This formula guarantees that matrix weights are calculated evenly across overlapping boundaries, preserving semantic integrity when documents are mapped to vector space.

```python
# backend/app/rag/vector_store.py
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
import os

class FAISSManager:
    def __init__(self):
        self.embeddings = OpenAIEmbeddings()
        self.index_path = "./rag/index"

    def add_documents(self, documents):
        if os.path.exists(self.index_path):
            db = FAISS.load_local(self.index_path, self.embeddings, allow_dangerous_deserialization=True)
            db.add_documents(documents)
        else:
            db = FAISS.from_documents(documents, self.embeddings)
        db.save_local(self.index_path)

```

---

## ⚡ Production Deployment Blueprint

### Prerequisites

* Docker Engine v24+ & Docker Compose v2.20+
* An active OpenAI API Platform Key
* Google Cloud Console Service Account Credentials (with Docs/Sheets API active)

### 1. Environment Configuration Matrix

Create an `.env` file in the root directory matching this layout:

```env
# Core Environment Settings[cite: 1]
PROJECT_NAME="CAT Mentorship AI Support"
VERSION="1.0.0"
API_V1_STR="/api/v1"
ENVIRONMENT="development"

# Security Configurations[cite: 1]
BACKEND_CORS_ORIGINS="http://localhost:5173,http://localhost:3000"

# LLM Providers & Core Tooling[cite: 1]
OPENAI_API_KEY="sk-proj-Exs..."
OPENAI_MODEL_NAME="gpt-4o-mini"
SERPER_API_KEY="37fbd1f3..."

# Core Paths[cite: 1]
FAISS_INDEX_PATH="./rag/index"
GOOGLE_APPLICATION_CREDENTIALS="./core/credentials/google-service-account.json"

```

### 2. Launching the Cluster

Build and start the decoupled microservice containers using Docker Compose:

```bash
docker-compose up --build -d

```

Verify that the local data sync channels and services are fully healthy:

```bash
docker-compose ps

```

* **Backend Kernel Engine:** Running at `http://localhost:8000` (API Docs available at `/docs`)
* **Frontend User Workspace UI:** Active at `http://localhost:5173`

### 3. Populating the Vector Knowledge Base

Place all training materials, system guidelines, and reference PDFs inside the `backend/data/` folder, then trigger the automated ingestion pipeline:

```bash
docker-compose exec backend python scripts/ingest_data.py

```

---

## 👨‍💻 Verification, Contribution, and Governance

### Git Branch Enforcement Policy

1. Fork the codebase and create a features branch: `git checkout -b feature/amazing-optimization`
2. Ensure your changes match the system logging protocols and Pydantic validation schemas.


3. Commit your changes: `git commit -m "feat: enhance vector extraction pipeline matrix"`
4. Push your branch: `git push origin feature/amazing-optimization`
5. Open a formal Pull Request for structural review.

### Open-Source License Model

Distributed under the **MIT License**. Review the `LICENSE` file at the project root for complete disclosure on commercial use and warranty terms.