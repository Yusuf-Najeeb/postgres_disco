from fastapi import APIRouter
from api.routes.health import router as health_router
from api.routes.db_info import router as db_info
from modules.products.router import router as products_router
from modules.chat.router import router as chat_router
from modules.users.router import router as users_router
from modules.auth.router import router as auth_router

router = APIRouter(prefix="/api/v1")
router.include_router(health_router)
router.include_router(db_info)
router.include_router(products_router)
router.include_router(chat_router)
router.include_router(users_router)
router.include_router(auth_router)
