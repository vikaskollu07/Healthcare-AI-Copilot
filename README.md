# 🧠 Healthcare AI Copilot

An end-to-end AI-powered application that analyzes patient data and provides insights on hospital readmission risk.

## 🚀 Features

* 🔍 Identify high-risk patients using ML predictions
* 📊 Analyze trends by region and age
* 💬 Chat-style interface (Streamlit UI)
* ⚡ FastAPI backend for real-time responses
* 🔗 Modular architecture (UI + API + Data)

## 🏗️ Architecture

User (Streamlit UI) → FastAPI Backend → ML Predictions (CSV / Databricks)

## 📂 Project Structure

```
Healthcare-AI-Copilot/
│── app.py                # Streamlit UI
│── api.py                # FastAPI backend
│── data/
│   └── healthcare_predictions.csv
│── notebooks/
│   └── healthcare_pipeline.py
│── requirements.txt
│── README.md
```

## ▶️ Run Locally

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Start API

```
uvicorn api:app --reload --port 8001
```

### 3. Start UI

```
streamlit run app.py
```

## 💡 Example Queries

* Who has high risk?
* Show high risk by region
* Age-based risk insights

## 🔮 Future Improvements

* Databricks integration (real-time predictions)
* LLM-based explanations (RAG)
* Deployment on AWS / Azure
* Authentication & role-based dashboards

## 🧑‍💻 Tech Stack

* Python
* FastAPI
* Streamlit
* Pandas
* Databricks (planned)

---

⭐ If you like this project, give it a star!
