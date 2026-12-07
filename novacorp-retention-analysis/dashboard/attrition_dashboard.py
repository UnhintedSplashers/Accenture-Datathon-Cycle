import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import streamlit as st

att_df = pd.read_csv('../data/attrition_log.csv')

att_df['exit_yearquarter'] = pd.to_datetime(att_df['exit_date']).dt.to_period('Q')
cols = ['exit_date', 'exit_yearquarter'] + [c for c in att_df.columns if c not in ['exit_yearquarter', 'exit_date']]
att_df = att_df[cols]

regret = att_df[att_df['regrettable_flag'] == 1]
 
# Row 1
col1, col2, col3 = st.columns(3)
 
with col1:
    st.subheader("Exits Over Time")
    fig1, ax1 = plt.subplots()
    sns.countplot(data=att_df, x='exit_yearquarter', hue='regrettable_flag', ax=ax1)
    plt.xticks(rotation=45)
    st.pyplot(fig1)
 
with col2:
    st.subheader("Top Reasons for Regrettable Exits")
    fig2, ax2 = plt.subplots()
    sns.countplot(data=regret, y='stated_exit_reason',
                  order=regret['stated_exit_reason'].value_counts().index, ax=ax2)
    st.pyplot(fig2)
 
with col3:
    st.subheader("Performance Band vs Regrettable Exit")
    fig3, ax3 = plt.subplots()
    sns.countplot(data=att_df, x='performance_band_at_exit', hue='regrettable_flag', ax=ax3)
    st.pyplot(fig3)

# Row 2
col4, col5, col6 = st.columns(3)
 
with col4:
    st.subheader("Salary at Exit: Regrettable vs Not")
    fig4, ax4 = plt.subplots()
    sns.boxplot(data=att_df, x='regrettable_flag', y='salary_at_exit', ax=ax4)
    st.pyplot(fig4)
 
with col5:
    st.subheader("Top 10 Managers by Regrettable Exits")
    top_managers = regret['manager_id_at_exit'].value_counts().head(10)
    fig5, ax5 = plt.subplots()
    top_managers.plot(kind='bar', ax=ax5)
    st.pyplot(fig5)
 
with col6:
    st.subheader("Notice Period: Regrettable vs Not")
    fig6, ax6 = plt.subplots()
    sns.boxplot(data=att_df, x='regrettable_flag', y='notice_period_served', ax=ax6)
    st.pyplot(fig6)
