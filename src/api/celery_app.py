import os

from celery import Celery

# Broker RabbitMQ
broker_url = os.getenv("CELERY_BROKER_URL", "amqp://guest:guest@rabbitmq:5672//")
# Backend Redis
result_backend = os.getenv("CELERY_RESULT_BACKEND", "redis://redis:6379/1")

celery_app = Celery(
    "worker",
    broker=broker_url,
    backend=result_backend,
)

celery_app.conf.update(
    task_default_queue="default",
    task_default_exchange="default",
    task_default_exchange_type="direct",
    task_default_routing_key="default",
    task_default_queue_durable=True,
    task_acks_late=True,
    task_reject_on_worker_lost=True,
    worker_enable_prefetch_count_reduction=False,
    worker_prefetch_multiplier=1,
    broker_transport_options={"confirm_publish": True},
)


celery_app.autodiscover_tasks(["src.api"])
