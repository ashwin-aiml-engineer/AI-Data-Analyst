import streamlit as st
import pandas as pd
import os
from pandasai import SmartDataframe
from pandasai.llm import OpenAI

# --- 1. CONFIGURATION ---
st.set_page_config(page_title="AI Data Analyst", page_icon="📊")
st.title("📊 AI Data Analyst Agent")

# --- 2. SETUP THE BRAIN (The "Alias" Trick) ---
llm = OpenAI(
    api_token="fake-token", 
    api_base="http://localhost:11434/v1", 
    model="gpt-3.5-turbo"  # The Imposter Model
)

# --- 3. LOAD DATA ---
FILE_PATH = "sales_data.csv"

if os.path.exists(FILE_PATH):
    df = pd.read_csv(FILE_PATH)
    df.columns = df.columns.str.strip() # Fix hidden spaces
    
    # Configure PandasAI to save charts in a specific folder
    sdf = SmartDataframe(df, config={
        "llm": llm,
        "save_charts": True,
        "save_charts_path": "exports/charts",
    })

    with st.expander("🔎 Preview Raw Data"):
        st.dataframe(df)

    # --- 4. CHAT INTERFACE ---
    query = st.text_area("Ask a question about your data:")
    
    if st.button("Analyze"):
        if query:
            with st.spinner("Analyzing data..."):
                try:
                    response = sdf.chat(query)
                    
                    st.write("### 🤖 Analysis Result:")
                    
                    # ENGINEERING LOGIC:
                    # Check if the response is a file path to an image (png/jpg)
                    if isinstance(response, str) and os.path.exists(response) and response.endswith(('.png', '.jpg', '.jpeg')):
                        st.image(response) # Render the Image
                    else:
                        st.write(response) # Render the Text
                        
                except Exception as e:
                    st.error(f"Error: {e}")
        else:
            st.warning("Please enter a question!")
else:
    st.error("sales_data.csv not found!")