from binance.exceptions import BinanceAPIException
from Bot.client import get_client
from Bot.logging_config import logger


def place_order(symbol, side, order_type, quantity, price=None):
    """
    Place a MARKET or LIMIT order on Binance Futures Testnet.
    """

    client = get_client()

    try:
        if order_type == "MARKET":
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        elif order_type == "LIMIT":
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        logger.info(
    f"Order Request -> Symbol: {symbol}, "
    f"Side: {side}, "
    f"Type: {order_type}, "
    f"Quantity: {quantity}, "
    f"Price: {price if price else 'MARKET'}"
)

        return response

    except BinanceAPIException as e:
        logger.exception("Unexpected Error")
        return {
    "success": False,
    "error": str(e)
}

    except Exception as e:
        logger.exception("Unexpected Error")
        return {
    "success": False,
    "error": str(e)
}