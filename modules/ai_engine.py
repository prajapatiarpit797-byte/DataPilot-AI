import requests
import pandas as pd


def generate_ai_insights(df):

    if df is None or df.empty:
        return "Please upload a valid dataset."

    # Dataset summary
    dataset_info = df.describe(include="all").to_string()
    dataset_info = dataset_info[:3000]

    # Column information
    columns = ", ".join(df.columns.astype(str))
    sample_data = df.head(3).to_string(index=False)
    # AI Prompt
    prompt = f"""
You are a professional data analyst.

Analyze ONLY the information provided below.

Dataset columns:
{columns}

Dataset summary:
{dataset_info}

Sample records:
{sample_data}

Strict rules:
1. Never invent facts, values, trends or columns.
2. Do not assume this is a sales dataset.
3. Use only the actual dataset information.
4. If a trend cannot be verified, clearly say so.
5. Do not make unsupported business recommendations.
6. Explain findings in simple English.

Provide:
1. Dataset overview
2. Important insights
3. Key patterns
4. Data quality observations
5. Practical recommendations based on actual data.
"""

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3.2",
                "prompt": prompt,
                "stream": False,
                "options":{
                    "num_predict":250,
                    "num_ctx":2048
                }
            },
            timeout=600
        )

        response.raise_for_status()

        return response.json()["response"]

    except requests.exceptions.RequestException as e:
        return f"AI connection error: {e}"

    except Exception as e:
        return f"Error: {e}"

def ask_your_data(df, question):

    if df is None or df.empty:
        return "Please upload a valid dataset."

    dataset_info = df.describe(include="all").to_string()
    columns = ", ".join(df.columns.astype(str))
    sample_data = df.head(10).to_string(index=False)

    prompt = f"""
    You are a professional data analyst.

    Dataset columns:
    {columns}

    Dataset summary:
    {dataset_info}

    Sample records:
    {sample_data}

    User question:
    {question}

    Answer using only the available dataset information.
    Never invent values or facts.
    If the answer cannot be determined, clearly say so.
    Explain in simple English.
    """

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3.2",
                "prompt": prompt,
                "stream": False
            },
            timeout=600
        )

        response.raise_for_status()
        return response.json()["response"]

    except Exception as e:
        return f"Error: {e}"