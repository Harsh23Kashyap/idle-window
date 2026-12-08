# Source and reading ledger

Access date: 8 December 2026. Restricted acquisitions and raw source bytes stay private; public links below carry no sharing token.

| Source | Version and coverage | Use |
|---|---|---|
| [UMass CICS profile](https://www.cics.umass.edu/about/directory/vp-nguyen) | Direct live HTML, 161 text lines, read to EOF | Assistant Professor, current professional email, identity and interests |
| [Current homepage](https://people.cs.umass.edu/~phuc/) | Direct live HTML, 539 text lines, read to EOF; older cached extraction also read | Current affiliation, A323 office, selected work; live copy includes two newest preprints omitted by cached extraction |
| [WSSL openings](https://wsslab.org/openings) | Direct live 26-line text and cached 32-line Markdown, both read to EOF | PhD/Postdoc advertisement, publication-reading and pre-application-package requirements; terminal MS opportunity unverified |
| [WSSL publications](https://wsslab.org/publications) | Direct live 316-line text and cached 134-line Markdown, both read to EOF | Research discovery and identity cross-check |
| [HyVox abstract](https://arxiv.org/abs/2611.03735) | 205 text lines, read to EOF; v1 is the only listed submission | Exact version, authors, date and arXiv license route |
| [HyVox PDF](https://arxiv.org/pdf/2611.03735v1) | All 31 pages / 1,757 extracted lines; 31 renders at 1,700 pixels; equations 1–26, Algorithm 1, figures 1–11, tables 1–6, discussion, conclusion and 66 references | Source methods and Table 1b reported measurements; private PDF, link only |
| [First author homepage](https://snehasisaddy.github.io/) | 63 extracted Markdown lines, read to EOF | Official project link and code-discovery route |
| [Authors' HyVox project](https://snehasisaddy.github.io/projects/hyvox/) | Direct live HTML, 209 text lines, all read; complete retained link inventory | Paper and reported-results companion; no verified code/weights link |
| [First author GitHub repositories](https://api.github.com/users/snehasisaddy/repos?per_page=100&type=owner) | All three public repository records inspected | No verified HyVox implementation found in this bounded inventory |

PDF: 2,312,759 bytes; SHA-256 `dfdc529a15379fbf197cecc7508de30c6590eca1e04069bb002146bc4040b0bf`. The arXiv abstract/metadata title uses “towards” while the visible PDF title uses “with Hybrid.” The retained reading copy is v1 submitted 1 November 2026. No appendix follows the references. Poppler emitted a font-type warning; rendered equations/tables were inspected. A linked author-PDF acquisition returned HTTP 404 after the arXiv PDF had succeeded; no absent copy is counted as read.

There is no pinned upstream implementation because no official HyVox release was verified in the inspected sources. No trained weights, audio dataset, simulator or upstream license is assumed available. This locally authored accounting model uses the paper's printed idle-power values, with a conservative printed-precision envelope, and hypothetical transition bounds. Those bounds are not experimental confidence intervals or measured physical limits. See PROTOCOL.md and READING_NOTES.md for the source method, results, assumptions and excluded reproductions.

The original arXiv distribution license does not license this repository to redistribute the source PDF or figures; neither is included. The original code/data authored here have the repository's MIT license. Source figures and the source project design were not copied.
