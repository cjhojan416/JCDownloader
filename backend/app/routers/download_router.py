from fastapi import APIRouter, BackgroundTasks
from fastapi.responses import FileResponse
from app.models.download_request import DownloadRequest
from app.services.downloader_service import download_media, clean_temp_file


router = APIRouter(prefix="/download", tags=["Download"])


@router.post("/")
async def download(request: DownloadRequest, background_tasks: BackgroundTasks):

    file_path = download_media(request.url, request.format)

    # programar limpieza después de responder
    background_tasks.add_task(clean_temp_file, file_path)

    return FileResponse(
        path=file_path,
        filename=file_path.split("\\")[-1],
        media_type="application/octet-stream"
    )
