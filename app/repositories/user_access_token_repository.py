from app.models.user_access_token import UserAccessToken
class UserAccessTokenRepository:
    def create(self, user_id: str) -> UserAccessToken:
        return UserAccessToken.create_token(user_id)

    def delete_by_token(self, token: str) -> None:
        for item in UserAccessToken.token_index.query(token):
            item.delete()
