from pynamodb.models import Model
from pynamodb.attributes import UnicodeAttribute, NumberAttribute, MapAttribute, ListAttribute
from .config import Config
import logging

logger = logging.getLogger(__name__)

# =============================
# DynamoDB Base Configuration
# =============================
class BaseModel(Model):
    """
    Base class for all DynamoDB models
    """
    class Meta:
        table_name = None
        region = Config.AWS_REGION
        aws_access_key_id = Config.AWS_ACCESS_KEY_ID
        aws_secret_access_key = Config.AWS_SECRET_ACCESS_KEY
        host = getattr(Config, "DYNAMODB_ENDPOINT_URL", None)
        read_capacity_units = getattr(Config, "DYNAMO_READ_CAPACITY", 5)
        write_capacity_units = getattr(Config, "DYNAMO_WRITE_CAPACITY", 5)


def init_db():
    """
    Initialize (create) all DynamoDB tables if they do not exist
    """
    try:
        from app.models.user import UserModel

        # Create tables
        for model in [UserModel]:
            if not model.exists():
                model.create_table(read_capacity_units=5, write_capacity_units=5, wait=True)
                logger.info(f"✅ Created table: {model.Meta.table_name}")
            else:
                logger.info(f"ℹ️ Table already exists: {model.Meta.table_name}")

        print("DynamoDB tables initialized successfully")
    except Exception as e:
        logger.error(f"Database initialization failed: {e}")
        raise
