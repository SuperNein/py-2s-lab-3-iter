from typing import Optional, Iterator, Iterable

from src.core.models import Task


class TaskQueue:
    __slots__ = ("_tasks",)

    def __init__(self, tasks: Optional[Iterable[Task]] = None):
        self._tasks = []
        if tasks is not None:
            self.extend(tasks)

    def __iter__(self) -> Iterator[Task]:
        return iter(self._tasks)

    def __len__(self) -> int:
        return len(self._tasks)

    def __add__(self, other: Iterable[Task]) -> TaskQueue:
        new_queue = self.copy()
        new_queue.extend(other)
        return new_queue

    def __iadd__(self, other: Iterable[Task]) -> TaskQueue:
        self.extend(other)
        return self

    def extend(self, tasks: Iterable[Task]) -> None:
        if not isinstance(tasks, Iterable):
            raise TypeError(
                f"Can only extend TaskQueue with Iterable, not {type(tasks)}"
            )
        for task in tasks:
            self.push(task)

    def push(self, task: Task) -> None:
        if not isinstance(task, Task):
            raise TypeError(f"TaskQueue must store Task, not {type(task)}")
        self._tasks.append(task)

    def pop(self) -> Task:
        if not self._tasks:
            raise IndexError("TaskQueue is empty")
        return self._tasks.pop(0)

    def peek(self) -> Task:
        if not self._tasks:
            raise IndexError("TaskQueue is empty")
        return self._tasks[0]

    def copy(self) -> TaskQueue:
        return TaskQueue(self._tasks.copy())

    def __repr__(self) -> str:
        return f"TaskQueue(tasks={self._tasks!r})"
