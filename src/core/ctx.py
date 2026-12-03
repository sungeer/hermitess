from contextvars import ContextVar

task_id_var: ContextVar[str | None] = ContextVar('task_id', default=None)
