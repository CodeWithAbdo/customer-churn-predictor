import streamlit as st
from model.predict import predict

st.set_page_config(page_title="Customer Churn Predictor", page_icon="📉")

st.title("Customer Churn Predictor")
st.caption("Enter a telecom customer's details to estimate the probability that the customer leaves.")

YES_NO = ["Yes", "No"]
NO_YES = ["No", "Yes"]

ADDONS = {
    "OnlineSecurity": "Online security",
    "OnlineBackup": "Online backup",
    "DeviceProtection": "Device protection",
    "TechSupport": "Tech support",
    "StreamingTV": "Streaming TV",
    "StreamingMovies": "Streaming movies",
}

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("Customer")
    gender = st.selectbox("Gender", ["Female", "Male"])
    senior = st.selectbox("Senior citizen", NO_YES)
    partner = st.selectbox("Partner", NO_YES)
    dependents = st.selectbox("Dependents", NO_YES)

with col2:
    st.subheader("Services")
    phone = st.selectbox("Phone service", YES_NO, key="phone")
    if phone == "No":
        # the training data uses this value when there is no phone service
        multiple_lines = "No phone service"
        st.caption("Multiple lines: No phone service")
    else:
        multiple_lines = st.selectbox("Multiple lines", NO_YES)

    internet = st.selectbox("Internet service", ["DSL", "Fiber optic", "No"], key="internet")
    addons = {}
    for field, label in ADDONS.items():
        if internet == "No":
            addons[field] = "No internet service"
        else:
            addons[field] = st.selectbox(label, NO_YES)
    if internet == "No":
        st.caption("Add-on services: No internet service")

with col3:
    st.subheader("Account")
    tenure = st.slider("Tenure (months)", 0, 72, 12)
    contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
    paperless = st.selectbox("Paperless billing", YES_NO)
    payment = st.selectbox(
        "Payment method",
        ["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"],
    )
    monthly = st.number_input("Monthly charges", min_value=18.0, max_value=120.0, value=70.0, step=0.5)
    total = round(tenure * monthly, 2)
    st.caption(f"Total charges (estimated as tenure x monthly): {total:,.2f}")

customer = {
    "gender": gender,
    "SeniorCitizen": 1 if senior == "Yes" else 0,
    "Partner": partner,
    "Dependents": dependents,
    "tenure": tenure,
    "PhoneService": phone,
    "MultipleLines": multiple_lines,
    "InternetService": internet,
    **addons,
    "Contract": contract,
    "PaperlessBilling": paperless,
    "PaymentMethod": payment,
    "MonthlyCharges": monthly,
    "TotalCharges": total,
}

if st.button("Predict", type="primary"):
    try:
        result = predict(customer)
    except Exception as e:
        st.error(f"Prediction failed: {e}")
    else:
        st.metric("Probability of leaving", f"{result['probability']:.1%}")
        if result["flag"]:
            st.warning("Recommended for a retention offer")
        else:
            st.success("No retention offer needed")
        st.caption(
            "The average churn rate in the data is about 26%. A customer is flagged when the "
            f"probability is at least {result['threshold']:.1%}, a threshold chosen to catch "
            "about 85% of the customers who leave."
        )