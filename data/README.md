# Engineering document corpus

Step 02 starter selection. The [manifest](corpus_manifest.csv) pins four PDF files by source, edition and SHA-256. PDF page numbers below are one-based file positions. Use the two OSHA downloads and only revision 02 of the synthetic specification for the first demo. Load revision 01 separately for comparison. A publisher may replace a PDF at the same URL; check its SHA-256 before reusing the page labels.

## Sources and rights register

| Source | Provenance and reuse handling |
| --- | --- |
| OSHA 3120, *Control of Hazardous Energy (Lockout/Tagout)* | U.S. Department of Labor, OSHA, revised 2002. Use the dated booklet as a retrieval fixture. The example answer describes this edition. |
| OSHA 3838, Arabic workplace poster | U.S. Department of Labor, OSHA. The downloaded poster bears edition 3838-11R 2026. Its short Arabic text exercises same-language retrieval. |
| SIM-PDS-001, revisions 01 and 02 | Original synthetic Arabic fixtures created for this project. All equipment IDs, intervals and document metadata are fictional. The intervals refer to administrative record reviews. No vendor material was used. |

The OSHA entries link to the publisher's copies. U.S. federal employee works created as part of official duties generally fall under [17 USC §105](https://www.govinfo.gov/link/uscode/17/105) in the United States. That rule does not establish rights to every logo, translated contribution or third-party asset. No separate permissive license was confirmed for the Arabic translation. Keep external files local for source inspection; review applicable rights before redistributing PDFs, reproducing artwork or sending their contents to a hosted model. The synthetic files are included directly for the project demo. No third-party license or project-wide license is asserted for them.

## Development evidence

| Document and PDF page | Example retrieval check | Expected evidence |
| --- | --- | --- |
| OSHA 3120, PDF p. 12 (printed p. 6) | According to the 2002 booklet, how often should energy-control procedures be inspected? | The paragraph under “What are OSHA’s requirements?” specifies at least annually. |
| OSHA 3838, PDF p. 1 | بحسب الملصق، كيف ينبغي تقديم التدريب للموظف؟ | The list of worker rights states that employees can receive training in a way they understand. |
| SIM-PDS-001 R02, PDF p. 1 | كل كام يوم بيتراجع سجل مستندات المضخة P-204؟ | The P-204 row gives 45 days. The adjacent P-205 row gives 60 days. |
| SIM-PDS-001 R02, PDF p. 1 | ما ضغط تشغيل المضخة P-204؟ | Abstain for this fixture. The table gives document review intervals only. |

**Revision ground truth.** Compare the table on page 1 in both synthetic PDFs. The P-204 record-review interval changes from 30 to 45 days. The P-205 value stays at 60 days. These examples are visible development labels. Reserve separate documents and revision pairs for held-out evaluation.

## Remaining Step 02 coverage

The V3 targets are ten manuals, ten specifications, ten procedures, ten synthetic revision pairs, five scanned PDFs and five to ten Arabic documents where available. The poster provides language coverage only. The small collection above supplies one known revision pair and no scanned fixtures. Expand the collection and review provenance and evidence labels before reporting benchmark scores.
