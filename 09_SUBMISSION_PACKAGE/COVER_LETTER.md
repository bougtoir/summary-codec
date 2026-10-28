Dear Editors,

I am submitting "Summary Codec: machine-verifiable recoverability for
scientific figures and tables" for consideration as an Article in Nature
Methods.

I want to be direct about what this paper is. It is not another
container format, not another embedding trick, and not another call to
share data. Summary Codec is a *standard*: a published figure or table
declares what may be recovered from it — visual integrity only, the
displayed values, the ability to re-run the published analysis, a
prespecified family of secondary analyses, or byte-identical dataset
recovery — and that declaration becomes a machine-verifiable contract.
Verification recomputes the visible result from the embedded payload. I
believe this is the first recoverability framework in which a declared
level carries explicit, enforceable scientific guarantees that a stranger
can test from the published object alone.

The result I would show an editor first is the forgery experiment. I
edited a displayed value inside a validly signed object, recomputed both
hashes, substituted a fresh key and re-signed it — so every
cryptographic check passes. Verification returns SEMANTIC_MISMATCH,
because the contract recomputes the visible result rather than trusting
the signature. Cryptographic validity and semantic validity are
independent properties, and 15/15 such forgeries were caught. Equally, a
forged recovery-level declaration — an L3 object with its secondary
data stripped, or an L4 object whose canonical dataset no longer hashes
correctly — is rejected as LEVEL_NOT_SATISFIED (12/12). The level is an
enforced property, not a label.

The validation is deliberately adversarial throughout: 84/84 encodings
verified across five object classes and three formats (SVG, PNG, TIFF)
with one shared core; all 168 manipulated containers were correctly
classified with zero silent acceptance; and 24/24 real biomedical objects
— built from the GBSG2 trial cohort, the WDBC cytology set and the
Efron diabetes cohort — were independently reproduced and reanalyzed on
a clean machine. From the published Kaplan–Meier figure alone, a reader
recovers a log-rank comparison, restricted mean survival time, landmark
survival and subgroup balance statistics that were never needed to draw
the figure — post-publication reuse without author contact.

Why Nature Methods. This is a method for scientific publishing itself: it
gives authors, journals and readers a testable answer to "what can be
recovered from this result?" for exactly the results a methods reader
produces. The work complements rather than competes with FAIR
infrastructure, repositories and C2PA provenance, and the manuscript
states those boundaries plainly — including an honest limitation
(naive editor re-saves strip raster envelopes, which is detected rather
than silent) that future pipelines must address.

I confirm the following disclosures: (i) no related manuscript by me is
under consideration or in press elsewhere on this system; (ii) I have had
no prior discussion with a Nature Methods editor about this work;
(iii) all experiments and test results reported were produced by the
documented, frozen pipelines included in the submission's reproducibility
bundle, with every number independently rerunnable from the public
repository; (iv) I suggest the manuscript be handled as a methods/tools
paper on research infrastructure.

Suggested reviewers: I have not suggested specific reviewers in this
letter, but I would value assessment by researchers in reproducible
research infrastructure, scientific image integrity, and digital
publishing standards; I would ask the editors to avoid reviewers whose
assessments would hinge on treating this as a data-embedding or
compression paper, which it is not.

The manuscript is approximately 3,400 words of main text with six
display items, an unreferenced 149-word abstract, 25 references, full
Online Methods, Data and Code Availability statements, Extended Data
and Supplementary Information, and a reproducibility bundle containing
the frozen test evidence, exact commands and environment lockfile.
The software is released under the MIT license at release v0.1.0.

Thank you for considering this work. I would be glad to provide the
verification pipeline live — the claim is that anyone can check it, and
I am happy to be held to that.

Yours sincerely,

Tatsuki Onishi
