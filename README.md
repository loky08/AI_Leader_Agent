# 🤖 AI Leadership Insight Agent

A lightweight AI-powered system designed to extract **strategic, financial, and risk insights** from company documents using a **Retrieval-Augmented Generation (RAG)** approach.

---

## 🚀 Overview

This project simulates a **Leadership Intelligence Assistant** that helps decision-makers quickly understand:

* 📈 Financial performance
* ⚠️ Risk factors
* 🎯 Strategic shifts

Instead of simple Q&A, the system delivers **concise, business-oriented insights** grounded in company data.

---

## 🧠 Approach

The solution is built using a **RAG (Retrieval-Augmented Generation)** pipeline:

1. **Document Ingestion**

   * Company documents (PDFs) are loaded and split into chunks
   * Chunking ensures better semantic retrieval

2. **Embedding & Storage**

   * Each chunk is converted into embeddings using:

     ```
     text-embedding-3-small
     ```
   * Stored in a **FAISS vector database** for fast similarity search

3. **Query Processing**

   * User query → converted into embedding
   * Relevant document chunks are retrieved

4. **LLM Response Generation**

   * Retrieved context is passed to:

     ```
     gpt-4o-mini
     ```
   * Output is generated as **concise, factual insights**

---

## 🏗️ Project Structure

```
AI-Leadership-Agent/
│── agent.py              # Core QA agent (RAG pipeline)
│── ingest.py             # Document ingestion & FAISS creation
│── analysis.py           # Leadership report generation
│── config.py             # Environment configuration
│── requirements.txt      # Dependencies
│── README.md             # Project documentation
│── .env.example          # Sample environment variables
│── company_documents/    # Input documents
│── db/                   # FAISS vector database
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```bash
git clone <your-repo-link>
cd AI-Leadership-Agent
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment

Create a `.env` file:

```
OPENAI_API_KEY=your_api_key
EMBEDDING_MODEL=text-embedding-3-small
LLM_MODEL=gpt-4o-mini
CHUNK_SIZE=800
CHUNK_OVERLAP=200
FAISS_PATH=db
DATA_FOLDER=company_documents
```

---

## ▶️ How to Run

### Step 1: Ingest Documents

```bash
python ingest.py
```

### Step 2: Start Agent

```bash
python agent.py
```

### Step 3: Generate Analysis Report (Optional)

```bash
python analysis.py
```

---

## 📊 Features

* ✅ Context-aware question answering
* ✅ Leadership-focused structured insights
* ✅ FAISS-based fast retrieval
* ✅ Predefined evaluation queries
* ✅ Optional visualization support

---

## 🧪 Testing & Validation

The system is tested using a **predefined leadership query set**, including:

* “What is the current revenue trend?”
* “What risks were highlighted?”
* “What is the strategic shift?”

This acts as a **validation layer** to evaluate:

* Relevance
* Grounding
* Clarity of insights

---

## 📌 Sample Output

**Q:** What is the strategic shift?

**A:**

* The "Home-Bot" line is being sunset by December 31, 2025
* Despite generating $12M in Q3, margins are low at 12%
* 45 engineers are being reassigned to Healthcare Logistics

---

## 📈 Visualization (Optional)

Basic plots are included for demonstration purposes.

> Note: Graph values are illustrative and not derived from parsed financial data.

---

## ⚠️ Assumptions

* Documents are **unstructured textual data**
* Numerical extraction is **not strictly parsed**
* Insights are based on **semantic retrieval**
* Graphs are **illustrative only**
* Focus is on **decision-support, not exact analytics**

---

## 💡 Key Design Decisions

* Used **RAG instead of fine-tuning** for flexibility
* Focused on **concise outputs** for leadership readability
* Introduced **analysis layer** to simulate business reporting
* Designed system to be **modular and extendable**

---

## 🏆 Conclusion

This system goes beyond a basic chatbot by acting as a:

> **Leadership Intelligence Assistant**

It transforms raw company documents into **actionable insights**, helping stakeholders make faster and better decisions.

---

## ✨ Future Improvements

* Automated financial data extraction
* Dashboard for visualization
* Multi-document comparison
* Real-time data integration

---

## 🛠️ Tech Stack

* Python
* FAISS
* LangChain
* OpenAI API

---

## 📬 Submission Notes

* API keys are not included for security
* The system is fully runnable and modular

---

# 🧾 Stamp

**Made with dedication by Lokesh Sukhwal 🚀**
