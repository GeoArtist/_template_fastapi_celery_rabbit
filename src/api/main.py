from fastapi import FastAPI

from src.api.tasks import hello_task

app = FastAPI()


@app.get("/hello")
def hello(name: str = "world"):
    task = hello_task.delay(name)
    return {
        "message": "Task sent to Celery",
        "task_id": task.id,
    }
