import uvicorn

if __name__ == "__main__":
    uvicorn.run("src.frameworks.fastapi.app:app", reload=True)