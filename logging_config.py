import logging

def setup_logging():
    logger = logging.getLogger("TradingBot")
    logger.setLevel(logging.INFO)
    
    # Create the file where logs are saved
    handler = logging.FileHandler("trading.log")
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    
    # Also show logs in the terminal
    console = logging.StreamHandler()
    console.setFormatter(formatter)
    logger.addHandler(console)
    
    return logger