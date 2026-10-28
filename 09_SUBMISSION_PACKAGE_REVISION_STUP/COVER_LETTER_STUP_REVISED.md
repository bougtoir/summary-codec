Dear Editors,

This paper changes the status of a scientific figure or table from a
terminal display into an object with an explicit, independently
testable recovery contract. I am submitting "Summary Codec enables
selectively recoverable and verifiable scientific figures and tables"
for consideration as an Article in Nature Methods.

I introduce the **Scientific Traceability and Usability Protocol
(STUP)**, implemented within Summary Codec, to make recoverability
claims operational rather than rhetorical. Under STUP, each declared
recoverability level (L0–L4) maps to a mandatory machine-verifiable
validation contract, and verification yields an explicit status. This
is not data embedding, not metadata, not generic provenance, and not
compression — it is the missing contract layer that none of those
provide.

The demonstration I would put in front of any skeptic: I edited a
displayed value inside a validly signed object, recomputed both
hashes, substituted a fresh key and re-signed it — every cryptographic
check passes, and STUP still catches it as SEMANTIC_MISMATCH (15/15),
because the contract recomputes the visible result from the payload.
A signed figure can still be scientifically inconsistent; STUP is
designed to detect that distinction. Equally, forged recovery-level
declarations — an L3 object stripped of its secondary-query data, or
an L4 object whose canonical dataset fails hash reconstruction — are
rejected as LEVEL_NOT_SATISFIED (12/12). The level is an enforced
property, not a label.

The validation is deliberately adversarial: 84/84 encodings verified
across five object classes and three formats (SVG, PNG, TIFF) from one
shared core; all 168 post-signing manipulated containers correctly
classified with zero silent acceptance; 101/101 tests pass; and 24/24
biomedical objects — from the GBSG2 trial cohort, WDBC and the Efron
diabetes set — were independently reproduced and reanalyzed on a clean
machine. From the published Kaplan–Meier figure alone, a reader
recovers a log-rank comparison, restricted mean survival time and
landmark survival never needed to draw the figure.

Why Nature Methods: this is a method for scientific publishing itself.
It gives authors, journals and readers a testable answer to "what can
be recovered from this result?", and it complements — rather than
competes with — FAIR infrastructure, repositories and C2PA
provenance. The manuscript states its boundaries plainly: STUP makes
declared recoverability and post-signing consistency independently
testable; it cannot establish that source data were truthful before
signing, and it does not detect pre-signing fabrication.

Disclosures: (i) no related manuscript is under consideration or in
press elsewhere on this system; (ii) I have had no prior discussion
with a Nature Methods editor about this work; (iii) every number in
the manuscript is produced by the frozen, documented pipelines in the
submission's reproducibility bundle and is independently rerunnable
from the public repository (summarycodec v0.1.0, MIT license).

I have not suggested specific reviewers, but I would value assessment
by researchers in reproducible-research infrastructure, scientific
image integrity and digital publishing standards.

The package contains the manuscript (~1,850 words, six display items,
25 references), cover materials, Extended Data, Supplementary
Information and the reproducibility bundle.

Thank you for considering this work. The claim is that anyone can
check it — and I am glad to be held to that.

Yours sincerely,

Tatsuki Onishi
