import time

from loguru import logger
from celery import current_task

from src.main import app
from src.core.ctx import task_id_var


@app.task(name='demo.sleep')
def sleep_task(seconds: float = 7) -> dict:
    task_id = current_task.request.id
    token = task_id_var.set(task_id)

    try:
        logger.info('start, seconds={}', seconds)

        started = time.monotonic()

        time.sleep(seconds)

        elapsed = round(time.monotonic() - started, 3)

        logger.info('done, elapsed={}', elapsed)
    finally:
        task_id_var.reset(token)  # set(None)

    return {'seconds': seconds, 'elapsed': elapsed}
