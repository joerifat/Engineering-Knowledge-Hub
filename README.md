<div align="center">

# Engineering Knowledge Hub

### Agentic AI · Advanced RAG · Intelligent Workflow Automation

**Turning complex engineering documents into traceable answers, structured requirements, and human-reviewed business workflows.**

*Bilingual document intelligence for industrial maintenance and engineering document control.*

![Status](https://img.shields.io/badge/Status-In%20Development-2563EB?style=flat-square)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square)
![n8n](https://img.shields.io/badge/n8n-EA4B71?style=flat-square&logo=n8n&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL%20%2B%20pgvector-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Azure](https://img.shields.io/badge/Microsoft%20Azure-0078D4?style=flat-square)
![Languages](https://img.shields.io/badge/Arabic%20%7C%20English-475569?style=flat-square)

[Overview](#overview) · [Flagship workflow](#flagship-workflow) · [Architecture](#system-architecture) · [Agents](#agent-engineering) · [Automation](#workflow-automation-with-n8n) · [Evaluation](#evaluation-and-reliability)

</div>

> **Development status:** This independent portfolio project follows a defined implementation roadmap. The architecture, capabilities and technology badges describe the target design, not a claim that every component is implemented or deployed. Consult the repository code and commit history for implementation evidence.

## Overview

Engineering teams work with equipment manuals, maintenance procedures, technical specifications and frequently revised documents. Finding a requirement is only part of the problem: engineers must also verify its source, identify changes and communicate findings to the right people.

Engineering Knowledge Hub is designed to connect **document intelligence, controlled AI agents and business process automation** in a single system. Its focus is bilingual Arabic–English enterprise environments, including industrial and engineering organizations in Saudi Arabia.

| Knowledge intelligence | Agentic AI | Workflow automation |
| --- | --- | --- |
| Retrieve technical evidence with citations | Investigate multi-document questions | Coordinate document processing |
| Extract structured engineering requirements | Select authorized tools when needed | Prepare reports and request review |
| Compare document revisions | Check evidence and abstain when necessary | Distribute approved findings and track failures |

## What makes the design different?

Unlike a document Q&A-only application, the target system connects retrieved knowledge to a reviewable business process.

| Capability | Engineering application |
| --- | --- |
| Revision-aware retrieval | Identify the applicable document version and source page |
| Hybrid search | Preserve exact equipment tags, technical codes and semantic meaning |
| Structured extraction | Convert requirements, numerical values and units into queryable records |
| Agentic investigation | Gather evidence across documents for complex comparisons |
| Event-driven automation | Trigger comparison, reporting and notification workflows |
| Human-in-the-loop | Keep consequential engineering decisions under authorized human control |
| Bilingual evaluation | Assess Arabic, English and cross-language retrieval independently |

## Flagship workflow

**A revised equipment specification arrives. What changed, and who needs to review it?**

1. An engineer uploads the revised document through the application.
2. The ingestion pipeline extracts text, tables and revision metadata, then indexes the evidence.
3. n8n receives an authenticated indexing-completion event and requests a revision comparison.
4. Python compares structured requirements and numerical values; an LLM helps resolve ambiguous semantic matches.
5. A LangGraph research agent investigates related documents when additional evidence is necessary.
6. The application produces a cited change report and n8n coordinates an authorized human review.
7. The backend records the decision and permits distribution only for the approved report version.

```mermaid
flowchart LR
    A[Upload revision] --> B[Extract and index]
    B --> C[Compare requirements]
    C --> D[Investigate evidence]
    D --> E[Draft cited report]
    E --> F{Human review}
    F -->|Approved| G[Distribute report]
    F -->|Rejected| H[Record outcome]
```

<details>
<summary><strong>Illustrative change report</strong></summary>

The following synthetic example illustrates the intended output. It is not a measured result or a real equipment specification.

| Requirement | Previous revision | New revision | Finding | Evidence |
| --- | --- | --- | --- | --- |
| Inspection interval | 180 days | 90 days | Modified | Rev. 01 p. 8 / Rev. 02 p. 10 |
| Maximum pressure | 10 bar | 12 bar | Modified | Rev. 01 p. 5 / Rev. 02 p. 5 |
| Additional sensor | Not specified | Required | Added | Rev. 02 p. 12 |

**Report state:** `PENDING_REVIEW`. Identifying a change does not establish that it is safe or compliant.

</details>

## System architecture

The target architecture separates application logic, AI reasoning and business orchestration. FastAPI owns authorization and business state; LangGraph controls agent execution; n8n coordinates external workflows through authenticated interfaces.

```mermaid
flowchart TD
    U[Engineering users and reviewers] --> UI[Streamlit]
    UI --> API[FastAPI]
    API --> R[Hybrid RAG]
    API --> A[LangGraph research agent]
    A --> T[Authorized tools]
    T --> R
    T --> C[Requirements and revision services]
    API --> C
    R --> DB[(PostgreSQL and pgvector)]
    C --> DB
    API --> DB
    API --> Q[Celery and Redis]
    Q --> P[PDF parsing, OCR and indexing]
    P --> DB
    P --> S[Document storage]
    P --> M[Microsoft Foundry]
    R --> M
    A --> M
    API --> N[n8n via authenticated events]
    N --> API
    N --> H[Review requests and notifications]
    H --> U
    API --> O[Observability]
```

### Architecture decisions

| Decision | Engineering rationale |
| --- | --- |
| PostgreSQL + pgvector | Keep structured requirements and vector retrieval together before introducing another search engine. |
| Hybrid retrieval | Combine semantic search with lexical and exact-identifier search. |
| Python-first comparison | Preserve numerical values and units using deterministic logic wherever possible. |
| Bounded agents | Route straightforward questions directly to RAG and reserve agent execution for complex tasks. |
| Separate automation layer | Keep n8n integrations independent of core application logic and protected database tables. |
| Progressive Azure integration | Apply cloud AI services early while introducing deployment infrastructure according to need. |

## Advanced RAG and document intelligence

The retrieval design combines multilingual embeddings, PostgreSQL full-text search, exact-code handling and Reciprocal Rank Fusion (RRF). Reranking and parent-child retrieval are evidence-driven enhancements rather than mandatory complexity.

```mermaid
flowchart LR
    Q[Query] --> F[Authorized filters]
    F --> D[Dense search]
    F --> L[Lexical search]
    D --> R[RRF fusion]
    L --> R
    R --> C[Context and optional reranking]
    C --> A[Grounded answer]
    A --> V[Citations or abstention]
```

Document processing covers PDF text extraction, selective OCR, tables, metadata, deterministic chunking and source provenance. The structured requirement model preserves equipment identifiers, parameters, values, units, revisions and review state.

Answers are designed to cite supporting document pages and abstain when the evidence is insufficient. Selected visual questions, read-only MCP interoperability and GraphRAG remain optional extensions subject to evaluation.

## Agent engineering

The **Engineering Research Agent** uses LangGraph for stateful, multi-step investigations. A specialized document-review route can handle complex revision tasks without requiring a multi-agent system.

Example task: *Compare inspection requirements for pumps P-204 and P-205, explain the differences and identify the supporting maintenance procedures.*

| Target tool | Responsibility |
| --- | --- |
| `hybrid_search` | Retrieve authorized evidence |
| `get_document_metadata` | Resolve document identity and revision |
| `retrieve_section` | Retrieve source sections |
| `search_requirements` | Query structured requirements |
| `compare_requirements` | Compare requirements, values and units |
| `create_report_draft` | Prepare a non-approved report |

The execution policy includes typed tool contracts, scoped permissions, bounded iterations, time and token budgets, corrective retrieval, evidence checks and traceable state transitions. Agents must not execute arbitrary SQL, approve their own reports or directly distribute consequential findings.

### Prompt and context engineering

Versioned prompts, structured outputs validated with Pydantic, task-specific instructions, context budgeting and regression tests form the prompt engineering strategy. Prompt changes are evaluated against consistent datasets rather than subjective impressions alone.

## Workflow automation with n8n

n8n serves as the business integration layer, while Python workers handle computationally intensive document processing.

| Workflow | Intended outcome |
| --- | --- |
| Document intake | Initiate authenticated processing jobs |
| Processing notification | Notify users when a document is ready |
| Document summary | Produce a structured overview |
| Revision comparison | Request comparison when a new revision is indexed |
| Human approval | Coordinate review of a specific report version |
| Issue reporting | Distribute approved findings through configured channels |
| Scheduled evaluation | Trigger quality checks and summarize results |
| Error monitoring | Surface failures for investigation |

Workflow reliability is designed around durable events, idempotency, replay protection, bounded retries and auditable decisions. Workflow exports belong in version control without credentials. Approval authority remains in the backend, not in the LLM or notification channel.

## Technology stack

| Layer | Target technologies |
| --- | --- |
| Application | Python, FastAPI, Pydantic, Streamlit |
| Data | PostgreSQL, pgvector, SQLAlchemy, Alembic |
| Document intelligence | Docling / PyMuPDF, selective OCR, Azure Document Intelligence |
| Models | Microsoft Foundry, multilingual embeddings, optional local provider |
| Agents | LangGraph, typed tools, versioned prompts |
| Automation | n8n, REST APIs, authenticated webhooks |
| Background jobs | Celery, Redis |
| Evaluation | Python, pytest, optional RAGAS or DeepEval |
| Observability | OpenTelemetry, Azure Monitor, optional Phoenix |
| Cloud and delivery | Docker, GitHub Actions, Azure Container Apps, Blob Storage, Key Vault |

The project favors a working vertical slice before introducing additional services. Azure AI Search, Foundry Agent Service, Neo4j and other overlapping components are candidates for comparative experiments, not parallel mandatory implementations.

## Evaluation and reliability

**Quality is a deliverable, not a claim.** The evaluation strategy uses a versioned, human-reviewed Golden Set with separate development and held-out cases. Agent, automation and security scenarios are evaluated independently.

| Evaluation area | Measurement methodology |
| --- | --- |
| Retrieval | Recall@K, MRR, nDCG |
| Grounded answers | Citation accuracy, faithfulness, correct abstention |
| Structured extraction | Schema validity, precision, recall, F1 |
| Revision comparison | Change detection precision, recall, F1 |
| Agents | Task success, tool selection accuracy, execution limits |
| Automation | Completion rate, recovery behavior, duplicate actions |
| Multilingual quality | Arabic, English and cross-language breakdowns |
| Operational performance | Tail latency, token usage, cost per request |
| Business value | Review effort and report preparation time against a manual baseline |
| Security | Authorization, data isolation, prompt injection and approval bypass tests |

Ablation experiments compare dense retrieval, hybrid retrieval, reranking and agentic routing on relevant test subsets. Optional graph and visual routes are assessed only when implemented. Results must include dataset and configuration versions, limitations and quality–cost–latency trade-offs.

No benchmark scores or performance improvements are claimed in this README. Measured results belong in versioned evaluation artifacts.

## Security and responsible AI

The application is intended for engineering decision support, not autonomous safety certification or regulatory approval.

- Enforce project-scoped authorization at API, retrieval and tool boundaries.
- Treat uploaded documents as untrusted data and test indirect prompt injection.
- Validate files, tool arguments, outputs and webhook identities.
- Bind authenticated human approval to a specific report version.
- Protect secrets, redact sensitive logs and preserve audit trails.
- Use public, appropriately licensed or synthetic datasets with documented provenance.

Real enterprise deployment must assess applicable Saudi PDPL requirements, organizational policies and data-transfer restrictions. No compliance certification is claimed.

## Development roadmap

The implementation follows a progressive delivery model: foundation and working RAG, advanced retrieval and evaluation, structured engineering intelligence, controlled agents, n8n automation, production hardening, Azure deployment and portfolio evaluation. Optional multimodal, MCP and graph experiments do not block core delivery.

Every implementation checkpoint follows the same engineering principle:

**Understand → Build → Test → Measure → Document → Commit**

<details>
<summary><strong>Target repository organization</strong></summary>

```text
engineering-knowledge-hub/
├── app/                # API, services, data access, providers, agents
├── ui/                 # Application interface
├── prompts/            # Versioned prompt templates
├── workflows/n8n/      # Sanitized workflow exports
├── eval/               # Datasets, evaluation runners and reports
├── tests/              # Unit, integration and security tests
├── data/               # Corpus manifests and synthetic fixtures
├── migrations/         # Database migrations
├── docs/               # Architecture decisions and operational guides
└── .github/workflows/  # CI/CD configuration
```

This is the planned organization, not an assertion that all directories exist.

</details>

Verified setup instructions, demonstrations and release evidence belong alongside the corresponding implementation. This overview intentionally does not include unverified installation commands or progress percentages.

## About the developer

I am a recent graduate with Microsoft Azure AI-103 certification, developing this independent portfolio project to apply AI engineering, agent development, prompt engineering and workflow automation to a realistic enterprise problem.

My focus is on building reliable AI applications through software engineering, evidence-grounded retrieval, controlled tool use, measurable evaluation and responsible cloud integration.

## Design references

Architectural references include [Docling](https://github.com/docling-project/docling), [RAGFlow](https://github.com/infiniflow/ragflow), [Microsoft's Azure RAG sample](https://github.com/Azure-Samples/azure-search-openai-demo), [LangGraph](https://github.com/langchain-ai/langgraph), [n8n](https://docs.n8n.io/) and [Microsoft GraphRAG](https://github.com/microsoft/graphrag). The project aims to specialize in engineering revision intelligence and reviewed automation rather than reproduce general-purpose platforms or claim superiority over them.

A repository license has not yet been selected. Third-party components and datasets remain subject to their respective licenses.

---

<div align="center">

**Retrieve with evidence. Reason only when necessary. Automate with controls. Measure before making claims.**

</div>
