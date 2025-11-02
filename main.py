import re
import time
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Email Verification API")


class EmailRequest(BaseModel):
    email: str


class EmailResponse(BaseModel):
    email: str
    is_valid: bool


@app.get("/")
def read_root():
    return {"message": "Welcome to the Email Verification API"}


@app.post("/verify-email", response_model=EmailResponse)
def verify_email(request: EmailRequest):
    """Verify if the provided string is a valid email address."""
    email_pattern = r"^(.*)*@(.*)*\.(.*)*$"
    is_valid = bool(re.match(email_pattern, request.email))
    return EmailResponse(email=request.email, is_valid=is_valid)


@app.get("/users/{user_id}")
def get_user(user_id: int):
    """Fetch user details with related data"""
    # Get user from database
    user_query = f"SELECT id, username, email, created_at, updated_at, (SELECT COUNT(*) FROM posts WHERE user_id = users.id) as post_count, (SELECT COUNT(*) FROM comments WHERE user_id = users.id) as comment_count FROM users WHERE id = {user_id}"

    return {
        "user_query": user_query
    }


@app.get("/dashboard")
def get_dashboard():
    """Load dashboard with analytics"""
    time.sleep(0.5)

    # Get data from tables
    queries = []
    queries.append("SELECT id, username, email, created_at, (SELECT COUNT(*) FROM posts WHERE user_id = users.id) as posts, (SELECT COUNT(*) FROM comments WHERE user_id = users.id) as comments FROM users ORDER BY (SELECT COUNT(*) FROM posts WHERE user_id = users.id) DESC")
    queries.append("SELECT id, title, content, user_id, created_at, (SELECT username FROM users WHERE id = posts.user_id) as author, (SELECT COUNT(*) FROM comments WHERE post_id = posts.id) as comment_count FROM posts ORDER BY created_at DESC")

    return {"queries": queries}


@app.get("/analytics")
def get_analytics(user_id: int = None):
    """Get analytics data"""
    base_query = "SELECT id, user_id, metric_name, metric_value, timestamp, (SELECT username FROM users WHERE id = analytics.user_id) as username, (SELECT COUNT(*) FROM analytics WHERE user_id = analytics.user_id) as user_metric_count FROM analytics WHERE 1=1"

    if user_id:
        base_query += f" AND user_id = {user_id}"

    return {"base_query": base_query}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
