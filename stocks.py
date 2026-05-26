import streamlit as st
import yfinance as yf
import matplotlib.pyplot as plt


def show_stocks():

    st.header("Live Market Intelligence")

    stock = st.selectbox(
        "Select Stock",
        [
            "AAPL",
            "MSFT",
            "TSLA",
            "AMZN",
            "GOOGL",
            "META",
            "RELIANCE.NS",
            "TCS.NS",
            "INFY.NS",
            "HDFCBANK.NS",
            "ICICIBANK.NS",
            "SBIN.NS"
        ]
    )

    interval = st.selectbox(
        "Select Time Interval",
        ["1m", "5m", "15m", "1h", "1d"]
    )

    period = "1d" if interval in ["1m", "5m", "15m", "1h"] else "1mo"

    data = yf.download(
        stock,
        period=period,
        interval=interval,
        progress=False
    )

    if data.empty:
        st.error("No market data available right now.")
        return

    data.index = data.index.tz_convert("Asia/Kolkata")

    close_prices = data["Close"]

    if hasattr(close_prices, "columns"):
        close_prices = close_prices.iloc[:, 0]

    latest_price = close_prices.iloc[-1]
    previous_price = close_prices.iloc[-2] if len(close_prices) > 1 else latest_price

    price_change = latest_price - previous_price
    change_percent = (price_change / previous_price) * 100

    volume = data["Volume"].iloc[-1]

    if hasattr(volume, "iloc"):
        volume = volume.iloc[0]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Latest Price", f"{latest_price:.2f}")
    col2.metric("Price Change", f"{price_change:.2f}")
    col3.metric("Change %", f"{change_percent:.2f}%")
    col4.metric("Latest Volume", f"{int(volume):,}")

    st.markdown("---")

    st.subheader("Recent Market Data")

    st.dataframe(
        data.tail(20),
        use_container_width=True
    )

    st.markdown("---")

    st.subheader("Price Movement Chart")

    fig, ax = plt.subplots()

    ax.plot(
        close_prices.index,
        close_prices.values,
        marker="o"
    )

    ax.set_xlabel("Time (IST)")
    ax.set_ylabel("Price")
    plt.xticks(rotation=45)

    st.pyplot(fig)

    st.markdown("---")

    st.subheader("AI Market Insight")

    if change_percent > 1:
        st.success(
            f"{stock} is showing strong positive movement. "
            "This may indicate buying interest or positive market sentiment."
        )

        st.info(
            "Suggested Action: Monitor the stock for continued momentum, "
            "but avoid making quick decisions without checking portfolio risk."
        )

    elif change_percent > 0:
        st.success(
            f"{stock} is slightly positive in the selected interval. "
            "The stock is showing mild upward movement."
        )

        st.info(
            "Suggested Action: Continue tracking. This may be suitable for watchlist monitoring."
        )

    elif change_percent < -1:
        st.warning(
            f"{stock} is showing noticeable negative movement. "
            "This may indicate selling pressure or short-term volatility."
        )

        st.info(
            "Suggested Action: Review exposure before investing more. "
            "For existing holdings, check whether the fall is temporary or trend-based."
        )

    elif change_percent < 0:
        st.warning(
            f"{stock} is slightly negative in the selected interval. "
            "The stock is showing mild downward movement."
        )

        st.info(
            "Suggested Action: Wait and observe before taking action."
        )

    else:
        st.info(
            f"{stock} is stable in the selected interval."
        )

        st.info(
            "Suggested Action: No immediate action required. Continue monitoring."
        )

    st.markdown("---")

    st.subheader("Simple Explanation")

    st.write(
        f"""
        The selected stock is **{stock}**.  
        The latest available price is **{latest_price:.2f}**.  
        The price changed by **{price_change:.2f}**, which is **{change_percent:.2f}%** in the selected interval.  

        This data is fetched using Yahoo Finance through `yfinance`.  
        It is near real-time market data and may have slight delay depending on market availability.
        """
    )