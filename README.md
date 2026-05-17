# VedRAG

## Sanskrit Semantic Retrieval-Augmented Generation Engine

VedRAG is a CPU-optimized Sanskrit Retrieval-Augmented Generation (RAG) system designed for intelligent querying, retrieval, and reasoning over Sanskrit literature and documents.

The system combines:

* Sanskrit-aware preprocessing
* Hybrid semantic retrieval
* Transliteration support
* Knowledge-enhanced reranking
* Quantized local LLM inference

to provide accurate and context-aware Sanskrit question answering.

---

# Table of Contents

1. Overview
2. Features
3. System Architecture
4. Repository Structure
5. Dataset
6. Sanskrit Processing Pipeline
7. Retrieval Architecture
8. LLM Integration
9. CPU Optimization
10. Installation
11. Running the Project
12. Example Queries
13. Evaluation Metrics
14. Benchmarking
15. Future Improvements
16. Contributors
17. License

---

# 1. Overview

VedRAG is an advanced Retrieval-Augmented Generation (RAG) framework built specifically for Sanskrit documents.

Unlike traditional RAG systems, VedRAG incorporates:

* Sanskrit linguistic normalization
* Transliteration-aware retrieval
* Hybrid semantic + keyword search
* Cross-encoder reranking
* Citation-aware answer generation

The system is optimized for:

* CPU-only inference
* Lightweight deployment
* Modular architecture
* Accurate retrieval over Indic-language corpora

---

# 2. Features

## Sanskrit-Aware NLP

* Devanagari normalization
* Transliteration handling
* Sandhi-aware processing
* Story/shloka segmentation

## Hybrid Retrieval

* FAISS semantic retrieval
* BM25 keyword retrieval
* Score fusion architecture

## Intelligent Reranking

* Cross-encoder reranking
* Context prioritization
* Duplicate suppression

## CPU-Optimized LLM Inference

* GGUF quantized models
* llama.cpp backend
* Lightweight execution

## Citation-Aware Generation

* Source references
* Chunk tracing
* Context-grounded responses

## Streamlit UI

* Interactive query interface
* Retrieval visualization
* Generated answer display

---

# 3. System Architecture

```text
                    ┌─────────────────────────┐
                    │   Sanskrit Documents    │
                    │ (.docx / .pdf / .txt)  │
                    └────────────┬────────────┘
                                 │
                                 ▼
                  ┌───────────────────────────┐
                  │     Document Ingestion    │
                  │  DOCX / PDF / TXT Loader  │
                  └────────────┬──────────────┘
                               │
                               ▼
                ┌──────────────────────────────┐
                │ Sanskrit Preprocessing Layer │
                │------------------------------│
                │ • Unicode Normalization      │
                │ • Transliteration Handling   │
                │ • Sandhi Splitting           │
                │ • Shloka Segmentation        │
                │ • Noise Removal              │
                └────────────┬─────────────────┘
                             │
                             ▼
                ┌──────────────────────────────┐
                │ Semantic Chunking Engine     │
                │ Metadata + Context Creation  │
                └────────────┬─────────────────┘
                             │
           ┌─────────────────┴──────────────────┐
           ▼                                    ▼
┌───────────────────────┐         ┌────────────────────────┐
│   Embedding Pipeline  │         │   Keyword Indexing     │
│-----------------------│         │------------------------│
│ IndicBERT             │         │ BM25 / TF-IDF          │
│ multilingual-e5       │         │ Sanskrit Tokens        │
│ MiniLM                │         │ Root-word Matching     │
└────────────┬──────────┘         └────────────┬───────────┘
             │                                 │
             ▼                                 ▼
      ┌────────────────────────────────────────────┐
      │          Hybrid Retrieval Engine           │
      │--------------------------------------------│
      │ Semantic Score + Keyword Score Fusion      │
      └────────────────────┬───────────────────────┘
                           │
                           ▼
                ┌─────────────────────────┐
                │     Reranking Layer     │
                │ Cross Encoder Ranking   │
                └────────────┬────────────┘
                             │
                             ▼
               ┌─────────────────────────────┐
               │ Knowledge Graph Expansion   │
               │ Entity Relationship Search  │
               └────────────┬────────────────┘
                            │
                            ▼
               ┌─────────────────────────────┐
               │ Context Compression Engine  │
               │ Deduplication + Summaries   │
               └────────────┬────────────────┘
                            │
                            ▼
               ┌─────────────────────────────┐
               │ CPU Quantized LLM Generator │
               │ TinyLlama / Phi-2 / Gemma   │
               └────────────┬────────────────┘
                            │
                            ▼
               ┌─────────────────────────────┐
               │ Citation-Aware Sanskrit QA  │
               │ Answer + Source References  │
               └─────────────────────────────┘
```

---

# 4. Repository Structure

```text
RAG_Sanskrit_<YourName>/
│
├── README.md
│
├── code/
│   │
│   ├── app.py
│   ├── config.py
│   ├── requirements.txt
│   │
│   ├── ingestion/
│   ├── preprocessing/
│   ├── embeddings/
│   ├── retrieval/
│   ├── generator/
│   ├── graph/
│   ├── evaluation/
│   └── utils/
│
├── data/
│   │
│   ├── raw/
│   ├── processed/
│   └── vectorstore/
│
├── report/
│   ├── figures/
│   └── final_report.pdf
│
└── demo/
```

---

# 5. Dataset

The project uses Sanskrit textual corpora in:

* `.docx`
* `.pdf`
* `.txt`

formats.

Example dataset:

```text
data/raw/Rag-docs.docx
```

The uploaded corpus contains:

* Sanskrit prose
* moral stories
* classical narratives
* transliterated commentary
* multilingual annotations

---

# 6. Sanskrit Processing Pipeline

VedRAG performs multiple Sanskrit-specific preprocessing steps:

## Unicode Normalization

Normalizes Devanagari Unicode representations.

## Transliteration Handling

Supports:

* IAST
* ITRANS
* Hinglish-style Sanskrit queries

Example:

```text
karma yoga kya hai
```

→ internally normalized for retrieval.

## Semantic Chunking

Chunks documents using:

* paragraph boundaries
* story boundaries
* semantic continuity

instead of naïve character chunking.

## Metadata Extraction

Each chunk stores:

```json
{
  "title": "चतुरस्य कालीदासस्य",
  "source": "Rag-docs.docx",
  "language": "Sanskrit",
  "chunk_id": 12
}
```

---

# 7. Retrieval Architecture

VedRAG uses a hybrid retrieval pipeline.

## Semantic Retrieval

Powered by:

* SentenceTransformers
* FAISS vector search

## Keyword Retrieval

Powered by:

* BM25
* token matching
* Sanskrit keyword scoring

## Hybrid Fusion

Final retrieval score:

```text
Final Score =
Semantic Similarity
+
Keyword Relevance
```

## Reranking

Retrieved chunks are reranked using:

```text
cross-encoder/ms-marco-MiniLM-L-6-v2
```

This significantly improves retrieval precision.

---

# 8. LLM Integration

VedRAG supports CPU-based local LLM inference.

## Recommended Models

| Model          | Purpose               |
| -------------- | --------------------- |
| TinyLlama 1.1B | Ultra-lightweight     |
| Phi-2          | Better reasoning      |
| Gemma 2B       | Balanced multilingual |
| Qwen2 1.5B     | Indic-friendly        |

## Inference Backend

```text
llama.cpp
```

## Quantization

Recommended:

```text
Q4_K_M GGUF
```

This minimizes:

* RAM usage
* CPU load
* latency

---

# 9. CPU Optimization

The system is designed specifically for CPU-only execution.

## Optimization Strategies

* GGUF quantized models
* lightweight embeddings
* caching
* chunk compression
* retrieval pruning
* reduced context windows

## Advantages

* No GPU required
* Low memory footprint
* Faster inference
* Portable deployment

---

# 10. Installation

## Clone Repository

```bash
git clone <repository-url>
cd RAG_Sanskrit_<YourName>
```

## Create Virtual Environment

```bash
python -m venv venv
```

### Linux / macOS

```bash
source venv/bin/activate
```

### Windows

```bash
venv\\Scripts\\activate
```

## Install Dependencies

```bash
pip install -r code/requirements.txt
```

---

# 11. Running the Project

## Step 1 — Add Sanskrit Documents

Place documents inside:

```text
data/raw/
```

Example:

```text
data/raw/Rag-docs.docx
```

---

## Step 2 — Build Vector Index

```bash
python code/ingestion/docx_loader.py
```

---

## Step 3 — Launch Streamlit

```bash
streamlit run code/app.py
```

---

# 12. Example Queries

## Sanskrit Queries

```text
कर्मयोगस्य अर्थः कः ?
```

```text
घण्टाकर्णः कः आसीत् ?
```

```text
मूर्खभृत्यस्य कथा कथय ।
```

---

## English Queries

```text
Who was Kalidasa?
```

```text
Explain the moral of the story.
```

---

## Transliteration Queries

```text
karma yoga kya hai
```

```text
kalidasa kah tha
```

---

# 13. Evaluation Metrics

The system is evaluated using:

| Metric              | Description                      |
| ------------------- | -------------------------------- |
| Retrieval Precision | Relevance of retrieved chunks    |
| Latency             | CPU inference time               |
| Response Quality    | Coherence and factual grounding  |
| Memory Usage        | CPU/RAM efficiency               |
| Context Accuracy    | Faithfulness to source documents |

---

# 14. Benchmarking

Benchmarking includes:

* retrieval speed
* embedding latency
* generation latency
* reranking efficiency

Example:

```text
Average Retrieval Latency: 0.42 sec
Average Generation Latency: 2.8 sec
RAM Usage: < 4 GB
```

---

# 15. Future Improvements

* OCR for scanned Sanskrit manuscripts
* Sanskrit speech input
* Indic multilingual retrieval
* Advanced knowledge graph reasoning
* Sanskrit grammar-aware embeddings
* Distributed vector indexing
* Web deployment

### Jai Hind