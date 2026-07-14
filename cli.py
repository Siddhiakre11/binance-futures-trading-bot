import argparse
from Bot.orders import place_order
from Bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
)


def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True, help="Trading Symbol")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    side = validate_side(args.side)
    order_type = validate_order_type(args.type)
    quantity = validate_quantity(args.quantity)

    print("\n========== ORDER REQUEST ==========")
    print(f"Symbol    : {args.symbol}")
    print(f"Side      : {side}")
    print(f"Type      : {order_type}")
    print(f"Quantity  : {quantity}")

    if order_type == "LIMIT":
        print(f"Price     : {args.price}")

    print("===================================")

    response = place_order(
        symbol=args.symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=args.price,
        
    )

    print("\n========== ORDER RESPONSE ==========")

    if "error" in response:
        print("❌ Order Failed")
        print(response["error"])
    else:
        print("✅ Order Placed Successfully")
        print("Order ID:", response.get("orderId"))
        print("Status:", response.get("status"))
        print("Executed Qty:", response.get("executedQty"))
        avg_price = response.get("avgPrice") or "N/A"
        print(f"Average Price : {avg_price}")
        print("====================================")


if __name__ == "__main__":
    main()