from pynamodb.models import Model
from pynamodb.attributes import UnicodeAttribute, NumberAttribute, UTCDateTimeAttribute
from app.common.config import Config

class User(Model):
    class Meta:
        table_name = "users"
        region = Config.AWS_REGION
        host = Config.DYNAMODB_ENDPOINT_URL

    id = UnicodeAttribute(hash_key=True)
    name = UnicodeAttribute(null=True)
    email = UnicodeAttribute(null=True)
    password = UnicodeAttribute(null=True)
    role_id = NumberAttribute(default=2)
    is_deleted = NumberAttribute(default=0)
    created_at = UTCDateTimeAttribute()
