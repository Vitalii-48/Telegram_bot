from aiogram import Router
from . import anketa, formatting, inline, media, menu

router = Router()
router.include_routers(
    menu.router,
    anketa.router,
    formatting.router,
    inline.router,
    media.router
)