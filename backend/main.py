from fastapi import FastAPI
from app.routers import download_router

app = FastAPI(title="JCDownloader API")

app.include_router(download_router.router)