# Engineering Knowledge Hub V3

**Enterprise Agentic AI & Intelligent Workflow Automation**

*From engineering documents to traceable insights, structured requirements, and human-approved business workflows.*

![Status](https://img.shields.io/badge/status-design%20%26%20roadmap-blue)
![Python](https://img.shields.io/badge/Python-backend-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-API-009688?logo=fastapi&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-agents-1C3C3C)
![n8n](https://img.shields.io/badge/n8n-automation-EA4B71?logo=n8n&logoColor=white)
![Azure](https://img.shields.io/badge/Microsoft%20Azure-cloud-0078D4)
![Languages](https://img.shields.io/badge/languages-Arabic%20%7C%20English-555555)

> **Project status — design and implementation roadmap.** The V3 architecture and 60-step execution plan are defined. The capabilities, deployment and evaluation targets below describe the intended system, not verified implementation results. Technology badges represent the planned stack. Progress will be updated as release gates are passed.

[Problem & solution](#the-problem) · [Flagship workflow](#flagship-workflow) · [Architecture](#system-architecture) · [Agents](#agent-engineering) · [Automation](#n8n-automation) · [Evaluation](#evaluation-and-release-gates) · [Roadmap](#development-roadmap)

## The problem

Engineering teams work with equipment manuals, maintenance procedures, technical specifications and multiple document revisions. Finding an exact requirement, verifying its source and communicating a change can require searching across many documents and manually preparing reports.

A generic document chatbot is not enough when answers must preserve equipment identifiers, numerical values, units, document revisions and evidence. A useful enterprise system must also integrate with existing workflows and keep consequential decisions under human control.

**Engineering Knowledge Hub** is designed as a bilingual applied AI platform for industrial maintenance and engineering document control, with particular relevance to Arabic-speaking enterprise environments, including Saudi Arabia.

Its objective is to connect three capabilities in one system:

| Knowledge intelligence | Agentic AI | Business automation |
| --- | --- | --- |
| Retrieve and cite technical evidence | Investigate complex, multi-document tasks | Turn findings into reviewable business actions |
| Extract structured requirements | Select authorized tools and validate evidence | Trigger reports, approvals and notifications |
| Compare document revisions | Stop or abstain when evidence is insufficient | Track execution, failures and approval history |

## Flagship workflow

**A new engineering document revision arrives. What changed, and who needs to review it?**

1. A user uploads a revised equipment specification.
2. The ingestion pipeline extracts text, tables and metadata, then indexes the content.
3. An n8n workflow reacts to the completed indexing event and requests a revision comparison.
4. The comparison service aligns requirements and checks numerical changes using Python; semantic matching handles unresolved differences.
5. When additional investigation is needed, a bounded LangGraph agent retrieves related evidence.
6. The system prepares a cited change report and requests an authorized human review.
7. An authenticated approval or rejection is recorded. Only an approved report can proceed to the configured distribution workflow.

### Illustrative output

The following is a synthetic example, not output from a running application or an actual equipment specification.

| Requirement | Revision 01 | Revision 02 | Finding | Evidence |
| --- | --- | --- | --- | --- |
| Inspection interval | 180 days | 90 days | Modified | Rev. 01, p. 8; Rev. 02, p. 10 |
| Maximum operating pressure | 10 bar | 12 bar | Modified | Rev. 01, p. 5; Rev. 02, p. 5 |
| Additional sensor | Not specified | Required | Added | Rev. 02, p. 12 |

**Report status:** `PENDING_REVIEW` — changes are identified, not certified as safe or compliant.

Business value will be assessed through measured review time, change-detection quality and workflow reliability against a manual reference process.

## Target capabilities

| Capability | Intended behavior | Scope |
| --- | --- | --- |
| Engineering knowledge assistant | Arabic/English questions with document, revision and page citations | Core |
| Intelligent document processing | PDF parsing, selective OCR, table extraction and metadata | Core |
| Structured requirements | Extract validated equipment, parameter, value and unit records | Core |
| Revision intelligence | Detect added, removed, modified and uncertain requirements | Core |
| Engineering research agent | Investigate complex tasks using authorized retrieval tools | Core |
| Report automation | Draft, review, approve/reject and notify via n8n | Core |
| Multimodal intelligence | Answer selected visual and diagram questions with source evidence | Optional |
| MCP and GraphRAG | Read-only tool interoperability and specialized relationship retrieval | Optional |

## System architecture

The target architecture separates application logic, AI reasoning and external workflow orchestration. FastAPI owns business state and authorization; LangGraph owns bounded agent execution; n8n coordinates events and integrations.

```mermaid
flowchart TD
    U[Engineering users / reviewers] --> UI[Streamlit UI]
    UI --> API[FastAPI: auth, projects, jobs, reports]
    API --> R[Hybrid RAG + context builder]
    API --> A[LangGraph research agent]
    A --> T[Authorized tool registry]
    T --> R
    T --> C[Requirements and revision comparison]
    API --> C
    R --> DB[(PostgreSQL + pgvector)]
    C --> DB
    API --> DB
    API --> Q[Celery + Redis]
    Q --> P[PDF / OCR / chunk / embed / index]
    P --> DB
    P --> S[Document storage / Azure Blob Storage]
    R --> F[Microsoft Foundry models]
    A --> F
    P --> F
    API --> E[Durable events / authenticated webhooks]
    E --> N[n8n workflows]
    N --> API
    N --> H[Review notification / approval request]
    H --> U
    API -. traces .-> O[OpenTelemetry / Azure Monitor]
    N -. traces .-> O
    Q -. traces .-> O
```

### Key engineering decisions

| Decision | Rationale and trade-off |
| --- | --- |
| PostgreSQL + pgvector | Keep relational requirements and vector retrieval in one database; benchmark before adding a separate search engine. |
| Hybrid retrieval | Combine semantic similarity with exact-term search for equipment tags and technical codes. |
| Python-first revision comparison | Deterministic comparisons preserve numerical accuracy; use LLMs for ambiguous semantic matching, not arithmetic. |
| LangGraph only for complex tasks | Simple factual questions bypass the agent to reduce latency, cost and failure opportunities. |
| n8n behind authenticated APIs | External integrations remain decoupled from core logic; no direct access to protected database tables. |
| Human approval in the backend | Workflow execution cannot substitute for authorization. Approval is bound to a specific draft version. |
| Progressive Azure integration | Apply cloud AI skills early, then introduce storage, secrets, deployment and monitoring as needed. |

## RAG engineering

```mermaid
flowchart LR
    Q[User query] --> X[Query analysis and authorized filters]
    X --> D[Dense search]
    X --> L[Lexical / exact-term search]
    D --> F[RRF fusion]
    L --> F
    F --> R[Optional reranking]
    R --> C[Evidence and context budget]
    C --> G[Grounded structured answer]
    G --> V[Citations or abstention]
```

The planned retrieval pipeline combines multilingual embeddings, PostgreSQL full-text search and exact-identifier handling, Reciprocal Rank Fusion (RRF), metadata filtering and evidence-aware context building. Reranking and parent-child retrieval will be retained only when evaluation demonstrates useful improvements.

Each answer should preserve document and page provenance, identify the applicable revision, and explicitly abstain if supporting evidence is insufficient. Arabic and English retrieval quality will be evaluated separately, including cross-language queries and mixed-language equipment identifiers.

## Agent engineering

The first agent will be a **stateful Engineering Research Agent** built with LangGraph. A specialized document-review route may be introduced for revision investigations rather than creating an unnecessary multi-agent system.

Example task: *Compare inspection requirements for P-204 and P-205, identify discrepancies and cite the relevant maintenance procedures.*

| Planned tool | Responsibility |
| --- | --- |
| `hybrid_search` | Retrieve authorized technical evidence |
| `get_document_metadata` | Resolve document identity and revision |
| `retrieve_section` | Retrieve a specific source section |
| `search_requirements` | Query structured requirement records |
| `compare_requirements` | Compare values, units and requirement changes |
| `create_report_draft` | Prepare a structured, non-approved report |

**Execution policy:** typed tool contracts, scoped identity, an initial limit of five tool calls, time and token budgets, bounded corrective retrieval, evidence validation and traceable state transitions. The agent cannot execute arbitrary SQL, delete records, send external messages or approve its own reports.

Prompt engineering is treated as a versioned engineering component: task-specific templates, few-shot examples, Pydantic schemas, system/context separation, bilingual regression cases and comparisons between prompt versions.

## n8n automation

n8n is the business integration layer, not a replacement for Python workers or agent orchestration.

| ID | Planned workflow | Trigger / outcome |
| --- | --- | --- |
| WF-01 | Document intake | Upload or webhook → ingestion job |
| WF-02 | Processing notification | Completed ingestion → status notification |
| WF-03 | Document summary | Indexed document → structured summary |
| WF-04 | Revision comparison | New indexed revision → cited change report draft |
| WF-05 | Human approval | Draft created → authorized approve/reject action |
| WF-06 | Issue reporting | Approved report → configured distribution |
| WF-07 | Scheduled evaluation | Schedule → evaluation job and summary |
| WF-08 | Error monitoring | Failed execution → sanitized operational alert |
| WF-09 | Weekly knowledge digest | Scheduled summary (optional) |

Initial automation priorities are WF-01, WF-02, WF-04, WF-05 and WF-08. Workflows will be exported as version-controlled JSON without credentials.

```mermaid
sequenceDiagram
    participant API as FastAPI
    participant N as n8n
    participant R as Reviewer
    API->>N: document.indexed (authenticated event)
    N->>API: Start revision comparison
    API-->>N: Job ID / status / draft ID
    N->>R: Request review of specific draft
    R->>API: Authenticated approve or reject
    alt Approved
        API->>N: report.approved
        N->>N: Distribute approved report
    else Rejected or expired
        API->>API: Record outcome and block finalization
    end
```

Reliability design includes durable outbox events, event IDs, consumer deduplication, replay protection, bounded retries, timeouts, failure alerts and auditable approval state. Long-running document operations remain in backend jobs.

## Technology stack

| Layer | Planned technologies |
| --- | --- |
| Application | Python, FastAPI, Pydantic, Streamlit |
| Persistence | PostgreSQL, pgvector, SQLAlchemy, Alembic |
| Document intelligence | Docling / PyMuPDF, selective OCR, Azure Document Intelligence where useful |
| LLM and embeddings | Microsoft Foundry, multilingual embedding provider; optional local provider |
| Agents and prompts | LangGraph, typed tools, versioned prompt templates |
| Automation | Self-hosted n8n, authenticated webhooks, event contracts |
| Background processing | Celery, Redis |
| Evaluation | Python, pytest; optional RAGAS or DeepEval |
| Observability | OpenTelemetry, Azure Monitor; optional Phoenix |
| Deployment | Docker Compose, GitHub Actions, Azure Container Apps, Blob Storage, Key Vault |
| Advanced experiments | Multimodal RAG, read-only MCP, Neo4j / GraphRAG, Foundry Agent Service |

## Evaluation and release gates

**Quality is a deliverable, not a claim.** The project will use a versioned, human-reviewed Golden Set with a development split and a held-out test split. The initial target is 100 questions: 20 factual, 15 exact-code, 15 Arabic, 10 cross-language, 10 table-based, 10 revision, 10 multi-step and 10 unanswerable cases. Separate scenario suites will test agent tools, workflow failures and security.

| Metric | Proposed initial target | Measured result |
| --- | ---: | --- |
| Retrieval Recall@5 | ≥ 85% | Pending |
| Citation accuracy | ≥ 90% | Pending |
| Answer faithfulness | ≥ 90% | Pending |
| Correct abstention | ≥ 85% | Pending |
| Structured output validity | ≥ 98% | Pending |
| Requirement extraction F1 | ≥ 85% | Pending |
| Revision change detection F1 | ≥ 85% | Pending |
| Agent task success | ≥ 80% | Pending |
| Automation success rate | ≥ 95% | Pending |
| Unauthorized access, duplicate actions and unauthorized approvals | 0 observed in defined tests | Pending |

These targets are project-specific planning thresholds, not industry certifications or achieved scores. Thresholds will be reviewed after the baseline is measured; zero observed failures does not establish universal security.

The final evaluation will compare dense retrieval, hybrid retrieval, reranked retrieval and agentic routing on relevant held-out subsets. It will report quality alongside p95 latency, token usage and cost per request. Optional visual and graph routes will be evaluated only if implemented. Business evaluation will compare report preparation time and review effort using a documented manual baseline.

## Security and responsible AI

The system is intended for decision support, not autonomous engineering approval or safety certification.

- Enforce project-scoped authorization at API, retrieval and agent-tool boundaries.
- Treat uploaded documents and retrieved content as untrusted data; test indirect prompt injection.
- Validate uploads, outputs, tool arguments and webhook identities.
- Require authenticated human approval for consequential report distribution.
- Protect secrets, redact sensitive logs and maintain audit trails.
- Use public, appropriately licensed or synthetic documents; record provenance and licensing.
- Consider Saudi PDPL and applicable organizational data-handling requirements before using real enterprise data. No regulatory compliance certification is claimed.

## Repository structure

Proposed structure; directories and files will be introduced with their corresponding milestones.

```text
engineering-knowledge-hub/
├── app/
│   ├── api/              # HTTP endpoints and authentication
│   ├── core/             # Settings, security, logging
│   ├── models/           # SQLAlchemy models
│   ├── schemas/          # Pydantic contracts
│   ├── repositories/     # Data access
│   ├── services/         # Ingestion, RAG, requirements, reports
│   ├── providers/        # Model and storage adapters
│   ├── agents/           # LangGraph state, tools and policies
│   └── workers/          # Background processing
├── ui/                   # Streamlit application
├── prompts/              # Versioned task templates
├── workflows/n8n/        # Sanitized workflow exports
├── eval/                 # Golden sets, runners, results
├── tests/                # Unit, integration, security, regression
├── data/                 # Corpus manifest and synthetic fixtures
├── migrations/           # Alembic migrations
├── docs/                 # Architecture, ADRs, runbooks, case study
├── .github/workflows/    # CI/CD pipelines
├── docker-compose.yml
├── .env.example
└── README.md
```

## Getting started

A verified installation procedure will be published with the first working release (V0.1). No runnable setup is claimed at the design stage.

The intended local development prerequisites are Python, Docker with Compose, Git and access to a configured model/embedding provider. The first release will document environment variables, database migrations, service startup, sample document ingestion, API examples and test execution. Secrets will never be committed to the repository.

## Development roadmap

The execution plan contains 60 implementation checkpoints across ten phases. Each checkpoint follows **Understand → Build → Test → Measure → Document → Commit**.

| Phase | Steps | Planned deliverable | Status |
| --- | --- | --- | --- |
| 01 — Foundation | 01–06 | Scope, corpus, architecture, API and database | Planned |
| 02 — RAG MVP | 07–15 | Cited document Q&A and basic UI | Planned |
| 03 — Advanced RAG | 16–24 | Golden Set, hybrid retrieval, OCR and prompt evaluation | Planned |
| 04 — Engineering intelligence | 25–29 | Structured requirements and revision reports | Planned |
| 05 — Agentic AI | 30–37 | Bounded research agent and task benchmark | Planned |
| 06 — n8n automation | 38–45 | Event-driven workflows and approvals | Planned |
| 07 — Production engineering | 46–50 | Reliable jobs, security, tracing and CI gates | Planned |
| 08 — Azure deployment | 51–53 | Cloud demo, monitoring and rollback | Planned |
| 09 — Optional intelligence | 54–57 | Vision, MCP, graph and agent experiments | Optional |
| 10 — Portfolio and evaluation | 58–60 | Final benchmark, demo and case study | Planned |

**Release milestones:** V0.1 — working RAG; V0.2 — engineering intelligence; V0.3 — agent demo; V0.4 — automation demo; V1.0 — deployed, evaluated application. Optional experiments do not block V1.0. The planning estimate is 13 weeks for the core scope at 20–25 hours per week, subject to learning pace and test results.

## Related projects and design references

The project draws architectural inspiration from established tools rather than attempting to reproduce their full feature sets.

| Reference | Relevant design lesson |
| --- | --- |
| [RAGFlow](https://github.com/infiniflow/ragflow) | Document parsing and retrieval workflows |
| [Docling](https://github.com/docling-project/docling) | Structured document conversion |
| [Azure RAG sample](https://github.com/Azure-Samples/azure-search-openai-demo) | Cloud integration and grounded answers |
| [Dify](https://github.com/langgenius/dify) | Application and workflow integration |
| [LangGraph](https://github.com/langchain-ai/langgraph) | Stateful, controlled agent execution |
| [n8n](https://github.com/n8n-io/n8n) | Event-driven business automation |
| [Microsoft GraphRAG](https://github.com/microsoft/graphrag) | Optional graph-based retrieval experiments |

The intended differentiation is a focused combination of bilingual engineering evidence, revision-aware structured data and human-reviewed automation. No comparative performance superiority is claimed.

## About the project

This is an independent AI engineering portfolio project by a recent graduate with Azure AI-103 certification, focused on applying AI agents, prompt engineering and automation to a realistic enterprise problem.

The goal is to demonstrate the full engineering lifecycle: understanding business requirements, implementing reliable software, designing retrieval and agent systems, integrating business workflows, evaluating outcomes and deploying responsibly on Azure.

Planned portfolio evidence includes a reproducible demo, architecture decision records, exported n8n workflows, held-out benchmark results, security test reports and a documented cloud deployment. A demo link and screenshots will be added when they are available.

**Design principle:** retrieve with evidence, reason only when necessary, automate with controls, and measure before making claims.

## License

A repository license has not yet been selected. Third-party software and document datasets remain subject to their respective licenses and usage conditions.
