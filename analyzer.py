import yfinance as yf
from ta.momentum import RSIIndicator, StochasticOscillator
from ta.trend import MACD


def analyze_stock(stock_id):
    ticker = yf.Ticker(stock_id)

    df = ticker.history(period="6mo", interval="1d")

    if df.empty:
        return None

    close = df["Close"].squeeze()
    high = df["High"].squeeze()
    low = df["Low"].squeeze()

    latest_price = float(close.iloc[-1])
    score = 0
    analysis = {}

    # ================= 分析師目標價 =================
    try:
        info = ticker.info
        target_price = info.get("targetMeanPrice", None)

        if target_price:
            upside = (target_price - latest_price) / latest_price * 100

            if upside > 10:
                target_signal = "BUY"
            elif upside < 0:
                target_signal = "SELL"
            else:
                target_signal = "HOLD"
        else:
            target_price = None
            upside = None
            target_signal = "N/A"
    except:
        target_price = None
        upside = None
        target_signal = "N/A"

    # ================= RSI =================
    rsi = RSIIndicator(close).rsi()
    latest_rsi = float(rsi.iloc[-1])

    if latest_rsi < 30:
        score += 1
        rsi_signal = "BUY"
    elif latest_rsi > 70:
        score -= 1
        rsi_signal = "SELL"
    else:
        rsi_signal = "HOLD"

    analysis["RSI"] = {"value": round(latest_rsi, 2), "signal": rsi_signal}

    # ================= MACD =================
    macd = MACD(close)
    macd_line = macd.macd()
    signal_line = macd.macd_signal()

    if macd_line.iloc[-1] > signal_line.iloc[-1]:
        score += 1
        macd_signal = "BUY"
    else:
        score -= 1
        macd_signal = "SELL"

    analysis["MACD"] = {
        "value": round(float(macd_line.iloc[-1]), 2),
        "signal": macd_signal
    }

    # ================= KD =================
    stoch = StochasticOscillator(high, low, close)
    k = float(stoch.stoch().iloc[-1])
    d = float(stoch.stoch_signal().iloc[-1])

    if k > d:
        score += 1
        kd_signal = "BUY"
    else:
        score -= 1
        kd_signal = "SELL"

    analysis["KD"] = {"K": round(k, 2), "D": round(d, 2), "signal": kd_signal}

    # ================= MA =================
    ma20 = float(close.rolling(20).mean().iloc[-1])
    ma60 = float(close.rolling(60).mean().iloc[-1])

    if ma20 > ma60:
        score += 1
        ma_signal = "BUY"
    else:
        score -= 1
        ma_signal = "SELL"

    analysis["MA"] = {
        "MA20": round(ma20, 2),
        "MA60": round(ma60, 2),
        "signal": ma_signal
    }

    # ================= 交易計畫 =================
    stop_loss = ma20
    take_profit = target_price if target_price else latest_price * 1.15
    risk = latest_price - stop_loss
    reward = take_profit - latest_price
    risk_reward = reward / risk if risk > 0 else None

    # ================= 最終結論 =================
    if score >= 3:
        final_signal = "BUY"
    elif score <= -2:
        final_signal = "SELL"
    else:
        final_signal = "HOLD"

    return {
        "stock": stock_id,
        "price": round(latest_price, 2),
        "target_price": round(target_price, 2) if target_price else "N/A",
        "upside": round(upside, 2) if upside else "N/A",
        "target_signal": target_signal,
        "score": score,
        "final_signal": final_signal,
        "analysis": analysis,
        "stop_loss": round(stop_loss, 2),
        "take_profit": round(take_profit, 2),
        "risk_reward": round(risk_reward, 2) if risk_reward else "N/A"
    }