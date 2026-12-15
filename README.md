# TrialMatch

Matches patient summaries to clinical trials. An LLM checks each eligibility criterion with quoted evidence, rules enforce hard limits (age, sex), and results are scored against NIST TREC Clinical Trials expert judgments.

**Status:** in progress (Week 1: data ingestion)

## Stack
Google Colab (free T4) · Polars · DuckDB · open-source LLM via Ollama · BM25 + embeddings · Streamlit
