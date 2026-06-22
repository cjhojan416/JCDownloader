from pydantic import BaseModel

class DownloadRequest(BaseModel):
    url: str
    format: str  # "mp4" o "mp3"