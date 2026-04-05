from fastapi import APIRouter, Request
from authlib.integrations.starlette_client import OAuth
from starlette.responses import RedirectResponse
import urllib.parse

router = APIRouter()

oauth = OAuth()

#  Register Google OAuth
oauth.register(
    name="google",
    client_id="MY CLIENT ID",
    client_secret="MY CLIENT SECRET",
    server_metadata_url="MY DISCOVERY URL",
    client_kwargs={
        "scope": "openid email profile"
    },
)

# 🔹 Login route
@router.get("/login")
async def login(request: Request):
    redirect_uri ="URL FOR CALLBACK"  # e.g., "http://localhost:8000/auth/callback"
    return await oauth.google.authorize_redirect(request, redirect_uri)

# 🔹 Callback route
@router.get("/auth/callback")
async def auth_callback(request: Request):
    try:
        token = await oauth.google.authorize_access_token(request)
        user = token.get("userinfo")
        
        email = user.get("email", "")
        
        # Save user in session (optional now since Streamlit uses query params)
        request.session["user"] = dict(user)

        # Redirect to Streamlit with email in query parameter for simple assignment simulation
        safe_email = urllib.parse.quote(email)
        return RedirectResponse(url=f"http://localhost:8501/?email={safe_email}")

    except Exception as e:
        print("OAuth Error:", e)
        return {"error": str(e)}

@router.get("/logout")
async def logout(request: Request):
    request.session.clear()
    return RedirectResponse(url="http://localhost:8501/")