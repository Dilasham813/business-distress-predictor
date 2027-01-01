import pandas as pd
import streamlit as st
from sklearn.ensemble import RandomForestClassifier

@st.cache_resource
def load_model():
    data = pd.read_csv("train.csv")
    X = data.drop(columns="class")
    model = RandomForestClassifier(n_estimators=300, class_weight="balanced",
                                   random_state=42)
    model.fit(X, data["class"])
    return model, list(X.columns), X.median()

model, columns, typical = load_model()

st.title("Business Distress Predictor")
st.write("An early warning tool that flags businesses that may be at risk, based on patterns in past company data.")
st.write("Enter one year of figures, all in the same currency.")

with st.form("figures"):
    assets = st.number_input("Total assets (everything the business owns)", min_value=0.0, value=500000.0)
    debts = st.number_input("Total liabilities (everything it owes)", min_value=0.0, value=250000.0)
    sales = st.number_input("Sales this year", min_value=0.0, value=600000.0)
    last_sales = st.number_input("Sales last year", min_value=0.0, value=550000.0)
    gross = st.number_input("Gross profit (sales minus cost of goods)", value=150000.0)
    sales_profit = st.number_input("Profit from sales (gross profit minus selling and admin costs)", value=45000.0)
    operating = st.number_input("Operating profit (after other operating income and costs)", value=40000.0)
    net = st.number_input("Net profit (after everything, including tax)", value=30000.0)
    depreciation = st.number_input("Depreciation", min_value=0.0, value=20000.0)
    interest = st.number_input("Financing costs, such as interest", min_value=0.0, value=8000.0)
    pressed = st.form_submit_button("Check risk")

def divide(a, b):
    return a / b if b != 0 else None

if pressed:
    if min(assets, debts, sales) <= 0:
        st.error("Total assets, total liabilities and sales this year must be above zero.")
        st.stop()

    ratios = {
        "Attr13": divide(gross + depreciation, sales),
        "Attr16": divide(gross + depreciation, debts),
        "Attr21": divide(sales, last_sales),
        "Attr22": divide(operating, assets),
        "Attr26": divide(net + depreciation, debts),
        "Attr27": divide(operating, interest),
        "Attr35": divide(sales_profit, assets),
        "Attr39": divide(sales_profit, sales),
        "Attr41": divide(debts * 12, (operating + depreciation) * 365),
        "Attr42": divide(operating, sales),
    }
    # A ratio that can't be calculated gets the typical value
    row = pd.DataFrame([{c: typical[c] if ratios.get(c) is None else ratios[c]
                         for c in columns}])
    score = model.predict_proba(row)[0, 1]

    if score >= 0.1:
        st.warning("Higher risk: worth a closer look")
    else:
        st.success("No warning raised. This does not guarantee the business is safe.")
    st.write(f"Model score: {score:.2f} (warning at 0.10 or above)")

    notes = []
    if net < 0:
        notes.append("The business made a loss.")
    if operating < 0:
        notes.append("Day-to-day operations are losing money.")
    if sales < last_sales:
        notes.append("Sales fell compared with last year.")
    if debts > assets:
        notes.append("It owes more than it owns.")
    if notes:
        st.subheader("Things to review")
        for note in notes:
            st.write("- " + note)

st.caption("Educational tool, not financial advice. Trained on Polish manufacturers "
           "from about 2000 to 2013, so it may not suit other businesses. "
           "Data: Polish Companies Bankruptcy, UCI Machine Learning Repository.")
