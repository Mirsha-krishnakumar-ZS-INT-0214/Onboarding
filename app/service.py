import logging
from .models import User

logger = logging.getLogger(__name__)

def process_user(data: dict) -> User:
    try:
        user = User(**data)
        logger.info(f"Processing user {user.id}")
        return user
    except Exception as e:
        logger.error("Failed to process user", exc_info=e)
        raise
