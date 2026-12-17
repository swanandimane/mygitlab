
import json
from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st


# -----------------------------------------
# 1. FILE PATHS
# -----------------------------------------

ROOT = Path(__file__).resolve().parent

MODEL_PATH = ROOT / "garage_cost_pipeline.joblib"
if not MODEL_PATH.exists():
    MODEL_PATH = ROOT / "models" / "garage_cost_pipeline.joblib"

DATA_PATH = ROOT / "garage_service_jobs.csv"
if not DATA_PATH.exists():
    DATA_PATH = ROOT / "data" / "garage_service_jobs.csv"

META_PATH = ROOT / "metadata.json"
if not META_PATH.exists():
    META_PATH = ROOT / "models" / "metadata.json"


# -----------------------------------------
# 2. STREAMLIT PAGE CONFIGURATION
# -----------------------------------------

st.set_page_config(
    page_title="Garage Service Cost Estimator",
    page_icon="🚗",
    layout="wide"
)


# -----------------------------------------
# 3. CHECK REQUIRED FILES
# -----------------------------------------

missing_files = []

for file_path in [MODEL_PATH, DATA_PATH, META_PATH]:
    if not file_path.exists():
        missing_files.append(file_path.name)

if missing_files:
    st.error("Some required project files are missing.")

    for filename in missing_files:
        st.write(f"❌ {filename}")

    st.info(
        "Please check that all required files are uploaded "
        "to your GitHub repository."
    )

    st.stop()


# -----------------------------------------
# 4. LOAD MODEL AND DATA
# -----------------------------------------

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


@st.cache_data
def load_metadata():
    with open(META_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


try:
    model = load_model()
    data = load_data()
    meta = load_metadata()

except Exception as error:
    st.error("Unable to load the project files.")
    st.exception(error)
    st.stop()


# -----------------------------------------
# 5. READ METADATA
# -----------------------------------------

brand_catalogue = meta["brand_catalogue"]


# -----------------------------------------
# 6. APP TITLE AND INTRODUCTION
# -----------------------------------------

st.title("🚗 Garage Service Cost Estimator")

st.caption(
    "Estimate an approximate car service bill using "
    "vehicle details and a Machine Learning model."
)

st.info(
    "Educational estimate based on fictional training records. "
    "The final garage bill may differ after physical inspection, "
    "parts selection, labour rates, taxes or unexpected repairs."
)


# -----------------------------------------
# 7. VEHICLE AND SERVICE DETAILS
# -----------------------------------------

left, right = st.columns([1, 1.05], gap="large")

with left:

    st.subheader("1. Vehicle details")

    selected_brand = st.selectbox(
        "Car brand",
        options=list(brand_catalogue.keys())
    )

    available_models = brand_catalogue[selected_brand]["models"]

    selected_model = st.selectbox(
        "Car model",
        options=available_models
    )

    brand_tier = brand_catalogue[selected_brand]["tier"]

    st.caption(f"Brand category: **{brand_tier}**")

    st.subheader("2. Service details")

    selected_service = st.selectbox(
        "Service required",
        options=meta["service_types"]
    )

    kilometres = st.number_input(
        "Kilometres driven (odometer reading)",
        min_value=0,
        max_value=300000,
        value=40000,
        step=1000
    )

    # HIGH MILEAGE WARNING

    if kilometres >= 150000:

        st.warning(
            "⚠️ High mileage detected! Your vehicle has driven "
            "a considerable distance. Actual servicing costs may "
            "be higher depending on vehicle condition and repairs."
        )

    elif kilometres >= 100000:

        st.info(
            "ℹ️ Your vehicle has high mileage. Consider checking "
            "the condition of important vehicle components."
        )

    vehicle_age = st.number_input(
        "Vehicle age (years)",
        min_value=0,
        max_value=40,
        value=4,
        step=1
    )

    # ESTIMATE BUTTON

    estimate_clicked = st.button(
        "Estimate service bill",
        type="primary",
        use_container_width=True
    )


# -----------------------------------------
# 8. PREDICT SERVICE COST
# -----------------------------------------

with right:

    st.subheader("3. Your estimated bill")

    if estimate_clicked:

        input_row = pd.DataFrame([{
            "kilometres": kilometres,
            "vehicle_age": vehicle_age,
            "brand_tier": brand_tier,
            "car_model": selected_model,
            "service_type": selected_service
        }])

        try:
            predicted_cost = max(
                0,
                float(model.predict(input_row)[0])
            )

            st.metric(
                "Predicted service cost",
                f"₹{predicted_cost:,.0f}"
            )

            st.success("Your estimate is ready.")

            st.write(
                f"**Vehicle:** {selected_brand} {selected_model}"
            )

            st.write(
                f"**Service:** {selected_service}"
            )

            st.caption(
                "This is an approximate model prediction, "
                "not a confirmed quotation."
            )

        except Exception as error:

            st.error("Unable to generate the prediction.")
            st.exception(error)

    else:

        st.metric(
            "Predicted service cost",
            "—"
        )

        st.write(
            "Select your car and service details, then click "
            "**Estimate service bill**."
        )


# -----------------------------------------
# 9. AVERAGE COST BY SERVICE TYPE
# -----------------------------------------

st.divider()

st.subheader("Average bill by service type")

average_cost = (
    data.groupby("service_type", as_index=False)["bill_inr"]
    .mean()
    .sort_values("bill_inr", ascending=False)
)

fig, ax = plt.subplots(figsize=(11, 5))

ax.bar(
    average_cost["service_type"],
    average_cost["bill_inr"]
)

ax.set_title(
    "Average service cost in the synthetic dataset"
)

ax.set_xlabel("Service type")

ax.set_ylabel("Average bill (INR)")

ax.tick_params(
    axis="x",
    rotation=35
)

fig.tight_layout()

st.pyplot(fig, use_container_width=True)

plt.close(fig)


# -----------------------------------------
# 10. MODEL INFORMATION
# -----------------------------------------

st.divider()

st.subheader("Model information")

m1, m2, m3 = st.columns(3)

m1.metric(
    "Clean training records",
    f"{len(data):,}"
)

m2.metric(
    "Test MAE",
    f"₹{meta['test_mae_inr']:,.0f}"
)

m3.metric(
    "Algorithm",
    "Linear Regression"
)


# -----------------------------------------
# 11. EXPLANATIONS
# -----------------------------------------

with st.expander("What does MAE mean?"):

    st.write(
        f"The test MAE is ₹{meta['test_mae_inr']:,.0f}. "
        "MAE (Mean Absolute Error) is the average absolute "
        "difference between the predicted and actual bills "
        "for the test records. It is measured on this "
        "synthetic dataset."
    )


with st.expander("How does the model work?"):

    st.write(
        "The model uses kilometres driven and vehicle age "
        "as numerical inputs. OneHotEncoder converts brand "
        "tier, car model and service type into numerical "
        "columns. Linear Regression learns patterns from "
        "previous synthetic job cards."
    )


with st.expander("Important limitation"):

    st.write(
        "The dataset is fictional and intended for an "
        "educational project. The model does not inspect "
        "the vehicle, identify hidden faults, or know the "
        "exact garage's parts and labour prices. Unexpected "
        "repairs are excluded from the estimate."
    )


# -----------------------------------------
# 12. FOOTER
# -----------------------------------------

st.divider()

st.caption(
    "Garage Service Cost Estimator | Machine Learning "
    "Case Study 131 | Educational Project"
)
