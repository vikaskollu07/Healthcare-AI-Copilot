# 🧠 Healthcare AI Copilot (Databricks + RAG + ML)

## 🚀 Overview
Built an end-to-end AI system for predicting patient readmission risk and generating explainable insights using Databricks, Machine Learning, and a RAG-based AI Copilot.

---

## 🏗️ Architecture
Databricks → ML Model → FastAPI → Streamlit UI

---

## ⚙️ Features
- Patient readmission prediction (Random Forest)
- Feature engineering using PySpark
- Databricks SQL dashboard
- AI Copilot with RAG-based explanations
- FastAPI backend
- Streamlit Chat UI

---

## 📊 Dashboard
- Risk distribution
- Age-based risk
- Diagnosis insights

---

## 🧠 AI Copilot
- Explains patient risk
- Identifies key factors
- Suggests improvements

---

## 🛠️ Tech Stack
- Databricks (Delta Lake, PySpark)
- Python
- FastAPI
- Streamlit
- FAISS (Vector Search)
- RAG Architecture

---

## ▶️ How to Run

### 1. Start API
```bash
uvicorn api:app --reload --port 8001