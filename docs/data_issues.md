# Data issues log

| # | Issue | Rows affected | Decision | Enforced by |
|---|---|---|---|---|
| 1 | 2021 and 2022 TREC files arrive with different column types (Int32 vs Int64); 2022 judgments not packaged in ir_datasets | 125 patients, 71,226 judgments | Load 2022 from NIST directly; cast both years to one schema before combining | `tidy_patients`, `tidy_judgments` in 01_load_data |
| 2 | Patient IDs repeat across years (both have patient 1) | 125 patients | New key `patient_id` = `year-query_id` | Same cell |
| 3 | Patient notes use clinical shorthand (s/p, RLE, T-L) and contain typos | All 125 | Keep text as-is; the LLM must handle it; track as a failure category later | Error analysis (Week 4) |
