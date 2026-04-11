import uuid
from typing import Any
from datetime import datetime

from src.core.enums import TaskPriority, TaskStatus
from src.core.descriptors import (
    TaskIdDescriptor,
    DescriptionDescriptor,
    CreatedAtDescriptor,
    PriorityDescriptor,
    StatusDescriptor,
)


class Task:
    __slots__ = (
        "_id",
        "_description",
        "_priority",
        "_status",
        "_created_at",
    )

    id = TaskIdDescriptor()
    description = DescriptionDescriptor()
    priority = PriorityDescriptor()
    status = StatusDescriptor()
    created_at = CreatedAtDescriptor()

    def __init__(
            self,
            description: str,
            priority: TaskPriority = TaskPriority.normal,
    ):
        self._id = uuid.uuid4()
        self._created_at = datetime.now()

        self.description = description
        self.priority = priority
        self.status = TaskStatus.new


    @property
    def is_closed(self) -> bool:
        return self.status in {TaskStatus.done, TaskStatus.cancelled}

    def __repr__(self) -> str:
        return f"Task(description={self.description!r}, priority={self.priority!r})"
