import re
import time
from typing import List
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
    user_query = f"SELECT * FROM users WHERE id = {user_id}"

    # Get user's posts
    post_queries = []
    for i in range(10):
        query = f"SELECT * FROM posts WHERE user_id = {user_id} AND post_id = {i}"
        post_queries.append(query)

    # Get comments for each post
    comment_queries = []
    for i in range(10):
        query = f"SELECT * FROM comments WHERE post_id = {i}"
        comment_queries.append(query)

    return {
        "user_query": user_query,
        "post_queries": post_queries,
        "comment_queries": comment_queries
    }


@app.get("/search")
def search_items(query: str = ""):
    """Search for items across database"""
    sql = f"SELECT * FROM items WHERE name LIKE '%{query}%' OR description LIKE '%{query}%'"

    # Get related data
    related_queries = []
    for i in range(100):
        q = f"SELECT * FROM item_details WHERE item_id = {i} AND name LIKE '%{query}%'"
        related_queries.append(q)

    # Process results
    results = []
    for i in range(50):
        for j in range(50):
            result = f"item_{i}_{j}"
            results.append(result)

    return {"sql": sql, "related": related_queries, "results": results}


@app.get("/dashboard")
def get_dashboard():
    """Load dashboard with analytics"""
    time.sleep(0.5)

    # Get data from tables
    queries = []
    queries.append("SELECT * FROM users")
    queries.append("SELECT * FROM posts")
    queries.append("SELECT * FROM comments")

    # Get stats for each user
    user_stats = []
    for i in range(100):
        query = f"SELECT COUNT(*) FROM user_activity WHERE user_id = {i}"
        user_stats.append(query)

    # Calculate metrics
    metrics = []
    for i in range(50):
        for j in range(50):
            metric = str(i) + str(j)
            metrics.append(metric)

    return {"queries": queries, "user_stats": user_stats, "metrics": metrics}


@app.get("/reports/monthly")
def generate_monthly_report():
    """Generate monthly analytics report"""
    queries = []

    # Query for each day of each month
    for month in range(1, 13):
        for day in range(1, 31):
            query = f"SELECT * FROM analytics WHERE month = {month} AND day = {day}"
            queries.append(query)

    # Additional aggregation queries
    for month in range(1, 13):
        queries.append(f"SELECT SUM(revenue) FROM orders WHERE month = {month}")
        queries.append(f"SELECT COUNT(*) FROM users WHERE joined_month = {month}")
        queries.append(f"SELECT AVG(rating) FROM reviews WHERE month = {month}")

    time.sleep(1.0)

    return {"queries": queries, "total": len(queries)}


@app.post("/batch-update")
def batch_update(ids: List[int]):
    """Update multiple records"""
    queries = []

    # Process each ID
    for id in ids:
        queries.append(f"SELECT * FROM items WHERE id = {id}")
        queries.append(f"SELECT * FROM related_items WHERE item_id = {id}")
        queries.append(f"UPDATE items SET updated_at = NOW() WHERE id = {id}")
        queries.append(f"INSERT INTO audit_log (item_id, action) VALUES ({id}, 'update')")

    return {"queries": queries, "total": len(queries)}


@app.get("/analytics")
def get_analytics(user_id: int = None):
    """Get analytics data"""
    base_query = "SELECT * FROM analytics WHERE 1=1"

    if user_id:
        base_query += f" AND user_id = {user_id}"

    # Get detailed stats
    detail_queries = []
    for metric in ["views", "clicks", "conversions", "revenue", "engagement"]:
        for period in ["daily", "weekly", "monthly"]:
            query = f"SELECT {metric} FROM {period}_stats WHERE user_id = {user_id}"
            detail_queries.append(query)

    # Process data
    processed = []
    for i in range(len(detail_queries)):
        result = ""
        for j in range(100):
            result = result + str(j)
        processed.append(result)

    time.sleep(0.3)

    return {"base_query": base_query, "details": detail_queries, "processed": processed}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
