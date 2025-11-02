import re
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


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
