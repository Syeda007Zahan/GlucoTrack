import streamlit as st
import matplotlib.pyplot as plt

st.title("GlucoTrack")
st.write("Blood Glucose Monitoring and Analysis System")
st.write("Record and review your glucose readings.")

st.header("Glucose Readings")

glucose_values = [5.8, 6.2, 5.5, 7.1, 4.9, 6.0]

st.write("Your recorded readings:")
st.text(str(glucose_values))

average = sum(glucose_values) /len(glucose_values)

st.metric("Average Reading", round(average,2))


st.subheader("Glucose Trend")


fig, ax = plt.subplots()
ax.plot(glucose_values, marker="o")
ax.set_xlabel("Reading Number")
ax.set_ylabel("Glucose Level")
ax.set_title("Glucose Readings Over Time")

st.pyplot(fig)