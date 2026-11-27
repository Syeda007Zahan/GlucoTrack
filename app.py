import streamlit as st
import matplotlib.pyplot as plt
import csv
import base64
import pandas as pd



st.set_page_config(
    page_title="GlucoTrack AI",
    page_icon="🩸",
    layout="wide"
)


page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "About"]
)

if page == "About":
    st.title("About GlucoTrack")

    st.write("""
    GlucoTrack is a blood glucose monitoring and analysis system.

    It allows users to:
    - Record glucose readings.
    - Calculate average readings.
    - View glucose trends.
    - Review previous readings.

    This application is designed for personal recordkeeping
    and educational purposes. It does not provide medical
    diagnosis or treatment advice.
    """)

    st.stop()


st.markdown("""
<style>
.stApp {
    background-color: #F4F8FC;
}

[data-testid="stSidebar"] {
    background-color: #101D35;
}


/* Make the collapsed sidebar button clearly visible */button[data-testid="stSidebarCollapsedControl"],[data-testid="stSidebarCollapsedControl"] button {    background: #2376D9 !important;    opacity: 1 !important;    border: 2px solid #FFFFFF !important;    border-radius: 10px !important;    width: 48px !important;    height: 48px !important;    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.3) !important;    z-index: 999999 !important;}
button[data-testid="stSidebarCollapsedControl"] svg,[data-testid="stSidebarCollapsedControl"] button svg {    color: white !important;    fill: white !important;    width: 26px !important;    height: 26px !important;}


[data-testid="stSidebar"] label {
    color: white !important;
    font-size: 26px !important;
    font-weight: 700 !important;
}

[data-testid="stSidebar"] .stRadio div[role="radiogroup"] {
    gap: 15px;
}

[data-testid="stSidebar"] .stRadio label p {
    font-size: 26px !important;
    font-weight: 700 !important;
    color: white !important;
}

[data-testid="stSidebar"] .stRadio > label {
    font-size: 20px !important;
}


h1, h2, h3 {
    color: #183B63;
}

.stButton button {
    background-color: #2376D9;
    color: white;
    border-radius: 10px;
    border: none;
}

.stMetric {
    background-color: white;
    padding: 18px;
    border-radius: 15px;
    border: 1px solid #D8E8F8;
}
</style>
""", unsafe_allow_html=True)



def load_readings():
    readings = []
    with open("glucose_readings.csv", "r") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            readings.append(float(row[0]))

    return readings


def save_readings(readings):
    with open("glucose_readings.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Glucose Reading"])
        for reading in readings:
            writer.writerow([reading])



st.title("GlucoTrack")
st.write("Blood Glucose Monitoring and Analysis System")
st.write("Record and review your glucose readings.")

st.header("Glucose Readings")


if "glucose_values" not in st.session_state: 
    st.session_state.glucose_values = load_readings()




glucose_values = st.session_state.glucose_values



col1, col2, empty_col = st.columns([1.2, 0.6, 2.2])

with col1:
    new_reading = st.number_input(
        "Enter a new glucose reading:",
        min_value=0.0,
        step=0.1
    )


    if st.button("Add Reading"):
        glucose_values.append(new_reading)
        save_readings(glucose_values)
        st.success("New reading added!")

with col2:
    average = sum(glucose_values) / len(glucose_values)
    st.metric("Average Reading", round(average, 2))

st.write("Your recorded readings:")
st.text(str(glucose_values))




st.subheader("Glucose Trend")


fig, ax = plt.subplots(figsize=(5, 2.5))

ax.plot(
    range(1, len(glucose_values) + 1),
    glucose_values,
    color="#2376D9",
    marker="o",
    markersize=7,
    linewidth=2.5
)

ax.set_xlabel("Reading Number")
ax.set_ylabel("Glucose Level (mmol/L)")
ax.set_title("Glucose Trend", fontsize=15, fontweight="bold")

ax.grid(True, linestyle="--", alpha=0.25)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

fig.tight_layout()
st.pyplot(fig, use_container_width=False)
plt.close(fig)


st.subheader("📋 Reading History")

history_data = pd.DataFrame({
    "Reading Number": range(1, len(glucose_values) + 1),
    "Glucose Reading (mmol/L)": glucose_values
})

history_data["Glucose Reading (mmol/L)"] = history_data[
    "Glucose Reading (mmol/L)"
].map(lambda value: f"{value:.1f}")



col1, col2 = st.columns([1.2, 1])


with col1:
    styled_history = (
    history_data.rename(columns={"Reading Number": "No."})
    .style
    .set_properties(**{"text-align": "center"})
    .set_table_styles([
        {"selector": "th", "props": [("text-align", "center")]}
    ])
)

    st.dataframe(
        styled_history,
        use_container_width=False,
        hide_index=True,
        height=350,
        column_config={
            "No.": st.column_config.NumberColumn(
                width="small"
            ),
            "Glucose Reading (mmol/L)": st.column_config.NumberColumn(
                width="medium",
                format="%.1f"
            )
        }
    )


with col2:
    st.info("🐱 GlucoTrack AI")
    st.write("Your personal glucose tracking companion.")


with open("cat_glucotrack.png", "rb") as image_file:
    encoded_image = base64.b64encode(image_file.read()).decode()

st.markdown(
    f"""
    <style>
    .cat-mascot {{
        position: fixed;
        bottom: 15px;
        right: 15px;
        width: 180px;
        z-index: 999;
        pointer-events: none;
    }}
    </style>

    <img class="cat-mascot"
         src="data:image/jpeg;base64,{encoded_image}">
    """,
    unsafe_allow_html=True
)


