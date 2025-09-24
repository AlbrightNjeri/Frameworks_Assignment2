# app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Title and description
st.set_page_config(page_title="CORD-19 Data Explorer", layout="wide")
st.title("CORD-19 Data Explorer")
st.write(
    """
Explore COVID-19 research papers from the CORD-19 dataset.
Filter papers by publication year, explore top journals, and visualize common words in paper titles.
"""
)

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv(
        'metadata.csv',
        usecols=['title','abstract','publish_time','journal']
    )
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['year'] = df['publish_time'].dt.year
    return df

df = load_data()


# Year filter
min_year = int(df['year'].min())
max_year = int(df['year'].max())

year_range = st.slider(
    "Select publication year range",
    min_value=min_year,
    max_value=max_year,
    value=(2020, 2021)
)

filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]
st.write(f"Showing {len(filtered_df)} papers from {year_range[0]} to {year_range[1]}")

# Display sample data
st.subheader("Sample Papers")
st.dataframe(filtered_df[['title','abstract','journal','year']].sample(10))


# Publications per year bar chart
st.subheader("Publications by Year")
year_counts = filtered_df['year'].value_counts().sort_index()
fig1, ax1 = plt.subplots()
ax1.bar(year_counts.index, year_counts.values, color='skyblue')
ax1.set_xlabel("Year")
ax1.set_ylabel("Number of Publications")
ax1.set_title("Number of Papers by Year")
st.pyplot(fig1)


# Top journals bar chart
st.subheader("Top Journals")
top_journals = filtered_df['journal'].value_counts().head(10)
fig2, ax2 = plt.subplots()
ax2.barh(top_journals.index[::-1], top_journals.values[::-1], color='orange')
ax2.set_xlabel("Number of Publications")
ax2.set_ylabel("Journal")
ax2.set_title("Top 10 Journals")
st.pyplot(fig2)


# Word cloud of paper titles
st.subheader("Word Cloud of Paper Titles")
title_text = " ".join(filtered_df['title'].dropna())
if title_text:
    wordcloud = WordCloud(
        width=800,
        height=400,
        background_color='white',
        max_words=200
    ).generate(title_text)
    st.image(wordcloud.to_array(), use_column_width=True)
else:
    st.write("No titles available for word cloud.")

# Footer
st.write("Data Source: CORD-19 dataset")