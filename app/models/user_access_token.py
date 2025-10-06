import uuid
from datetime import datetime, timedelta, timezone
from pynamodb.models import Model
from pynamodb.attributes import (
    UnicodeAttribute,
    UTCDateTimeAttribute,
)
from app.common.config import Config


class UserAccessToken(Model):
    class Meta:
        table_name = "user_access_tokens"
        region = Config.AWS_REGION
        host = Config.DYNAMODB_ENDPOINT_URL
        aws_access_key_id = Config.AWS_ACCESS_KEY_ID
        aws_secret_access_key = Config.AWS_SECRET_ACCESS_KEY

    id = UnicodeAttribute(hash_key=True)
    user_id = UnicodeAttribute()
    token = UnicodeAttribute()
    expire_at = UTCDateTimeAttribute()

    @classmethod
    def create_token(cls, user_id: str):
        """Tạo token mới, tự động hết hạn sau 30 ngày"""
        token = cls(
            id=str(uuid.uuid4()),
            user_id=user_id,
            token=str(uuid.uuid4()),
            expire_at=datetime.now(timezone.utc) + timedelta(days=30),
        )
        token.save()
        return token
