import os
from pathlib import Path

from dotenv import load_dotenv

VERSION = '26.1203.1534'

BASE_DIR = Path(__file__).resolve().parent.parent

dotenv_path = BASE_DIR / '.env'
if dotenv_path.exists():
    load_dotenv(dotenv_path)


ENVIRONMENTS = ('development', 'testing', 'production')
ENVIRONMENT = os.getenv('ENVIRONMENT')
if ENVIRONMENT not in ENVIRONMENTS:
    raise ValueError(f'Invalid ENVIRONMENT: {ENVIRONMENT}')


def _as_bool(value: str) -> bool:
    return value.strip().lower() in ('1', 'true', 'yes', 'on')


def _as_int(value: str) -> int:
    return int(value.strip())


LOG_DIR = Path(os.getenv('LOG_DIR', default=str(BASE_DIR / 'logs')))

# redis broker and result backend
REDIS_URL = os.getenv('REDIS_URL', 'redis://127.0.0.1:6379/0')
CELERY_BROKER_URL = os.getenv('CELERY_BROKER_URL', REDIS_URL)
CELERY_RESULT_BACKEND = os.getenv('CELERY_RESULT_BACKEND', REDIS_URL)

# worker
WORKER_CONCURRENCY = _as_int(os.getenv('WORKER_CONCURRENCY', '8'))
WORKER_PREFETCH_MULTIPLIER = _as_int(os.getenv('WORKER_PREFETCH_MULTIPLIER', '1'))

# task and result
CELERY_TASK_IGNORE_RESULT = _as_bool(os.getenv('CELERY_TASK_IGNORE_RESULT', '0'))  # 0 -> save
RESULT_EXPIRES = _as_int(os.getenv('RESULT_EXPIRES', '86400'))  # save 24h

# no ack will resend
BROKER_VISIBILITY_TIMEOUT = _as_int(os.getenv('BROKER_VISIBILITY_TIMEOUT', '3600'))

# register
CELERY_INCLUDE = ('src.tasks.sleep',)
