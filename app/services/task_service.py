from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.models import Task, TaskPriority, TaskStatus
from app.schemas.task import TaskCreate, TaskUpdate


def create_task(db: Session, task_data: TaskCreate) -> Task:
    task = Task(**task_data.model_dump())
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def get_task(db: Session, task_id: int) -> Task | None:
    return db.get(Task, task_id)


def get_tasks(
    db: Session,
    *,
    search: str | None = None,
    status: TaskStatus | None = None,
    priority: TaskPriority | None = None,
    skip: int = 0,
    limit: int = 20,
) -> list[Task]:
    statement = select(Task)

    if search:
        statement = statement.where(Task.title.ilike(f"%{search}%"))
    if status:
        statement = statement.where(Task.status == status)
    if priority:
        statement = statement.where(Task.priority == priority)

    statement = statement.order_by(Task.created_at.desc()).offset(skip).limit(limit)
    return list(db.scalars(statement).all())


def update_task(db: Session, task: Task, task_data: TaskUpdate) -> Task:
    changes = task_data.model_dump(exclude_unset=True)
    for field, value in changes.items():
        setattr(task, field, value)

    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task: Task) -> None:
    db.delete(task)
    db.commit()
