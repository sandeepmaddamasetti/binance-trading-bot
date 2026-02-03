import argparse
from bot.logging_config import setup_logging
from bot.validators import validate_inputs
from bot.client import get_client
from bot.orders import place_order

def main():
    logger = setup_logging()
    parser = argparse.ArgumentParser()
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--qty", type=float, required=True)
    parser.add_argument("--price", type=float)
    
    args = parser.parse_args()

    try:
        # 1. Validate
        validate_inputs(args.symbol, args.side, args.type, args.qty, args.price)
        
        # 2. Connect
        client = get_client()
        
        # 3. Execute
        logger.info(f"Attempting {args.type} {args.side} for {args.symbol}")
        result = place_order(client, args.symbol, args.side, args.type, args.qty, args.price)
        
        if result:
            logger.info(f"Order Successful! ID: {result['orderId']}")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()