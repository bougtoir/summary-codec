# Generative AI Use Declaration Audit — Elsevier / JBI 2026 Policy

- **Policy verified:** Elsevier *Generative AI policies for journals* (`https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals`, archived in `RAW_GUIDELINES/elsevier_genai_policy_journals_2026-12-17.txt`) and JBI *Guide for Authors* (`Declaration of generative AI use`).

## Compliance Checklist
1. **Separate declaration section immediately before References:** YES — exact Elsevier section title:
   `Declaration of generative AI and AI-assisted technologies in the manuscript preparation process`
2. **Accurate disclosure of manuscript-preparation tools:** YES — discloses ChatGPT (OpenAI) for manuscript organization, editing, methodological critique, and language refinement, and Devin (Cognition AI) for manuscript formatting and package assembly.
3. **Research/software coding AI disclosure in Methods (Elsevier "Disclosing the use of AI tools in research methods"):** YES — Section 3.8 (*Software implementation, statistical calculations, and AI-assisted development*) explicitly discloses that Devin (Cognition AI) assisted with software implementation, test scaffolding, and figure-export scripting, while all code, tests, and quantitative results were executed deterministically, inspected, and verified by the sole human author.
4. **No AI listed or cited as author:** YES — sole human author (Tatsuki Onishi).
5. **Graphical abstract & figures:** YES — all figures (Figs. 1–6, Supplementary Figs. S1–S3) and the Graphical Abstract are generated deterministically from Python/matplotlib code (`make_figures.py`, `make_extended_data.py`, `GRAPHICAL_ABSTRACT_SOURCE.py`). Zero general-purpose generative AI image tools were used.
6. **Human oversight and full accountability stated:** YES — explicitly stated in the declaration.

## Verbatim Manuscript Declaration Text (placed immediately before References)
> **Declaration of generative AI and AI-assisted technologies in the manuscript preparation process**
>
> During the preparation of this work, I used ChatGPT (OpenAI) to assist with manuscript organization, methodological critique, editing, and language refinement, and Devin (Cognition AI) to assist with software implementation, test automation, and submission-package formatting (as further described in Section 3.8). After using these tools, I reviewed, tested, and edited the content as needed and take full responsibility for the content of the published article.
