import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

st.title("User Journey Heatmap Dashboard")
st.write("Visualizing clicks, scrolls, and conversions on the website.")

df = pd.read_csv("synthetic_events.csv")

page = st.selectbox("Select Page", df['page_name'].unique())
filtered_df = df[df['page_name'] == page]

st.write(f"Showing data for page: {page}")


clicks = filtered_df[filtered_df['event_type'] == 'click']
fig, ax = plt.subplots(figsize=(8,5))
sns.kdeplot(
    x=clicks['click_x'],
    y=clicks['click_y'],
    fill=True,
    cmap="Reds",
    bw_adjust=0.5,
    ax=ax
)
ax.invert_yaxis()
st.pyplot(fig)


fig2, ax2 = plt.subplots(figsize=(8,4))
sns.histplot(
    data=filtered_df,
    x='scroll_depth',
    hue='event_type',
    multiple='stack',
    bins=20,
    ax=ax2
)
ax2.set_title("Scroll Depth Distribution")
st.pyplot(fig2)


fig3, ax3 = plt.subplots(figsize=(8,4))
sns.boxplot(
    x='conversion',
    y='time_on_section',
    data=filtered_df,
    ax=ax3
)
ax3.set_title("Time on Section vs Conversion")
st.pyplot(fig3)
