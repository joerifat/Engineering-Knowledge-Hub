# Engineering Knowledge Hub V2

## 1. Problem Statement

Engineering organizations often manage large collections of technical documents such as equipment manuals, maintenance procedures, safety documents, engineering standards, specifications, and drawings.

Engineers may spend significant time locating the correct information, especially when the required information is distributed across multiple documents, document revisions, or exact engineering identifiers.

The goal of this project is to provide a reliable engineering knowledge system that helps engineers find and verify technical information from authorized company documents.

---

## 2. Target Users

Primary users:

- Maintenance Engineers
- Mechanical Engineers
- Project Engineers
- HSE Engineers

Possible future users:

- Civil Engineers
- Electrical Engineers
- QA/QC Engineers
- Technical Managers

---

## 3. Core Use Cases

### UC-01 — Technical Information Retrieval
An engineer asks a technical question and receives relevant information from the engineering documents.

Priority: MUST

### UC-02 — Multi-Document Information Synthesis
An engineer asks a question whose complete answer requires information from multiple documents.

Priority: SHOULD

### UC-03 — Insufficient Evidence / Abstention
If sufficient supporting information does not exist in the available documents, the system must clearly state that it cannot provide a reliable answer.

Priority: MUST

### UC-04 — Exact Engineering Identifier Search
An engineer searches for exact identifiers such as:

- P-204
- HVAC-01
- API 610
- ASME B31.3
- DN150
- Class 300

Priority: MUST

### UC-05 — Correct Document Revision
The system should use the current approved document revision by default and avoid mixing outdated revisions with active information.

Priority: MUST

### UC-06 — Cross-Language Technical Question Answering
An engineer may ask a question in Arabic while the technical source documents are written in English.

Priority: SHOULD

### UC-07 — Evidence-Backed Technical Answer
Every technical answer should include enough supporting information for the engineer to verify the result.

Expected evidence:

- Source document
- Page number
- Supporting text or evidence

Priority: MUST

### UC-08 — Compare Information Across Document Revisions
An engineer can compare specific information between current and historical document revisions.

Priority: LATER

---

## 4. MVP

The first MVP should allow an engineer to:

1. Search and ask questions about engineering documents.
2. Retrieve relevant technical information.
3. Search exact engineering identifiers.
4. Use the current approved document revision.
5. Receive the source document and page with the answer.
6. Receive supporting evidence.
7. Receive an insufficient-evidence response when the available documents cannot support an answer.

---

## 5. Not Part of the Initial MVP

The following features are intentionally postponed:

- GraphRAG
- Neo4j
- Agentic RAG
- LangGraph
- Multimodal Vision QA
- Historical revision comparison
- Semantic Cache
- Conversation Memory
- Azure production deployment
- Kubernetes

These features may be introduced later when justified by project requirements and evaluation results.

---

## 6. Initial Supported File Type

PDF

Future file types may include:

- DOCX
- TXT
- Markdown
- Excel
- Images

---

## 7. Initial Languages

- English
- Arabic
- Mixed Arabic / English

---

## 8. Acceptance Scenarios

### AS-01
Given an indexed engineering PDF, when an engineer asks a factual question whose answer exists in the document, the system returns the correct information.

### AS-02
The answer includes the source document.

### AS-03
The answer includes the correct page number.

### AS-04
The answer includes supporting evidence.

### AS-05
When the engineer searches for an exact identifier such as P-204, the system retrieves information specifically related to that identifier.

### AS-06
The system does not silently replace P-204 with information belonging to a similar identifier.

### AS-07
When multiple revisions of a document exist, the current approved revision is used by default.

### AS-08
Information from superseded revisions is not mixed into a normal current-document answer.

### AS-09
When sufficient supporting evidence does not exist, the system does not invent an answer.

### AS-10
The system clearly communicates that the available documents contain insufficient evidence.

### AS-11
An Arabic question can retrieve relevant information from an English technical document.

### AS-12
The returned answer remains grounded in the source documents even when the question language differs from the document language.

### AS-13
An engineer can retrieve information from the authorized project documents without manually opening every PDF.

### AS-14
The system preserves the relationship between retrieved information and its original document source.

### AS-15
The system can later be evaluated against a defined set of engineering questions and expected evidence.