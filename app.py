import streamlit as st
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(page_title="Stock Monitor", page_icon="📈", layout="wide")
st.title("📈 Stock Price Monitoring Dashboard")
st.caption("Real-time stock data analysis and performance tracking")

st.sidebar.header("Select Stock")
ticker = st.sidebar.selectbox("Choose a stock", ["AAPL", "GOOGL", "MSFT", "TSLA", "AMZN", "JPM", "GS", "HDFC.NS", "RELIANCE.NS", "TCS.NS"])
period = st.sidebar.selectbox("Time Period", ["1mo", "3mo", "6mo", "1y", "2y"])

data = yf.download(ticker, period=period, auto_adjust=True, progress=False)
data.columns = [col[0] if isinstance(col, tuple) else col for col in data.columns]

if data.empty:
    st.error("No data found. Try another stock.")
else:
    current_price = data["Close"].dropna().iloc[-1].item()
    prev_price = data["Close"].dropna().iloc[-2].item()
    change = current_price - prev_price
    change_pct = (change / prev_price) * 100

    st.subheader(f"📊 {ticker} Overview")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Current Price", f"${current_price:.2f}")
    col2.metric("Change", f"${change:.2f}", f"{change_pct:.2f}%")
    col3.metric("52W High", f"${data['High'].max().item():.2f}")
    col4.metric("52W Low", f"${data['Low'].min().item():.2f}")

    st.subheader("📉 Price History")
    fig1, ax1 = plt.subplots(figsize=(10, 4))
    ax1.plot(data.index, data["Close"], color="steelblue", linewidth=2)
    ax1.set_title(f"{ticker} Closing Price")
    ax1.set_xlabel("Date")
    ax1.set_ylabel("Price (USD)")
    ax1.grid(True, alpha=0.3)
    st.pyplot(fig1)

    st.subheader("📦 Trading Volume")
    fig2, ax2 = plt.subplots(figsize=(10, 3))
    ax2.bar(data.index, data["Volume"], color="orange", alpha=0.7)
    ax2.set_title(f"{ticker} Trading Volume")
    ax2.set_xlabel("Date")
    ax2.set_ylabel("Volume")
    st.pyplot(fig2)

    st.subheader("📐 Moving Averages")
    data["MA20"] = data["Close"].rolling(20).mean()
    data["MA50"] = data["Close"].rolling(50).mean()
    fig3, ax3 = plt.subplots(figsize=(10, 4))
    ax3.plot(data.index, data["Close"], label="Close", color="steelblue", linewidth=1.5)
    ax3.plot(data.index, data["MA20"], label="MA20", color="orange", linewidth=1.5)
    ax3.plot(data.index, data["MA50"], label="MA50", color="red", linewidth=1.5)
    ax3.legend()
    ax3.set_title("Moving Average Analysis")
    ax3.grid(True, alpha=0.3)
    st.pyplot(fig3)

    st.subheader("🗃️ Raw Data")
    st.dataframe(data.tail(10))

st.success("✅ Data fetched and analysed successfully.")