import logging

logger = logging.getLogger("TradingBot")

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        if order_type.upper() == "MARKET":
            response = client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type='MARKET',
                quantity=quantity
            )
        else:
            response = client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type='LIMIT',
                quantity=quantity,
                price=price,
                timeInForce='GTC'
            )
        return response
    except Exception as e:
        logger.error(f"Binance API Error: {e}")
        return None