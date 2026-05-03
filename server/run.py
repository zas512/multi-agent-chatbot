import sys
import uvicorn

if __name__ == "__main__":
    try:
        uvicorn.run(
            "src.main:app",
            host="127.0.0.1",
            port=4000,
            reload=True,
            log_level="debug",
        )
    except KeyboardInterrupt:
        sys.exit(0)
