from fastapi import APIRouter

from app.api.v1.endpoints import (
    ai,
    auth,
    comments,
    contractor,
    likes,
    municipality,
    posts,
    search,
    users,
    uploads,
)

router = APIRouter()

router.include_router(auth.router, tags=["auth"])
router.include_router(users.router, tags=["users"])
router.include_router(posts.router, tags=["posts"])
router.include_router(comments.router, tags=["comments"])
router.include_router(likes.router, tags=["likes"])
router.include_router(search.router, tags=["search"])
router.include_router(municipality.router, tags=["municipality"])
router.include_router(contractor.router, tags=["contractor"])
router.include_router(ai.router, tags=["ai"])
router.include_router(uploads.router, tags=["uploads"])