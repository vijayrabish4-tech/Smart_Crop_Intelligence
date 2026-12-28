
import streamlit as st
import pandas as pd
import pickle
from datetime import datetime
from src.crop_information import crop_details
from src.pdf_report import generate_crop_report

# Page Configuration
st.set_page_config(
    page_title="Smart Crop Intelligence AI",
    page_icon="🌱",
    layout="wide"
)

# Load Trained Model
with open("models/crop_model.pkl", "rb") as file:
    model = pickle.load(file)

# Initialize Prediction History
if "history" not in st.session_state:
    st.session_state.history = []

# Custom CSS
st.markdown("""
<style>
.stApp {
    background: #080D19;
    color: #FFFFFF;
}

[data-testid="stSidebar"] {
    background: #111827;
}

h1, h2, h3 {
    color: #FFFFFF !important;
}

p, label, span {
    color: #CBD5E1;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #38E8B5;
}

.subtitle {
    color: #94A3B8;
    font-size: 16px;
}

.metric-card {
    background: linear-gradient(135deg, #17243A, #101827);
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #263B56;
    text-align: center;
}

.result-card {
    background: linear-gradient(135deg, #123B38, #102B35);
    padding: 30px;
    border-radius: 18px;
    border: 1px solid #38E8B5;
    text-align: center;
    margin-top: 20px;
}

.result-text {
    font-size: 34px;
    font-weight: bold;
    color: #38E8B5;
}

.stButton > button {
    background: linear-gradient(90deg, #00C896, #00A6D6);
    color: white;
    border: none;
    border-radius: 10px;
    height: 48px;
    font-weight: bold;
    width: 100%;
}

.stButton > button:hover {
    background: #00E0A8;
    color: #08111F;
}

hr {
    border-color: #263B56;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    '<div class="main-title">🌱 SMART CROP INTELLIGENCE</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI Powered Agricultural Prediction & Soil Analysis Platform</div>',
    unsafe_allow_html=True
)

st.write("")
st.divider()

# Dashboard Metrics
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        '<div class="metric-card"><h3>🤖 AI MODEL</h3>'
        '<h2>Random Forest</h2><p>Machine Learning</p></div>',
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        '<div class="metric-card"><h3>🌾 SYSTEM</h3>'
        '<h2>Crop Prediction</h2><p>AI Recommendation</p></div>',
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        '<div class="metric-card"><h3>📊 INPUT</h3>'
        '<h2>7 Parameters</h2><p>Soil & Weather Data</p></div>',
        unsafe_allow_html=True
    )

st.write("")
st.divider()

# Sidebar
st.sidebar.title("⚙️ Crop Parameters")
st.sidebar.caption("Enter soil and weather information")

with st.sidebar.form("crop_form"):

    temperature = st.number_input(
        "🌡️ Temperature (°C)", value=25.0
    )

    humidity = st.number_input(
        "💧 Humidity (%)",
        value=80.0,
        min_value=0.0,
        max_value=100.0
    )

    rainfall = st.number_input(
        "🌧️ Rainfall (mm)",
        value=200.0,
        min_value=0.0
    )

    nitrogen = st.number_input(
        "Nitrogen (N)", value=90.0, min_value=0.0
    )

    phosphorus = st.number_input(
        "Phosphorus (P)", value=42.0, min_value=0.0
    )

    potassium = st.number_input(
        "Potassium (K)", value=43.0, min_value=0.0
    )

    ph = st.number_input(
        "Soil pH",
        value=6.5,
        min_value=0.0,
        max_value=14.0
    )

    predict_button = st.form_submit_button(
        "🚀 PREDICT BEST CROP"
    )

# Main Content
st.subheader("🧠 AI Crop Recommendation")

st.write(
    "Analyze soil nutrients and environmental conditions "
    "using our trained Machine Learning model."
)

if predict_button:

    # Prepare Input Data
    input_data = pd.DataFrame([{
        "Temperature": temperature,
        "Humidity": humidity,
        "Rainfall": rainfall,
        "Nitrogen": nitrogen,
        "Phosphorus": phosphorus,
        "Potassium": potassium,
        "pH": ph
    }])

    # Predict Crop
    prediction = model.predict(input_data)
    crop_name = prediction[0]

    # Display Prediction Result
    st.markdown(
        f"""
        <div class="result-card">
            <h3>🌾 AI RECOMMENDED CROP</h3>
            <div class="result-text">{crop_name}</div>
            <p>Prediction generated successfully</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Crop Information
    if crop_name in crop_details:

        details = crop_details[crop_name]

        st.subheader("🌾 Crop Information")

        st.write("**Description:**", details["description"])
        st.write("**Growing Season:**", details["season"])
        st.write("**Water Requirement:**", details["water"])

    else:
        st.info("Crop information is not available.")
    # Generate PDF Report
    report_data = {
        "crop": crop_name,
        "temperature": temperature,
        "humidity": humidity,
        "rainfall": rainfall,
        "nitrogen": nitrogen,
        "phosphorus": phosphorus,
        "potassium": potassium,
        "ph": ph
    }

    pdf_file = generate_crop_report(report_data)

    with open(pdf_file, "rb") as file:
        st.download_button(
            label="📄 Download Crop Prediction PDF",
            data=file,
            file_name="crop_prediction_report.pdf",
            mime="application/pdf"
        )
    # Save Prediction History
    st.session_state.history.append({
        "Date": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
        "Temperature": temperature,
        "Humidity": humidity,
        "Rainfall": rainfall,
        "Nitrogen": nitrogen,
        "Phosphorus": phosphorus,
        "Potassium": potassium,
        "Soil pH": ph,
        "Predicted Crop": crop_name
    })

    # Input Parameter Analysis
    st.write("")
    st.subheader("📊 Input Parameter Analysis")

    a, b, c = st.columns(3)

    a.metric("Temperature", f"{temperature} °C")
    b.metric("Humidity", f"{humidity} %")
    c.metric("Rainfall", f"{rainfall} mm")

    d, e, f, g = st.columns(4)

    d.metric("Nitrogen", nitrogen)
    e.metric("Phosphorus", phosphorus)
    f.metric("Potassium", potassium)
    g.metric("Soil pH", ph)

    st.success("AI prediction completed successfully!")

else:
    st.info(
        "👈 Enter your soil and weather parameters "
        "in the sidebar and click PREDICT BEST CROP."
    )

# Model Performance Dashboard
st.divider()
st.subheader("📊 Model Performance Analysis")

col1, col2 = st.columns(2)

with col1:
    st.image(
        "images/confusion_matrix.png",
        caption="Confusion Matrix",
        use_container_width=True
    )

with col2:
    st.image(
        "images/feature_importance.png",
        caption="Feature Importance",
        use_container_width=True
    )

# Prediction History

# Prediction History Dashboard
st.divider()
st.subheader("📜 Prediction History Dashboard")

if st.session_state.history:

    history_df = pd.DataFrame(st.session_state.history)

    # History Metrics
    total_predictions = len(history_df)

    most_predicted_crop = (
        history_df["Predicted Crop"].value_counts().idxmax()
    )

    col1, col2 = st.columns(2)

    col1.metric(
        "Total Predictions",
        total_predictions
    )

    col2.metric(
        "Most Predicted Crop",
        most_predicted_crop
    )

    # History Table
    st.subheader("📋 Prediction Records")

    st.dataframe(
        history_df,
        use_container_width=True
    )

    # CSV Download
    csv_data = history_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download CSV History",
        data=csv_data,
        file_name="crop_prediction_history.csv",
        mime="text/csv"
    )

    # Clear History
    if st.button("🗑️ Clear Prediction History"):

        st.session_state.history = []

        st.rerun()

else:
    st.info("No prediction history available yet.")

# Footer
st.divider()

st.caption(
    "Smart Crop Intelligence AI | Academic Project | "
    "Powered by Python, Streamlit & Random Forest"
)

st.warning(
    "Academic prototype: Predictions use a small sample dataset. "
    "Do not use them as real agricultural recommendations."
)
