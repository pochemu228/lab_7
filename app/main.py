from fastapi import FastAPI
from routers import items, auth_demo
from config import APP_CONFIG
import uvicorn


app = FastAPI(
    title=APP_CONFIG["title"],
    description=APP_CONFIG["description"],
    version=APP_CONFIG["version"]
)


app.include_router(items.router, prefix="/items", tags=["Items"])
app.include_router(auth_demo.router, prefix="/auth", tags=["Authentication Demo"])

@app.get("/")
async def root():
    return {
        "message": "Welcome to Laba #7 - Basic Auth",
        "endpoints": [
            "/ - This page",
            "/items - Item management (GET public, POST/PUT/DELETE protected)",
            "/auth/info - Authentication information",
            "/auth/protected/basic - Basic Auth protected endpoint",
            "/auth/protected/bearer - Bearer Token protected endpoint"
        ],
        "docs": "/docs - Interactive API documentation with Swagger UI"
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)