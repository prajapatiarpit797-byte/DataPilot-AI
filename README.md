DataPilot AI 🤖📊

AI-Powered Data Analytics Agent

DataPilot AI is a Python-based data analytics application that helps users upload datasets, analyze data, generate visualizations, clean data, and get AI-powered insights using a locally running Ollama model.

🚀 Features

- Upload CSV and Excel datasets.
- Preview datasets and column information.
- Analyze missing values and duplicate records.
- Perform statistical data analysis.
- Generate interactive charts using Plotly.
- Get automatic chart recommendations.
- Generate AI-powered data insights.
- Ask questions about your dataset using natural language.
- Clean datasets automatically.
- Download cleaned datasets and analysis reports.

🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Plotly
- Ollama (Llama 3.2)
- Requests

📁 Project Structure

DataPilot_AI/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
├── modules/
│   ├── data_loader.py
│   ├── data_cleaner.py
│   ├── analyzer.py
│   ├── visualizer.py
│   └── ai_engine.py
│
├── reports/
├── assets/
└── venv/

⚙️ Installation

1. Clone this repository:

git clone YOUR_GITHUB_REPOSITORY_URL

2. Open the project folder:

cd DataPilot_AI

3. Install dependencies:

pip install -r requirements.txt

4. Install Ollama and download the model:

ollama pull llama3.2

5. Run the application:

streamlit run app.py

🤖 AI Integration

DataPilot AI uses Ollama with the Llama 3.2 model to generate insights and answer questions about uploaded datasets locally.

🎯 Project Goal

To make data analysis easier by combining traditional data analytics tools with local AI capabilities in one interactive platform.

👨‍💻 Developer

Developed as a learning and portfolio project.