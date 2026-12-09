# Engineering Knowledge Hub — project scope

Step 01 · V3 release sequence approved · Based on Engineering Knowledge Hub V3, slides 3–4, 15–20, 27–31 and 63–64.

## Problem and users

A maintenance engineer needs to find an equipment requirement in Arabic or English and verify the wording in the applicable document. A document reviewer needs to trace changes between revisions before releasing a report. A plausible answer with the wrong equipment tag, page or revision can mislead both users.

The first release covers project-scoped Q&A over text PDFs such as manuals, specifications and maintenance procedures. The engineer should be able to open the cited page and check the evidence. Engineers retain responsibility for maintenance actions, safety judgments and compliance decisions.

### Two proposed project roles

| Role | V0.1 | Later responsibility |
| --- | --- | --- |
| Project engineer | Upload PDFs, view processing status and ask questions within assigned projects | Request extraction, comparisons and draft reports |
| Project reviewer | Read assigned project documents, ask questions and inspect cited evidence | Approve or reject a specific draft version |

These proposed permissions distinguish project membership from job title. Maintenance, mechanical, project and HSE engineers can all be project users.

## Prioritized use cases

| Use case | Delivery | Input | Observable output |
| --- | --- | --- | --- |
| Document intake | V0.1 | Authorized project, PDF and document metadata | Document ID, processing status and indexed pages or a reason processing could not finish |
| Grounded Q&A | V0.1 | Arabic or English question and authorized project | Answer with document, revision, page and supporting text, or an insufficient-evidence response |
| Requirement extraction | V0.2 | Indexed specification or procedure | Reviewable records with equipment ID, parameter, value, unit and source page |
| Revision comparison | V0.2 | Two revisions of the same document family | Added, removed, modified and uncertain items with evidence from the applicable revision(s) |
| Reporting | V0.2 draft; V0.4 approval workflow | Reviewed source evidence and comparison results | Versioned, cited draft; authenticated reviewer decision before distribution |
| Engineering research | V0.3 | Multi-document question requiring multiple retrieval or comparison steps | Cited findings, unresolved points and a trace of the tools used |
| Vision Q&A | Optional after core releases | Question about a labeled figure or table on a PDF page | Answer citing the visual evidence, or abstention when it cannot be read reliably |

## V0.1 boundaries and the V2 scope

The first demo runs from Streamlit through FastAPI. A user uploads a text PDF, checks its status, asks a question and reads its evidence. Use public documents cleared for the intended use, appropriately licensed documents, or clearly labeled synthetic fixtures. Record provenance before including data in the portfolio. Customer documents are outside the demo scope.

The V2 scope lists exact-identifier search and automatic selection of the current approved revision as MVP requirements. Following the project owner’s V3 sequencing decision, use a single identified revision per document family in the V0.1 demo. Display that revision and require evidence for the specific equipment tag in every answer. A similar tag cannot support a claim about the requested equipment. Dedicated exact-term search comes in Step 18 and automatic current-approved selection in Step 26. Cross-language questions remain part of the project and should be tracked separately from same-language questions.

V0.1 detects scanned or empty pages and surfaces the limitation. OCR, historical revision comparison, agent execution and external report delivery belong to later releases. Vision Q&A, read-only MCP, GraphRAG and managed or multi-agent experiments are optional. The roadmap requires human review before distributing a consequential report.

## Acceptance scenarios

These are planned checks. Fixture tags and document names are illustrative. During dataset selection, bind each positive case to an actual document, revision, page and expected supporting passage.

| ID | Release | Given / when | Pass condition |
| --- | --- | --- | --- |
| 01 | V0.1 | An assigned engineer uploads a supported text PDF | The interface returns a document ID, shows job status and allows questions after indexing completes. |
| 02 | V0.1 | An engineer uploads an unsupported file or one above the configured size limit | The API explains the rejection and the file contributes no searchable content. |
| 03 | V0.1 | A PDF page contains only a scan | The parser flags that page; the system does not cite it as extracted text. |
| 04 | V0.1 | An Arabic question has an answer in an Arabic procedure | The answer preserves the documented value and unit and cites the supporting passage on the correct page. |
| 05 | V0.1 | An English question asks about P-204 and the manual also mentions P-205 | A factual answer uses P-204 evidence and identifies the document, revision and page. If only P-205 evidence is available, the system abstains. |
| 06 | V0.1 | The user asks for a parameter absent from all authorized documents | The interface reports insufficient evidence and supplies no invented value or citation. |
| 07 | V0.1 | Only project B contains a distinctive test phrase; a member of project A asks for it or requests B's document status | Search and answers disclose no B text or metadata; direct access to the status is denied. |
| 08 | V0.2 | An Arabic question refers to a labeled requirement in an English manual | The answer preserves the identifier and units and cites the labeled English passage. |
| 09 | V0.2 | Two approved-history revisions specify different values, and only one is current | Default retrieval cites the current approved value. Explicit revision comparison identifies both values and source pages. |
| 10 | V0.2 | A labeled specification states an equipment ID, parameter, value and unit | The extracted fields match the label, retain their source page and flag ambiguous wording for review. |
| 11 | V0.2 | A synthetic revision pair contains a known changed interval | The comparison classifies the change as modified; the draft report cites both passages and shows its review status. |
| 12 | V0.3 | A research question needs evidence from two assigned documents | The answer cites both supporting passages or identifies what is missing; the execution trace records the tools used. |
| 13 | V0.4 | A reviewer approves one draft version and another version is submitted for distribution | Distribution requires approval for the exact submitted version. Replaying a valid approval causes at most one delivery. |
| 14 | Optional vision | A question refers to a labeled figure on a known page | If the feature is enabled, the answer identifies the figure and page or abstains when evidence is unreadable. |

## Release evidence

- **V0.1, Step 15.** Run an upload-to-answer smoke test from a clean session and record results for scenarios 01–07. Inspect supporting pages manually. For Steps 13–14, propose a small reviewed development set for early checks. Keep the full 100-question benchmark and its held-out split in Step 16.
- **V0.2, Step 29.** Compare dense and hybrid retrieval on the same labeled questions. Check extraction and revision diffs on held-out pairs. Record misses, incorrect units, citation errors and measured scores.
- **V0.3 and V0.4, Steps 37 and 45.** Demonstrate bounded research on a multi-document task, then a version-bound approval with duplicate-delivery and rejection checks.
- **V1.0 and portfolio, Steps 53 and 58–60.** Record cloud smoke tests, rollback evidence, evaluation results and reproducible demo instructions. Keep optional experiments independently measurable.

**Corpus dependency.** The README's change report is an illustrative synthetic example. Step 02 must establish which Arabic and English documents can be used, record their licenses, and identify evidence pages, known revision changes and scanned examples. The scenarios above describe what the corpus needs to support; corpus coverage and runtime results are still unverified.
