from binance.client import Client
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()

API_KEY = os.getenv("API_KEY")
SECRET_KEY = os.getenv("SECRET_KEY")


def get_client():
    """
    Create and return a Binance Futures Testnet client.
    """
    client = Client(API_KEY, SECRET_KEY)

    # Connect to Binance Futures Testnet
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    return client