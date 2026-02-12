from logger import logger

def place_market_order(symbol, side, quantity):
    logger.info(f"MARKET ORDER | {side} | {symbol} | qty={quantity}")
    return {
        "type": "MARKET",
        "symbol": symbol,
        "side": side,
        "quantity": quantity,
        "status": "SUCCESS"
    }

def place_limit_order(symbol, side, quantity, price):
    logger.info(f"LIMIT ORDER | {side} | {symbol} | qty={quantity} | price={price}")
    return {
        "type": "LIMIT",
        "symbol": symbol,
        "side": side,
        "quantity": quantity,
        "price": price,
        "status": "SUCCESS"
    }