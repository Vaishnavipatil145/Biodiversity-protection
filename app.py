import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Title
st.title("🌿 Biodiversity Protection Dashboard")

st.write("This project helps visualize biodiversity data and report species sightings.")

# Load data
data = pd.read_csv("species_data.csv")

# Show dataset
st.subheader("Species Data")
st.dataframe(data)

# Category Distribution
st.subheader("Species Category Distribution")

category_counts = data["Category"].value_counts()

fig1, ax1 = plt.subplots()
ax1.pie(category_counts, labels=category_counts.index, autopct='%1.1f%%')
ax1.set_title("Species Categories")

st.pyplot(fig1)

# Conservation Status Chart
st.subheader("Conservation Status")

status_counts = data["Status"].value_counts()

fig2, ax2 = plt.subplots()
ax2.bar(status_counts.index, status_counts.values, color="green")
ax2.set_xlabel("Status")
ax2.set_ylabel("Number of Species")
ax2.set_title("Conservation Status")

st.pyplot(fig2)

# Reporting Section
st.subheader("Report Species Sighting")

species_name = st.text_input("Species Name")
location = st.text_input("Location")
observer = st.text_input("Observer Name")

if st.button("Submit Report"):
    st.success("Report Submitted Successfully!")
    st.write("Species:", species_name)
    st.write("Location:", location)
    st.write("Observer:", observer)

# Information section
st.subheader("Why Biodiversity Protection Matters")

st.write("""
Biodiversity helps maintain ecosystem balance. Protecting endangered species
ensures ecological stability and environmental sustainability.
""")