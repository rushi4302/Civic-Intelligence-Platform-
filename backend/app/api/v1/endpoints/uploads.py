from fastapi import APIRouter, UploadFile, File, HTTPException

from app.core.cloudinary import cloudinary


router = APIRouter(prefix="/uploads")


@router.post("/image")
async def upload_image(file: UploadFile = File(...)):
    try:
        result = cloudinary.uploader.upload(
            file.file,
            folder="civic_platform",
        )

        return {
            "image_url": result["secure_url"],
            "public_id": result["public_id"],
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Image upload failed: {str(e)}",
        )


