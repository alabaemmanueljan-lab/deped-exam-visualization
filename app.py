import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Page Configuration
st.set_page_config(page_title="DepEd Infrastructure Dashboard", layout="wide")

st.title("⭐ InsightEd: DepEd Data Visualization")
st.markdown("This dashboard analyzes classroom shortages across regions and divisions.")

# 2. Load Data
try:
    df = pd.read_csv('classroom_shortage_exam_data.csv')
    
    # --- Task A.1: Shortage by Region ---
    st.header("Part A.1: Classroom Shortage by Region")
    reg_sum = df.groupby('region')['classroom_shortage'].sum().sort_values(ascending=False).reset_index()
    fig1 = px.bar(reg_sum, x='region', y='classroom_shortage', color='classroom_shortage', color_continuous_scale='Reds')
    st.plotly_chart(fig1, use_container_width=True)

    # --- Task A.2: Division Deep-Dive ---
    st.header("Part A.2: Division Deep-Dive")
    selected_region = st.selectbox("Select a Region to see Divisions:", df['region'].unique())
    
    filtered_df = df[df['region'] == selected_region]
    div_sum = filtered_df.groupby('division')['classroom_shortage'].sum().reset_index()
    fig2 = px.pie(div_sum, values='classroom_shortage', names='division', hole=0.4)
    st.plotly_chart(fig2, use_container_width=True)

    # --- Task A.3: Enrollment vs Shortage ---
    st.header("Part A.3: Enrollment vs. Classroom Shortage")
    fig3 = px.scatter(df, x='total_enrollment', y='classroom_shortage', 
                     hover_name='school_name', trendline="ols", 
                     title="Relationship between Student Count and Shortage")
    st.plotly_chart(fig3, use_container_width=True)

except FileNotFoundError:
    st.error("Wait! I can't find 'classroom_shortage_exam_data.csv' in this folder.")