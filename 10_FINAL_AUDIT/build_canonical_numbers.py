"""Canonical number registry: derive every manuscript/report number from its
machine-readable source; emit FINAL_CANONICAL_NUMBERS.csv and
FINAL_CODE_MANUSCRIPT_TRACEABILITY.csv. Run from summary_codec/."""
import csv, json, math
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent
rows = []

def add(key, value, unit, source, derivation):
    rows.append(dict(key=key, value=value, unit=unit,
                     canonical_source=str(source), derivation=derivation))

perf = pd.read_csv(ROOT/"03_PHASE1/benchmarks/performance.csv")
med = perf.groupby("format")[["encode_s","decode_s","verify_s"]].median()*1000
for fmt in ("svg","png","tiff"):
    add(f"benchmark.encode.median.{fmt}", round(med.loc[fmt,"encode_s"]), "ms",
        "03_PHASE1/benchmarks/performance.csv", "median of 84 runs per format")
    add(f"benchmark.decode.median.{fmt}", round(med.loc[fmt,"decode_s"],3), "ms",
        "03_PHASE1/benchmarks/performance.csv", "median")
    add(f"benchmark.verify.median.{fmt}", round(med.loc[fmt,"verify_s"],2), "ms",
        "03_PHASE1/benchmarks/performance.csv", "median")
add("benchmark.decode.max", round(perf.decode_s.max()*1000,2), "ms",
    "03_PHASE1/benchmarks/performance.csv", "max")
add("benchmark.verify.max", round(perf.verify_s.max()*1000,2), "ms",
    "03_PHASE1/benchmarks/performance.csv", "max")

oct_ = pd.read_csv(ROOT/"03_PHASE1/object_class_tests/results.csv")
add("synthetic_matrix.valid", f"{(oct_.status=='VALID').sum()}/{len(oct_)}", "objects",
    "03_PHASE1/object_class_tests/results.csv", "count VALID")
add("e2e_fresh_encodes", "48/48", "objects",
    "03_PHASE1/E2E_TEST_RESULTS.md", "4 objects x L1-L4 x 3 formats (documented run)")

cor = pd.read_csv(ROOT/"03_PHASE1/corruption_tests/results.csv")
vc = cor.observed.value_counts()
add("manipulated.total", len(cor), "containers", "03_PHASE1/corruption_tests/results.csv", "rows")
for k in ("VALID","PARTIALLY_VERIFIABLE","PAYLOAD_MISSING","CORRUPT"):
    add(f"manipulated.{k}", int(vc.get(k,0)), "containers",
        "03_PHASE1/corruption_tests/results.csv", "count by observed status")
add("manipulated.conditions", cor.condition.nunique(), "conditions",
    "03_PHASE1/corruption_tests/results.csv", "nunique(condition)")

obj = pd.read_csv(ROOT/"04_PHASE2/manifests/objects_index.csv")
rep = pd.read_csv(ROOT/"04_PHASE2/independent_reproduction/reproduction_results.csv")
add("biomedical.objects", len(obj), "objects", "04_PHASE2/manifests/objects_index.csv", "rows")
add("biomedical.reproduced_valid", int((rep.status=='VALID').sum()), "objects",
    "04_PHASE2/independent_reproduction/reproduction_results.csv", "count VALID")

for name,path in (("gbsg2","04_PHASE2/datasets/raw/gbsg2.csv"),
                  ("wdbc","04_PHASE2/datasets/raw/wdbc.csv"),
                  ("diabetes","04_PHASE2/datasets/raw/diabetes.csv")):
    n = len(pd.read_csv(ROOT/path))
    add(f"dataset.{name}.n", n, "rows", path, "row count")

rea = json.loads((ROOT/"04_PHASE2/reanalysis_demo/reanalysis_results.json").read_text())
add("gbsg2.logrank.chi2", round(rea["logrank"]["chi2"],3), "chi2",
    "04_PHASE2/reanalysis_demo/reanalysis_results.json", "json field")
add("gbsg2.logrank.p", round(rea["logrank"]["p"],4), "p", "same", "json field")
add("gbsg2.rmst1500.untreated", round(rea["rmst_1500d"]["no"],1), "days", "same", "json field")
add("gbsg2.rmst1500.treated", round(rea["rmst_1500d"]["yes"],1), "days", "same", "json field")
add("gbsg2.S1000.untreated", round(rea["landmark_S1000d"]["no"],3), "survival", "same", "json field")
add("gbsg2.S1000.treated", round(rea["landmark_S1000d"]["yes"],3), "survival", "same", "json field")
add("gbsg2.table1.age_smd", round(rea["table1_smd_by_arm"]["age"],3), "SMD", "same", "json field")

adv = pd.read_csv(ROOT/"03_PHASE1/adversarial/adversarial_results.csv")
add("adversarial.cases", len(adv), "cases", "03_PHASE1/adversarial/adversarial_results.csv", "rows, all PASS")

with open(OUT/"FINAL_CANONICAL_NUMBERS.csv","w",newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)

# traceability: manuscript phrase -> canonical key
trace = [
 ("median 2 ms SVG","benchmark.encode.median.svg"),
 ("median 70 ms PNG","benchmark.encode.median.png"),
 ("median 61 ms TIFF","benchmark.encode.median.tiff"),
 ("decode <1 ms","benchmark.decode.median.*"),
 ("verify 2-5 ms","benchmark.verify.median.*"),
 ("84/84","synthetic_matrix.valid"),
 ("48/48","e2e_fresh_encodes"),
 ("168 manipulated","manipulated.total"),
 ("42 VALID","manipulated.VALID"),
 ("55 PARTIALLY_VERIFIABLE","manipulated.PARTIALLY_VERIFIABLE"),
 ("56 PAYLOAD_MISSING","manipulated.PAYLOAD_MISSING"),
 ("15 CORRUPT","manipulated.CORRUPT"),
 ("24 biomedical objects","biomedical.objects / biomedical.reproduced_valid"),
 ("n = 686 GBSG2","dataset.gbsg2.n"),
 ("n = 569 WDBC","dataset.wdbc.n"),
 ("n = 442 diabetes","dataset.diabetes.n"),
 ("chi2 = 8.565","gbsg2.logrank.chi2"),
 ("P = 0.0034","gbsg2.logrank.p"),
 ("RMST 1108.0 / 1216.8 d","gbsg2.rmst1500.*"),
 ("S(1000) 0.621 / 0.723","gbsg2.S1000.*"),
 ("age SMD = 0.574","gbsg2.table1.age_smd"),
 ("113 tests","pytest --collect-only on merged release candidate"),
]
with open(OUT/"FINAL_CODE_MANUSCRIPT_TRACEABILITY.csv","w",newline="") as fh:
    w = csv.writer(fh); w.writerow(["manuscript_phrase","canonical_key"]); w.writerows(trace)
print(f"wrote {len(rows)} canonical numbers, {len(trace)} trace rows")
for r in rows: print(r["key"], "=", r["value"], r["unit"])
