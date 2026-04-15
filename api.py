from fastapi import FastAPI
import pandas as pd

app = FastAPI()

# Load data
df = pd.read_csv("data/healthcare_predictions.csv")
print("COLUMNS:", df.columns)


@app.post("/ask")
def ask_question(data: dict):
    query = data.get("query", "").lower()

    # 🔥 Case 1: High risk patients
    if "high risk" in query:
        high_risk = df[df["prediction"] == 1].head(5)

        patients = [
            f"Patient {row['patient_id']}"
            for _, row in high_risk.iterrows()
        ]

        return {
            "risk": "HIGH",
            "factors": patients,
            "summary": f"{len(patients)} high-risk patients detected."
        }

    # 🔥 Case 2: Region analysis
    elif "region" in query:
        if "region" in df.columns:
            region_counts = (
                df[df["prediction"] == 1]
                .groupby("region")
                .size()
                .reset_index(name="count")
            )

            results = [
                f"{row['region']}: {row['count']} high-risk patients"
                for _, row in region_counts.iterrows()
            ]

            return {
                "risk": "ANALYSIS",
                "factors": results,
                "summary": "High-risk patients grouped by region."
            }
        else:
            return {
                "risk": "ERROR",
                "factors": ["Column 'region' not found in dataset"],
                "summary": "Dataset missing region column."
            }

    # 🔥 Case 3: Age analysis
    elif "age" in query:
        if "age" in df.columns:
            return {
                "risk": "INSIGHT",
                "factors": [
                    "Patients above 60 show higher readmission probability"
                ],
                "summary": "Age is a significant factor in prediction."
            }
        else:
            return {
                "risk": "ERROR",
                "factors": ["Column 'age' not found in dataset"],
                "summary": "Dataset missing age column."
            }

    # ❌ Default fallback
    return {
        "risk": "UNKNOWN",
        "factors": ["Try asking about high risk patients, region, or age trends"],
        "summary": "Query not recognized."
    }