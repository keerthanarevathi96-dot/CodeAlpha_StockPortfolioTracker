
import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Stock Portfolio Tracker",
    page_icon="📈",
    layout="wide"
)

# Stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190,
    "NVDA": 135,
    "META": 580
}

# Initialize portfolio
if "portfolio" not in st.session_state:
    st.session_state.portfolio = []

# Website design
st.title("📈 Stock Portfolio Tracker")
st.caption("Manage your investments with a simple and smart dashboard.")

st.divider()

# Available stocks
st.subheader("Available Stocks")

st.write(", ".join(
    [f"{name} (${price})" for name, price in stock_prices.items()]
))

st.divider()

# Stock input section
st.subheader("➕ Add Your Investment")

col1, col2 = st.columns(2)

with col1:
    stock_name = st.text_input(
        "Enter Stock Name",
        placeholder="Example: AAPL"
    ).strip().upper()

with col2:
    quantity = st.number_input(
        "Enter Quantity",
        min_value=1,
        value=1,
        step=1
    )

if st.button("Add to Portfolio", type="primary"):
    if stock_name in stock_prices:
        investment = stock_prices[stock_name] * quantity

        st.session_state.portfolio.append({
            "Stock": stock_name,
            "Quantity": quantity,
            "Price ($)": stock_prices[stock_name],
            "Investment ($)": investment
        })

        st.success(f"{stock_name} added successfully!")

    else:
        st.error("Invalid stock name! Please enter an available stock.")

st.divider()

# Portfolio dashboard
st.subheader("💼 My Portfolio")

if st.session_state.portfolio:

    df = pd.DataFrame(st.session_state.portfolio)

    total_investment = df["Investment ($)"].sum()
    total_stocks = df["Quantity"].sum()

    col1, col2 = st.columns(2)

    col1.metric(
        "Total Investment",
        f"${total_investment:,.2f}"
    )

    col2.metric(
        "Total Shares",
        total_stocks
    )

    st.subheader("Investment Details")
    st.dataframe(df, use_container_width=True)

    # Download CSV
    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download Portfolio CSV",
        data=csv_data,
        file_name="stock_portfolio.csv",
        mime="text/csv"
    )

    if st.button("Clear Portfolio"):
        st.session_state.portfolio = []
        st.rerun()

else:
    st.info("Your portfolio is empty. Add your first stock!")

st.divider()

st.caption("Stock Portfolio Tracker | Python Project | CodeAlpha Internship")
