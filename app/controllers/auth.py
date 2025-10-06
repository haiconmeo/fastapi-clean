from fastapi import APIRouter, Depends, Request, Body
from app.common.utils.response_utils import ResponseUtils
from app.services.auth_service import AuthService
from app.utils.user_utils import UserUtils

router = APIRouter()


def get_auth_service() -> AuthService:
    return AuthService()



@router.post("/account/sign", response_model=dict)
def account_login(body: dict = Body(...), auth_service: AuthService = Depends(get_auth_service)):
    """Authenticate user via username and password."""
    name = body.get("name")
    password = body.get("password")
    if not name or not password:
        return ResponseUtils.error(message="account and password required", code=400)
    token = auth_service.account_login(name, password)
    if token:
        return ResponseUtils.success({"user_token": token})
    else:
        return ResponseUtils.error(message="login failed", code=401)


@router.post("/google/sign", response_model=dict)
def google_login(request: Request, body: dict = Body(...), auth_service: AuthService = Depends(get_auth_service)):
    """Authenticate user via Google OAuth2 authorization code."""
    code = body.get("code")
    state = body.get("state")
    redirect_uri = body.get("redirect_uri")
    if not redirect_uri:
        return ResponseUtils.error(message="redirect_uri not found", code=400)
    if not code or not state:
        return ResponseUtils.error(message="code and state required", code=400)
    token = auth_service.google_login(redirect_uri, code, state)
    if token:
        return ResponseUtils.success({"user_token": token})
    else:
        return ResponseUtils.error(message=f"login failed: {redirect_uri}", code=401)


@router.delete("/logout", response_model=dict)
def logout(request: Request, auth_service: AuthService = Depends(get_auth_service)):
    """Log out current authenticated user."""
    user_token = UserUtils.get_request_user_token(request)
    auth_service.logout(user_token)
    return ResponseUtils.success(message="Logout successful")
