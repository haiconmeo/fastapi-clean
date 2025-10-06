import os
import logging
from dotenv import load_dotenv

logging = logging.getLogger(__name__)

load_dotenv()


class Config:
    API_PORT = int(os.getenv("API_PORT", 8002))
    ADMIN_PORT = int(os.getenv("ADMIN_PORT", 8001))
    BASE_URL = os.getenv("BASE_URL", "")
    DEBUG = os.getenv("DEBUG", "true").lower() == "true"
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

    # AWS Configuration
    AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID")
    AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")
    AWS_REGION = os.getenv("AWS_REGION", "us-east-1")
    DYNAMODB_ENDPOINT_URL = os.getenv("DYNAMODB_ENDPOINT_URL")  # For local development with DynamoDB Local


    # Database connection pool settings
    DB_POOL_SIZE = int(os.getenv("DB_POOL_SIZE", 20))
    DB_MAX_OVERFLOW = int(os.getenv("DB_MAX_OVERFLOW", 30))
    DB_POOL_TIMEOUT = int(os.getenv("DB_POOL_TIMEOUT", 30))
    DB_POOL_RECYCLE = int(os.getenv("DB_POOL_RECYCLE", 3600))
    DB_POOL_PRE_PING = os.getenv("DB_POOL_PRE_PING", "true").lower() == "true"

    REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
    REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))
    REDIS_DB = int(os.getenv("REDIS_DB", 0))

    # No authentication required paths
    # Can be overridden with NO_AUTH_PATHS environment variable (comma-separated)
    _default_no_auth_paths = [
        "/",
        "/health",
        "/docs",
        "/openapi.json",
        "/redoc",
        "/api/auth/email/send-captcha",
        "/api/auth/email/sign",
        "/api/auth/account/sign",
        "/api/auth/email/send_captcha",
        "/api/auth/google/sign",
        "/api/web/mcp_services",
        "/api/web/mcp_service_info",
        "/api/payment/callback_stripe",
        # "/api/payment/callback_alipay",
    ]

    # Support custom no-auth paths via environment variable
    _env_no_auth_paths = os.getenv("NO_AUTH_PATHS", "")
    NO_AUTH_PATHS = (
        [path.strip() for path in _env_no_auth_paths.split(",") if path.strip()] if _env_no_auth_paths else _default_no_auth_paths
    )
    NO_AUTH_PREFIX_PATH=[
        "/uploads/",
        "/api/common/"
    ]
