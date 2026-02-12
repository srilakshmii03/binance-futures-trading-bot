from client import MockBinanceClient
from orders import place_market_order, place_limit_order

def main():
    print("=== Trading Bot Started ===")

    client = MockBinanceClient()
    print(client.connect())

    symbol = input("Enter symbol (e.g. BTCUSDT): ").upper()
    side = input("Enter side (BUY / SELL): ").upper()
    order_type = input("Enter order type (MARKET / LIMIT): ").upper()
    quantity = float(input("Enter quantity: "))

    if order_type == "MARKET":
        result = place_market_order(symbol, side, quantity)

    elif order_type == "LIMIT":
        price = float(input("Enter price: "))
        result = place_limit_order(symbol, side, quantity, price)

    else:
        print("Invalid order type")
        return

    print("Order Result:")
    print(result)

if __name__ == "__main__":
    main()