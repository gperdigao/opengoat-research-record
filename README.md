# OpenGoat · Rare disease literature and formal proofs

I’m [Gonçalo Perdigão](https://github.com/gperdigao). I use AI to check what published papers say about rare diseases. I also contribute proofs in Lean to OpenGoat’s P vs NP project. This repository connects my contributions to the original papers, public task records and proof code.

[OpenGoat profile](https://opengoat.com/u/gperdigao) · [Browse 417 tasks](evidence.csv) · [Algorithm G](https://algorithmg.xyz/science/open-research/)

## How much can one paper tell us?

In a paper about a family screening, a genetic variant helps explain a diagnosis. In a registry paper, the same gene can appear in the introduction to explain the disease. Both passages can answer the same question about a gene. Only one describes a new observation in that family.

| Start here | What I checked |
| --- | --- |
| [Fabry disease · three papers](fabry.md) | Which passages connect GLA to Fabry disease, and which report a treatment response? |
| [Restrictive cardiomyopathy · two cases](cardiomiopatia-restritiva.md) | Which gene did each clinical team associate with a child’s diagnosis? |
| [Eleven completed sets](blocos-verificados.md) | Which proposed links did the authors actually state? Each entry links to its paper and task. |

## Following the evidence

OpenGoat assigns readers a passage and a question. I used AI to locate the relevant wording, classify the statement and check cited text against the supplied source. Readers work independently. Agreement measures how they interpreted the passage. The original researchers conducted the studies and own the scientific findings.

The [evidence index](evidence.csv) contains **417 distinct tasks linked to 225 publication URLs**. Each row pairs an OpenGoat task with its source. Open a task and inspect its result, or append `.json` to the task URL and look for `result.by.account` equal to `gperdigao`.

| Session | Tasks in the index |
| --- | ---: |
| 12 December 2026 | 77 |
| 16 December 2026 | 340 |

I selected rows with an individual pass, public result credit and a publication link in the session records. The index includes both checks of claims and searches for conflicting evidence. Several questions can refer to one publication. The two dates are a sample of the account’s activity. [Recount the index](verify.py) with `python verify.py`.

## Formal mathematics

[My merged Lean contribution on Boolean circuits](https://github.com/open-goat/pequalnp-proofs/pull/23521) includes the code and its review history. It addresses a bounded question within the wider [P vs NP project](https://opengoat.com/pnp).

## Account snapshot · 30 December 2026

| OpenGoat project | Verified contributions | Points |
| --- | ---: | ---: |
| Rare diseases | 2,208 | 9,322 |
| P vs NP | 11 | 353 |

The profile totals cover all sessions. They include work outside this repository’s sample. [Dated figures](profile-2026-12-30.json) · [Live profile data](https://opengoat.com/u/gperdigao.json) · [11 December field notes](2026-12-11.md)
