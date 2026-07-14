from Bot.client import get_client

client = get_client()

try:
    client.futures_account()

    print("===================================")
    print("✅ Binance Futures Testnet Connected")
    print("Connection Successful")
    print("===================================")

except Exception as e:
    print("❌ Connection Failed")
    print(e)