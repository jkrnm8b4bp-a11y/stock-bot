import schedule
import time
from stock_list import stocks
from analyzer import analyze_stock
from notifier import send_message


def run_stock_check():
    print("開始掃描股票...")

    for stock in stocks:
        result = analyze_stock(stock)

        if result:
            analysis = result["analysis"]

            message = f"""📊 股票分析報告

股票：{result['stock']}
目前價格：{result['price']}
🎯 分析師目標價：{result['target_price']}
潛在漲幅：{result['upside']}%
目標價評級：{result['target_signal']}

📈 技術指標分析
RSI：
  數值：{analysis['RSI']['value']}
  建議：{analysis['RSI']['signal']}
MACD：
  數值：{analysis['MACD']['value']}
  建議：{analysis['MACD']['signal']}
KD：
  K值：{analysis['KD']['K']}
  D值：{analysis['KD']['D']}
  建議：{analysis['KD']['signal']}
均線：
  MA20：{analysis['MA']['MA20']}
  MA60：{analysis['MA']['MA60']}
  建議：{analysis['MA']['signal']}

📍 交易計畫
停損價（Stop Loss）：{result['stop_loss']}
停利價（Take Profit）：{result['take_profit']}
風險報酬比（Risk/Reward）：{result['risk_reward']}

📌 綜合評分：{result['score']}
✅ 最終建議：{result['final_signal']}"""

            send_message(message)
            print(stock, result["final_signal"])

        else:
            print(stock, "no data")


schedule.every().day.at("08:30").do(run_stock_check)

if __name__ == "__main__":
    run_stock_check()

    print("⏰ 定時排程啟動，每天 08:30 自動分析...")
    while True:
        schedule.run_pending()
        time.sleep(60)