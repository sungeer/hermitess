"""submit a time-consuming task"""
import os

from celery import Celery

BROKER_URL = os.getenv('CELERY_BROKER_URL', 'redis://127.0.0.1:6379/1')
BACKEND_URL = os.getenv('CELERY_RESULT_BACKEND', 'redis://127.0.0.1:6379/2')

celery = Celery(broker=BROKER_URL, backend=BACKEND_URL)


def main():
    result = celery.send_task(
        'demo.sleep',
        kwargs={'seconds': 5}
    )
    print(result.id)


if __name__ == '__main__':
    main()
