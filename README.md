# 📊 AI Data Analyst (Local Data Visualization)

![Python](https://img.shields.io/badge/Python-3.10-blue) ![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-red) ![PandasAI](https://img.shields.io/badge/Library-PandasAI-yellow) ![Ollama](https://img.shields.io/badge/LLM-Llama3.2-orange)

**An intelligent agent that transforms raw CSV data into interactive charts and insights. Powered by Llama 3.2, it writes and executes Python analysis code locally.**

---

## 🚀 Project Overview
Traditional dashboards (PowerBI/Tableau) require manual setup. This agent allows users to ask questions in plain English (e.g., *"Show me sales trends for Product A"*) and instantly generates:
1.  **Python Code** (Matplotlib/Pandas) to solve the problem.
2.  **Visualizations** (Bar charts, Line graphs).
3.  **Insights** (Textual analysis).

**Engineering Challenge Solved:**
Navigated complex dependency conflicts in **PandasAI v3.0** by implementing a custom "Model Aliasing" pipeline to force compatibility with local Llama 3.2 models via a mocked OpenAI interface.

## ✨ Key Features
* **📈 Text-to-Graph:** Automatically generates Bar, Line, and Pie charts from natural language queries.
* **🐍 Self-Correcting Code:** The AI writes Python scripts, executes them, and fixes its own errors if the code fails.
* **🔒 Privacy First:** Your financial/sales data never leaves your computer.
* **🧠 Smart Parsing:** Handles messy CSV headers and multiple data types automatically.

## 🛠️ Tech Stack
* **Core Engine:** PandasAI (Generative AI for Dataframes)
* **LLM:** Ollama (Llama 3.2)
* **Visualization:** Matplotlib / Seaborn
* **Frontend:** Streamlit

---

## 📖 How to Run Locally

### 1. Prerequisites
* Install [Ollama](https://ollama.com/).
* **Crucial Step (Model Aliasing):**
  PandasAI requires a specific model mapping. Run this command in your terminal to create a local alias that tricks the system into accepting Llama 3.2:
    ```bash
    ollama cp llama3.2 gpt-3.5-turbo
    ```

### 2. Installation
Clone the repository:
```bash
git clone https://github.com/ashwin-aiml-engineer/AI-Data-Analyst.git
cd AI-Data-Analyst

# Install requirements
pip install pandasai streamlit matplotlib
```

### 3. Usage
1. **Launch the App:**
```bash
streamlit run app.py
```

2. **Analyze:** The app loads `sales_data.csv` by default. Ask questions like:
    * *"Plot a comparison of Product A and B."*
    * *"Which month had the highest revenue?"*
    * *"Show me a pie chart of total sales distribution."*

**Author:** Ashwin Shetty