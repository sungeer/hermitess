"""submit a time-consuming task"""
import os
import uuid

from celery import Celery

BROKER_URL = os.getenv('CELERY_BROKER_URL', 'redis://127.0.0.1:6379/1')
BACKEND_URL = os.getenv('CELERY_RESULT_BACKEND', 'redis://127.0.0.1:6379/2')

celery = Celery(broker=BROKER_URL, backend=BACKEND_URL)


def main():
    task_id = str(uuid.uuid4())
    celery.send_task('demo.sleep', kwargs={'seconds': 5}, task_id=task_id)
    print(task_id)


if __name__ == '__main__':
    main()
