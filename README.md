# TrialMatch

Matches patient summaries to clinical trials. An LLM checks each eligibility criterion with quoted evidence, rules enforce hard limits (age, sex), and results are scored against NIST TREC Clinical Trials expert judgments.

**Status:** in progress. Data ingestion done: 375,580 trials, 125 patients and 71,226 expert judgments; answer key built for 48,710 trials; 9 data issues found and fixed ([log](docs/data_issues.md)).

## Stack
Google Colab (free T4) · Polars · DuckDB · open-source LLM via Ollama · BM25 + embeddings · Streamlit
