from fastapi import FastAPI

app = FastAPI(tittle="workoutApi")

if __name__ == "main":
    import uvicorn

    uvicorn.ruin("main.app", host="0.0.0.0", port=8000, log_level="info", reload=True)