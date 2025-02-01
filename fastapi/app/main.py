from fastapi import FastAPI
from app.api.routes import router  # ✅ Ensure this import is correct

app = FastAPI(title="AI-Paint Backend", version="1.0.0")

# Register API routes
app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
