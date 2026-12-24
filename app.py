import streamlit as st
from model.predict import predict

st.set_page_config(
    page_title="Customer Churn Predictor",
    page_icon="📉",
    layout="wide",
)

# =========================
# Custom UI Styling
# =========================

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    :root {
        --primary: #3867E8;
        --dark: #14213D;
        --muted: #718096;
        --background: #F4F7FC;
        --border: #E6EBF3;
    }

    .stApp {
        background: var(--background);
        font-family: 'Inter', 'Segoe UI', sans-serif;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    .block-container {
        max-width: 1450px;
        padding: 2rem 2.5rem 4rem;
    }

    /* Hero Header */
    .hero {
        position: relative;
        overflow: hidden;
        background: linear-gradient(125deg, #14213D 0%, #203D70 100%);
        padding: 34px 38px;
        border-radius: 22px;
        margin-bottom: 28px;
        color: white;
        box-shadow: 0 12px 30px rgba(20, 33, 61, 0.13);
    }

    .hero::after {
        content: "";
        position: absolute;
        width: 260px;
        height: 260px;
        border: 45px solid rgba(255,255,255,0.045);
        border-radius: 50%;
        right: -65px;
        top: -120px;
    }

    .hero-label {
        color: #AFC5FF;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 2px;
        margin-bottom: 13px;
    }

    .hero h1 {
        color: white;
        font-size: 34px;
        font-weight: 800;
        letter-spacing: -1px;
        margin: 0;
    }

    .hero h1 span {
        color: #80A5FF;
    }

    .hero p {
        color: #CAD5E8;
        font-size: 14px;
        margin-top: 12px;
        margin-bottom: 0;
    }

    /* Section headings */
    .section-heading {
        display: flex;
        align-items: center;
        gap: 11px;
        margin-bottom: 19px;
    }

    .section-number {
        display: flex;
        align-items: center;
        justify-content: center;
        width: 34px;
        height: 34px;
        border-radius: 10px;
        background: #EAF0FF;
        color: var(--primary);
        font-weight: 800;
        font-size: 13px;
    }

    .section-title {
    color: var(--dark);
    font-size: 17px;
    font-weight: 700;
    margin: 0;
    text-decoration: underline;
    text-decoration-color: #14213D;
    text-underline-offset: 9px;
    }

    .section-description {
        color: var(--muted);
        font-size: 12px;
        margin-top: 3px;
    }

    /* Cards */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background: white;
        border: 1px solid var(--border);
        border-radius: 18px;
        box-shadow: 0 4px 16px rgba(28, 45, 80, 0.035);
    }

    /* Widget labels */
    [data-testid="stWidgetLabel"] p {
        color: #34415B;
        font-size: 13px;
        font-weight: 600;
    }

    /* Closed Selectbox Background */
    .stApp [data-testid="stSelectbox"] [role="group"] {
    background: linear-gradient(125deg, #14213D 0%, #203D70 100%);
    }

    /* Selected Value Text */
    .stApp [data-testid="stSelectbox"] input[role="combobox"] {
    background: transparent !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    }

    /* Dropdown Arrow */
    .stApp [data-testid="stSelectbox"] button {
    color: #FFFFFF !important;
    }

    [data-testid="stNumberInput"] input {
        border-radius: 9px;
        border-color: #DCE3EF;
        background: linear-gradient(125deg, #14213D 0%, #203D70 100%);
        min-height: 42px;
    }

    /* Buttons */
    .stButton > button {
        background: linear-gradient(110deg, #3867E8, #527FF2);
        color: white;
        border: none;
        border-radius: 11px;
        min-height: 50px;
        font-size: 15px;
        font-weight: 700;
        box-shadow: 0 5px 13px rgba(56, 103, 232, 0.20);
        transition: all 0.2s ease;
    }

    .stButton > button:hover {
        background: linear-gradient(110deg, #2856D0, #416CE0);
        border: none;
        color: white;
        transform: translateY(-1px);
        box-shadow: 0 8px 18px rgba(56, 103, 232, 0.25);
    }

    /* Metrics */
    [data-testid="stMetric"] {
        background: #F7F9FE;
        padding: 20px;
        border: 1px solid #E8EDF7;
        border-radius: 14px;
    }

    [data-testid="stMetricLabel"] p {
        color: #718096;
        font-size: 13px;
        font-weight: 600;
    }

    [data-testid="stMetricValue"] {
        color: #172B4D;
        font-weight: 800;
    }

    /* Progress bar */
    [data-testid="stProgress"] > div {
        background: #E9EEF8;
        border-radius: 20px;
        height: 10px;
    }

    [data-testid="stProgress"] > div > div {
        background: linear-gradient(90deg, #3867E8, #72A0FF);
        border-radius: 20px;
    }

    /* Alerts */
    [data-testid="stAlert"] {
        border-radius: 12px;
    }

    /* Captions */
    [data-testid="stCaptionContainer"] {
        color: #7B879B;
    }

    /* Result explanation */
    .result-text {
        color: #34415B;
        font-size: 15px;
        margin: 18px 0 6px;
    }

    .result-note {
        color: #5A667B;
        font-size: 13px;
        line-height: 1.6;
        margin: 0;
    }

    .info-box {
        background: #F7F9FE;
        border: 1px solid #E8EDF7;
        border-radius: 14px;
        padding: 16px 20px;
        margin-top: 18px;
    }

    .info-box-title {
        color: var(--dark);
        font-size: 13px;
        font-weight: 700;
        margin-bottom: 6px;
    }

    .info-box p {
        color: #5A667B;
        font-size: 13px;
        line-height: 1.65;
        margin: 0;
    }

    /* Responsive */
    @media (max-width: 768px) {
        .block-container {
            padding: 1rem 1rem 3rem;
        }

        .hero {
            padding: 25px 22px;
        }

        .hero h1 {
            font-size: 25px;
        }
    }
</style>
""", unsafe_allow_html=True)


# =========================
# Header
# =========================

st.markdown("""
<div class="hero">
    <div class="hero-label">CUSTOMER ANALYTICS / PREDICTION</div>
    <h1>Customer <span>Churn</span> Predictor</h1>
    <p>
        Analyze customer information and estimate the probability
        of customer churn using Machine Learning.
    </p>
</div>
""", unsafe_allow_html=True)


# =========================
# Original Input Options
# =========================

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


# =========================
# Customer Information
# =========================

col1, col2, col3 = st.columns(3, gap="large")

with col1:
    with st.container(border=True):

        st.markdown("""
        <div class="section-heading">
            <div class="section-number">01</div>
            <div>
                <div class="section-title">Customer Profile</div>
                <div class="section-description">Personal information</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        gender = st.selectbox("Gender", ["Female", "Male"])
        senior = st.selectbox("Senior citizen", NO_YES)
        partner = st.selectbox("Partner", NO_YES)
        dependents = st.selectbox("Dependents", NO_YES)


with col2:
    with st.container(border=True):

        st.markdown("""
        <div class="section-heading">
            <div class="section-number">02</div>
            <div>
                <div class="section-title">Services</div>
                <div class="section-description">Subscribed services</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        phone = st.selectbox("Phone service", YES_NO, key="phone")

        if phone == "No":
            multiple_lines = "No phone service"
            st.caption("Multiple lines: No phone service")
        else:
            multiple_lines = st.selectbox("Multiple lines", NO_YES)

        internet = st.selectbox(
            "Internet service",
            ["DSL", "Fiber optic", "No"],
            key="internet"
        )

        addons = {}

        if internet == "No":
            for field in ADDONS:
                addons[field] = "No internet service"

            st.caption("Add-on services: No internet service")

        else:
            sub1, sub2 = st.columns(2)

            for idx, (field, label) in enumerate(ADDONS.items()):
                with (sub1 if idx % 2 == 0 else sub2):
                    addons[field] = st.selectbox(label, NO_YES)


with col3:
    with st.container(border=True):

        st.markdown("""
        <div class="section-heading">
            <div class="section-number">03</div>
            <div>
                <div class="section-title">Account Details</div>
                <div class="section-description">Billing and subscription</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        tenure = st.slider("Tenure (months)", 0, 72, 12)

        contract = st.selectbox(
            "Contract",
            ["Month-to-month", "One year", "Two year"]
        )

        paperless = st.selectbox("Paperless billing", YES_NO)

        payment = st.selectbox(
            "Payment method",
            [
                "Electronic check",
                "Mailed check",
                "Bank transfer (automatic)",
                "Credit card (automatic)"
            ],
        )

        monthly = st.number_input(
            "Monthly charges",
            min_value=18.0,
            max_value=120.0,
            value=70.0,
            step=0.5
        )

        total = round(tenure * monthly, 2)

        st.caption(
            f"Total charges (estimated as tenure x monthly): **{total:,.2f}**"
        )


# =========================
# Original Prediction Input
# =========================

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


# =========================
# Prediction Button
# =========================

st.write("")

predict_clicked = st.button(
    "Run Churn Prediction",
    type="primary",
    use_container_width=True
)


# =========================
# Original Prediction Logic
# =========================

if predict_clicked:
    try:
        result = predict(customer)

    except Exception as e:
        st.error(f"Prediction failed: {e}")

    else:
        prob = result["probability"]
        thresh = result["threshold"]
        leave_n = round(prob * 100)

        st.write("")

        st.markdown("""
        <div class="section-heading">
            <div class="section-number">04</div>
            <div>
                <div class="section-title">Prediction Results</div>
                <div class="section-description">
                    Customer churn probability and retention recommendation
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        with st.container(border=True):

            res_col1, res_col2 = st.columns(
                [1, 2],
                vertical_alignment="center"
            )

            with res_col1:
                st.metric(
                    "Chance that this customer leaves",
                    f"{prob:.1%}"
                )

            with res_col2:

                if result["flag"]:
                    st.warning("Recommended for a retention offer")
                else:
                    st.success("No retention offer needed")

                st.progress(min(max(prob, 0.0), 1.0))

            # what the number means, in plain words
            st.markdown(
                '<div class="result-text">Out of 100 customers like this one, about '
                f'<strong>{leave_n} leave</strong> and about '
                f'<strong>{100 - leave_n} stay</strong>.</div>',
                unsafe_allow_html=True,
            )

            # why the recommendation was made
            if result["flag"]:
                note = (
                    f"We recommend an offer whenever the chance of leaving is {thresh:.1%} or more, "
                    "because losing a customer costs more than an offer. "
                    "This means some customers who would have stayed also receive one."
                )
            else:
                note = (
                    f"The chance of leaving is below {thresh:.1%}. "
                    "A few customers in this group may still leave: the model catches about 85% "
                    "of the customers who leave, not all of them."
                )

            st.markdown(f'<p class="result-note">{note}</p>', unsafe_allow_html=True)

            # the trade-off behind the threshold
            st.markdown(
                '<div class="info-box">'
                '<div class="info-box-title">How to read this result</div>'
                '<p>To catch about 85% of the customers who leave, the model recommends an offer '
                'to about 45% of all customers, and roughly half of them would have stayed anyway. '
                'We accept these extra offers because about 15 of every 100 customers who leave '
                'would be missed otherwise, and losing a customer costs more than an offer. '
                'The average churn rate in the data is about 26%.</p>'
                '</div>',
                unsafe_allow_html=True,
            )