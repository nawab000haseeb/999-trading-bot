import streamlit as st
import pandas as pd
import numpy as np
import requests
import talib

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="999 Trading Bot",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------- CUSTOM PREMIUM THEME --------------------
st.markdown("""
    <style>
        body { background-color: #0e0e0e; }
        .css-18e3th9 { padding-top: 1rem; }
        .css-1d391kg { background-color: #111 !important; }
        .stButton>button {
            background: linear-gradient(90deg, #ffcc00, #cc9900);
            color: black;
            border-radius: 8px;
            font-size: 18px;
            padding: 0.6rem 2rem;
        }
        h1, h2, h3, h4, h5, h6, p {
            color: #f2f2f2 !important;
        }
        .css-10trblm {
            color: #F8D568 !important;
        }
    </style>
""", unsafe_allow_html=True)

# -------------------- USERS DATABASE --------------------
USERS = {
    "admin": "999",
    "client1": "1234",
    "trader": "7777"
}

# -------------------- LOGIN PAGE --------------------
def login_page():
    st.markdown("<h1 style='text-align:center;'>🔐 999 Trading Bot Login</h1>", unsafe_allow_html=True)

    username = st.text_input("👤 Username")
    password = st.text_input("🔒 Password", type="password")

    if st.button("Login"):
        if username in USERS and USERS[username] == password:
            st.session_state['logged'] = True
            st.success("Login Successful ✔")
        else:
            st.error("❌ Invalid username or password")

# -------------------- TRADING BOT CORE --------------------
API_KEY = "YOUR_API_KEY"
PAIR_FROM = "EUR"
PAIR_TO = "JPY"
INTERVAL = "1min"

def get_market_data():
    url = f"https://www.alphavantage.co/query?function=FX_INTRADAY&from_symbol={PAIR_FROM}&to_symbol={PAIR_TO}&interval={INTERVAL}&apikey={API_KEY}"
    data = requests.get(url).json()
    ts = data.get("Time Series FX (1min)", {})
    if not ts:
        return None

    df = pd.DataFrame.from_dict(ts, orient="index")
    df = df.rename(columns={
        "1. open": "Open",
        "2. high": "High",
        "3. low": "Low",
        "4. close": "Close"
    })
    df = df.astype(float)
    df = df.sort_index()
    return df

def generate_signal(df):
    close = df["Close"]
    ema5 = talib.EMA(close, timeperiod=5)
    ema20 = talib.EMA(close, timeperiod=20)
    rsi = talib.RSI(close, timeperiod=14)

    if ema5.iloc[-1] > ema20.iloc[-1] and rsi.iloc[-1] < 70:
        return "BUY"
    elif ema5.iloc[-1] < ema20.iloc[-1] and rsi.iloc[-1] > 30:
        return "SELL"
    else:
        return "HOLD"

# -------------------- PREMIUM DASHBOARD --------------------
def bot_dashboard():
    st.sidebar.markdown("<h2>📱 999 Trading Bot</h2>", unsafe_allow_html=True)
    st.sidebar.success("Logged In")
    st.sidebar.write("• Live Signals")
    st.sidebar.write("• Multi-user Enabled")
    st.sidebar.write("• Mobile Responsive UI")

    st.markdown("<h1 style='text-align:center;'>📈 999 Trading Bot Dashboard</h1>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    # -------- Live Market & Chart --------
    with col1:
        st.subheader("📡 Live Market Data")

        if st.button("Fetch Signal 🔄"):
            df = get_market_data()
            if df is None:
                st.error("API error or limit reached!")
            else:
                signal = generate_signal(df)
                st.success(f"🔥 Current Trading Signal: **{signal}**")

                st.write("📉 Price Chart (Close)")
                st.line_chart(df["Close"])

    # -------- Indicators Panel --------
    with col2:
        st.subheader("📊 Strategy Overview")
        st.info("""
        **Indicators Used**
        ✔ EMA 5  
        ✔ EMA 20  
        ✔ RSI 14  
        
        **Signal Rules**
        • BUY → EMA5 > EMA20 & RSI < 70  
        • SELL → EMA5 < EMA20 & RSI > 30  
        """)

    st.markdown("---")
    st.markdown("<h3 style='text-align:center;'>🌟 Premium Gold Dashboard • Mobile Friendly • Multi User Login</h3>", unsafe_allow_html=True)


# -------------------- MAIN APP CONTROLLER --------------------
if "logged" not in st.session_state:
    st.session_state["logged"] = False

if st.session_state["logged"]:
    bot_dashboard()
else:
    login_page()
