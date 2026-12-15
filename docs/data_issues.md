# Data issues log

| # | Issue | Rows affected | Decision | Enforced by |
|---|---|---|---|---|
| 1 | 2021 and 2022 TREC files arrive with different column types (Int32 vs Int64); 2022 judgments not packaged in ir_datasets | 125 patients, 71,226 judgments | Load 2022 from NIST directly; cast both years to one schema before combining | `tidy_patients`, `tidy_judgments` in 01_load_data |
| 2 | Patient IDs repeat across years (both have patient 1) | 125 patients | New key `patient_id` = `year-query_id` | Same cell |
| 3 | Patient notes use clinical shorthand (s/p, RLE, T-L) and contain typos | All 125 | Keep text as-is; the LLM must handle it; track as a failure category later | Error analysis (Week 4) |
| 4 | Trials with empty eligibility text | 932 of 375,580 (0.25%) | Can't be LLM-checked; fall back to title/condition match and flag as 'unknown' | Check in Week 2 cleaning |
| 5 | Collection is a 2021-04-27 snapshot; live ClinicalTrials.gov records may have changed since | All trials | Use the snapshot for matching evaluation; use live API only for the extraction answer key, comparing text and fields from the same API call | Step 3 |
| 6 | 11 judged NCT IDs were merged into newer records; 4 were removed from the registry | 15 of 48,714 | Resolved 11 via the API's `nctIdAliases` field (saved to interim/nct_aliases.parquet), e.g. NCT01347970 → NCT02717507; excluded the 4 removed IDs from the extraction answer key | Alias check in 01_load_data |
| 7 | Ages stored as text in several units (Hours to Years); missing max_age in 22,606 trials and missing min_age in 4,261 | 48,710 trials | Convert to years with a tested parser; missing = no limit, not unknown | `src/ages.py` + tests |
| 8 | Placeholder max ages (100/110/120/200 Years) used to mean 'no upper limit' | 980 trials | Treat max age >= 100 as no limit | `max_age_limit()` + tests |
| 9 | Newborn trials use minute-level ages ('10 Minutes'); rounding to 4 decimals turned them into 0 | 11 trials | Don't round converted ages; regression test added | `test_minutes_are_not_rounded_to_zero` |
