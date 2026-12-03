from celery import Celery

from src import settings
from src.core.logging import setup_logger


def create_app():
    celery = Celery(
        'solo-threaded',
        broker=settings.CELERY_BROKER_URL,
        backend=settings.CELERY_RESULT_BACKEND,
        include=list(settings.CELERY_INCLUDE),  # register task
    )

    setup_logger()

    celery.conf.update(
        # the backend submits tasks only through the 'task name' string
        task_serializer='json',
        result_serializer='json',
        accept_content=['json'],
        # results are kept in redis
        task_ignore_result=settings.CELERY_TASK_IGNORE_RESULT,
        result_expires=settings.RESULT_EXPIRES,
        task_track_started=True,
        # no ack will resend
        task_acks_late=True,
        worker_prefetch_multiplier=settings.WORKER_PREFETCH_MULTIPLIER,
        broker_transport_options={
            'visibility_timeout': settings.BROKER_VISIBILITY_TIMEOUT,
        },
        broker_connection_retry_on_startup=True,
        # single process with multithreaded
        worker_pool='threads',
        worker_concurrency=settings.WORKER_CONCURRENCY,
    )

    return celery


app = create_app()
