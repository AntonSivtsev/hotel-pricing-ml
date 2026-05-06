from src.logger import get_logger

logger = get_logger()

def send_to_channel_manager(df):
    """
    Stub for channel manager integration.

    In real life:
    - API request to channel manager (e.g., TravelLine, Bnovo, Kontur Hotel)
    - Authentication
    - Rate update

    Here:
    - just print first rows
    """

    logger.info("\n[Channel Manager] Sending prices...\n")

    logger.info("\n%s", df.head())

    logger.info("\n[Channel Manager] Done (stub).")