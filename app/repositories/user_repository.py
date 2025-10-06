from datetime import datetime, timezone
from typing import Dict, Optional, Tuple, List
from uuid import uuid4
from app.models.user import User


class UserRepository:
    """Repository cho DynamoDB bằng PynamoDB"""

    def get_by_id(self, user_id: str) -> Optional[User]:
        try:
            return User.get(user_id)
        except User.DoesNotExist:
            return None

    def get_by_email(self, email: str) -> Optional[User]:
        results = User.email_index.query(email)
        return next(results, None)

    def get_by_account(self, name: str) -> Optional[User]:
        for user in User.scan(User.name == name):
            return user
        return None

    def update_password(self, user_id: str, password: str) -> Optional[User]:
        user = self.get_by_id(user_id)
        if not user:
            return None
        user.update(actions=[User.password.set(password)])
        return user

    def create(self, email: str, register_type: str, role_id: int = 2, password: Optional[str] = None) -> Optional[User]:
        name = email.split("@")[0] if "@" in email else email
        user = User(
            id=str(uuid4()),
            name=name,
            email=email,
            password=password,
            avatar=None,
            is_active=1,
            is_deleted=0,
            role_id=role_id,
            created_at=datetime.now(timezone.utc),
        )
        user.save()
        return user

    def create_google_user(self, email: str, name: str, google_id: str, role_id: int = 2) -> Optional[User]:
        user = User(
            id=str(uuid4()),
            name=name,
            email=email,
            avatar=None,
            is_active=1,
            is_deleted=0,
            register_type=RegisterType.GOOGLE,
            role_id=role_id,
            created_at=datetime.now(timezone.utc),
        )
        user.save()
        return user

    def delete(self, user_id: str) -> Optional[User]:
        user = self.get_by_id(user_id)
        if not user:
            return None
        user.update(actions=[User.is_deleted.set(1)])
        return user

    def get_user_list(
            self,
            limit: int,
            last_evaluated_key: Optional[Dict[str, str]] = None
        ) -> Tuple[List[User], Optional[Dict[str, str]]]:
            scan_kwargs = {
                "filter_condition": (User.is_deleted == 0) & (User.role_id == 2),
                "limit": limit,
            }

            if last_evaluated_key:
                scan_kwargs["last_evaluated_key"] = last_evaluated_key

            result = User.scan(**scan_kwargs)

            items = list(result)
            next_key = result.last_evaluated_key  # sẽ là None nếu hết dữ liệu

            return items, next_key

    def get_admin_user(self) -> Optional[User]:
        for user in User.scan(User.role_id == 1 & (User.is_deleted == 0)):
            return user
        return None

    def update_admin_user(self, name: Optional[str], password: Optional[str]) -> Optional[User]:
        admin_user = self.get_admin_user()
        if not admin_user:
            return None

        actions = []
        if name:
            actions.append(User.name.set(name))
        if password:
            actions.append(User.password.set(password))
        if actions:
            admin_user.update(actions=actions)
        return admin_user
