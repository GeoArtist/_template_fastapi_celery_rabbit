import time

from src.api.celery_app import celery_app


@celery_app.task
def hello_task(name: str) -> str:
    time.sleep(2)
    return f"Hello {name} from Celery!"


