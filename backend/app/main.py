from fastapi import FastAPI

app = FastAPI(title="Email Threat Forensics API")


@app.get("/")
def root():
    return {
        "message": "Email Threat Forensics API is running"
    }