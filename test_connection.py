from Bot.client import get_client

try:
    client = get_client()

    account_info = client.futures_account()

    print("✅ Connected Successfully!")
    print(account_info)

except Exception as e:
    print("❌ Connection Failed")
    print(e)