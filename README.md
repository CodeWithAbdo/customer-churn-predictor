# Customer Churn Prediction

Predicts the probability that a telecom customer will leave, and recommends which customers should receive a retention offer. The model is a calibrated XGBoost pipeline, served through a Streamlit app.

**Live demo:** https://abdo-churn-predictor.streamlit.app

## Screenshots

**High-risk customer:** Fiber optic, month-to-month contract, tenure 2 months, electronic check, no add-ons, monthly charges 80.

![High-risk customer: 72% chance of leaving](images/app-high-risk.png)

**Low-risk customer:** DSL, two-year contract, tenure 60 months, credit card, all add-ons, monthly charges 80.

![Low-risk customer: 3% chance of leaving](images/app-low-risk.png)

## Dataset

[Telco Customer Churn (IBM) on Kaggle](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)

- 7,043 customers, 21 columns. The target is `Churn` (Yes/No).
- The classes are imbalanced: 73.46% stay, 26.54% leave.
- The CSV is included in Data/ (source: Kaggle link above).

## Project structure

```
.
├── app.py                      # Streamlit app
├── model/
│   ├── __init__.py
│   ├── preprocess.py           # clean_features(): the cleaning steps shared with the notebook
│   ├── predict.py              # loads the model and returns probability + decision
│   └── churn_model.joblib      # calibrated XGBoost pipeline + threshold + feature names
├── Notebooks/
│   └── churn_prediction.ipynb  # EDA, cleaning, model comparison, tuning, calibration, export
├── Data/                       # put the Kaggle CSV here (not committed)
├── requirements.txt
└── README.md
```

## How to run

```bash
git clone https://github.com/CodeWithAbdo/customer-churn-predictor.git
cd customer-churn-predictor

python -m venv .venv
.venv\Scripts\activate          # Windows (on macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt

streamlit run app.py
```

To reproduce the experiments, download the dataset into `Data/` and open `Notebooks/customer_churn_prediction.ipynb`.

## Method

1. **EDA:** info, categorical and numerical columns, outliers, nulls, duplicates, target distribution, correlation.
2. **Cleaning (before the split, no statistics learned from the data):**
   - `TotalCharges` is stored as text. 11 values are blank and all belong to customers with `tenure = 0` (not billed yet), so they are filled with `0`.
   - `SeniorCitizen` is a binary column, so it is treated as categorical.
   - `customerID` is dropped (identifier). 22 duplicate rows (0.3%) are dropped so the same row cannot appear in both train and test.
3. **Split:** 80/20, stratified (5,616 train / 1,405 test).
4. **Preprocessing (fitted on the train set only, inside a pipeline):** one-hot encoding for categorical columns, standard scaling for numerical columns (only for the models that need it: Logistic Regression and SVC).
5. **Imbalance:** `class_weight` (Logistic Regression, Random Forest, SVC), `scale_pos_weight` (XGBoost), and SMOTE inside the cross-validation pipeline (Logistic Regression), so synthetic samples never leak into a validation fold.
6. **Model comparison:** stratified 5-fold cross-validation on the train set (mean ± std), then `GridSearchCV` for Logistic Regression, XGBoost and SVC. A `DummyClassifier` is used as a baseline.
7. **Calibration and threshold:** see below.
8. **Evaluation:** the test set is used only to report the final performance.

## Why XGBoost

| Model (tuned) | CV ROC-AUC (mean ± std) |
|---|---|
| XGBoost | 0.8506 ± 0.0181 |
| Logistic Regression | 0.8461 ± 0.0155 |
| SVC (RBF) | 0.8426 ± 0.0156 |

XGBoost has the highest CV ROC-AUC, but the gap to Logistic Regression (about 0.005) is much smaller than the fold-to-fold std, so the two are statistically close. We chose XGBoost for the best score; Logistic Regression remains a simpler, easier-to-interpret alternative. The tuned XGBoost uses depth-1 trees (an additive model), which explains why Logistic Regression is nearly as good on this dataset.

## Choosing the decision threshold

**Business assumption:** losing a customer costs more than a retention offer, so we prioritize **recall** (catching customers who leave) over precision. We target **85% recall**.

The threshold is computed on out-of-fold predictions of the train set, never on the test set.

**Threshold table (train, out-of-fold, after calibration):**


| Target recall | Threshold | Recall | Precision | Flagged % |
|---|---|---|---|---|
| 0.75 | 0.328 | 0.750 | 0.554 | 0.358 |
| 0.80 | 0.270 | 0.800 | 0.523 | 0.405 |
| **0.85** | **0.219** | 0.851 | 0.501 | 0.449 |
| 0.90 | 0.133 | 0.900 | 0.447 | 0.533 |

**Cost of each extra caught customer** (per 1,000 customers, about 264 of whom leave; approximate, derived from the out-of-fold results):

| Target recall | Churners caught | False alarms | Extra false alarms per extra churner caught |
|---|---|---|---|
| 0.75 | 198 | 160 | – |
| 0.80 | 212 | 193 | 2.4 |
| 0.85 | 225 | 224 | 2.4 |
| 0.90 | 238 | 295 | 5.5 |

**Decision rule:** the higher a customer's value relative to the cost of a retention offer, the more recall is worth paying for. Raising the target is worth it as long as the extra false alarms per extra caught customer stay below the value of a saved customer, measured in offers. **0.85 is the last point before the cost jumps** (4.5 false alarms per extra customer at 0.90, and 53% of all customers would be flagged).

**Assumption behind 0.85:** a lost customer is worth at least about **3 retention offers**, if an offer always works. If an offer only works half of the time, the customer must be worth about twice as much. These are assumptions, not measured costs; with real costs the target should be re-derived.

**Why the threshold (0.219) is below the average churn rate (26%):** catching 85% of the customers who leave requires flagging about 45% of all customers, so even customers with a fairly low probability are included.

## Probability calibration

The imbalance weight in XGBoost (`scale_pos_weight`) inflates the predicted probabilities: before calibration the average predicted probability on the train set was 0.41 while the real churn rate was 0.26. We calibrate the model with `CalibratedClassifierCV` (sigmoid), after which the average predicted probability is **0.2645** against a real rate of **0.2644**. This lets the app show a real probability instead of a score.

## Final results (test set, used once)

| Metric | Value |
|---|---|
| Recall | 0.8306 |
| Precision | 0.4905 |
| F1 | 0.6168 |
| ROC-AUC | 0.843 |
| Customers flagged | 44.8% |

## The app

- Enter the customer details and press **Predict** to see the probability of leaving.
- If the probability is at least the threshold (21.9%), the customer is **recommended for a retention offer**.
- `MultipleLines` and the six add-on services are set automatically to "No phone service" / "No internet service" when the customer has no phone or internet, matching the training data.
- `TotalCharges` is **estimated** as `tenure × MonthlyCharges`.

## How to read the result

The app shows the **chance that a customer leaves**. A result of 33% means that out of 100 customers with the same profile, about 33 leave and about 67 stay.

A retention offer is recommended whenever this chance is **21.9% or more**. That is below 50% on purpose: losing a customer costs more than an offer, so we accept giving offers to customers who would probably have stayed.

**The trade-off:** to catch about 85% of the customers who leave, the model flags about 45% of all customers, and roughly half of the flagged customers would have stayed anyway. These are the extra false alarms. In return, about 15 of every 100 customers who leave (17 on the test set) are not flagged, and about 7% of the customers who are not flagged still leave.

## Limitations

- The test set has 1,405 customers (about 370 who leave), so the test recall carries roughly ±4 points of uncertainty.
- The cost assumptions behind the threshold are not measured business costs.
- `TotalCharges` in the app is an estimate; the real value depends on past price changes.
- One telecom dataset, a single snapshot in time: no seasonality or changes in behavior over time.

- Re-running the notebook can give slightly different probabilities (about 1-2 percentage points on average in our check), so the exact numbers may differ a little. The model used by the app is the one stored in `model/churn_model.joblib`.

## Contributions

Solo project. All the work (analysis, modeling, app, documentation) was done by the author.

## Credits

Dataset: IBM Telco Customer Churn, via Kaggle.