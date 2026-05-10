from linebot.v3.messaging import ApiClient, Configuration, MessagingApi, TextMessage, BroadcastRequest
import os

LINE_CHANNEL_ACCESS_TOKEN = os.getenv("LINE_CHANNEL_ACCESS_TOKEN")
configuration = Configuration(access_token=LINE_CHANNEL_ACCESS_TOKEN)

def send_message(message):
    try:
        with ApiClient(configuration) as api_client:
            line_bot_api = MessagingApi(api_client)
            line_bot_api.broadcast(
                BroadcastRequest(
                    messages=[TextMessage(text=message)]
                )
            )
        print("✅ 訊息發送成功")
    except Exception as e:
        print("LINE 發送失敗:", e)