from fastapi import Request
from fastapi.responses import JSONResponse
from src.logger.logger import logger


async def catch_exception_middlware(request: Request, call_next):
    try:
        return await call_next(request)
    except Exception as e:
        logger.exception("UNHANDLED EXCEPTION")
        return JSONResponse(status_code=500, content={"error": str(e)})
