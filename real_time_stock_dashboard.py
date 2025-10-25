import streamlit as st
import pandas as pd
import requests
import plotly.graph_objects as go
from datetime import datetime, timedelta

st.set_page_config(page_title="Real-Time Stock Market Dashboard", layout="wide")

st.title("📈 Real-Time Stock Market Dashboard")

# Sidebar for user input
symbol = st.sidebar.text_input("Enter Stock Symbol (e.g., AAPL, MSFT, TSLA):", "AAPL")
api_key = "XWT2364IBH584T1L"  # Replace with your Alpha Vantage API key
refresh_button = st.sidebar.button("Refresh Data")

@st.cache_data(ttl=300)
def get_stock_data(symbol):
    """Fetch stock data from Alpha Vantage API"""
    url = f"https://www.alphavantage.co/query?function=TIME_SERIES_INTRADAY&symbol={symbol}&interval=5min&apikey={api_key}"
    r = requests.get(url)
    data = r.json()

    if "Time Series (5min)" not in data:
        st.error("Error fetching data. Check symbol or API key.")
        return None

    df = pd.DataFrame(data["Time Series (5min)"]).T
    df = df.astype(float)
    df.index = pd.to_datetime(df.index)
    df.sort_index(inplace=True)
    return df

if refresh_button:
    st.cache_data.clear()

df = get_stock_data(symbol)

if df is not None:
    st.subheader(f"📊 {symbol} - Intraday Price (5 min interval)")

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df.index, y=df["4. close"], mode='lines', name='Close Price'))
    fig.update_layout(title=f"{symbol} Stock Price", xaxis_title="Time", yaxis_title="Price (USD)")
    st.plotly_chart(fig, use_container_width=True)

    st.write("### Recent Data")
    st.dataframe(df.tail(10))
