import streamlit as st
import matplotlib.pyplot as plt

st.title("GlucoTrack")
st.write("Blood Glucose Monitoring and Analysis System")
st.write("Record and review your glucose readings.")

st.header("Glucose Readings")


if "glucose_values" not in st.session_state: 
    st.session_state.glucose_values = [5.8, 6.2, 5.5, 7.1, 4.9, 6.0]


glucose_values = st.session_state.glucose_values

new_reading = st.number_input("Enter a new glucose reading:", min_value=0.0, step=0.1)

if st.button("Add Reading"):
    glucose_values.append(new_reading)
    st.success("New reading added!")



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