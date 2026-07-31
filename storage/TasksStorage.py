# create organization storage
from schemas.tasks import Task, TaskUpdate


class TasksStorage:
    def __init__(self):
        self.tasks: list[Task] = []
        self.next_id = 1

    def add_task(self, task: Task):
        task.id = self.next_id
        self.tasks.append(task)
        self.next_id += 1
        return task

    def get_tasks(self):
        return self.tasks

    def get_task(self, task_id: int) -> Task | None:
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def get_task_by_project_id(self, project_id: int) -> Task | None:
        for task in self.tasks:
            if task.project_id == project_id:
                return task
        return None

    def update_task(self, task_id: int, task: TaskUpdate):
        task_to_update = self.get_task(task_id)
        if task_to_update:
            task_to_update.title = task.title
            task_to_update.description = task.description
            task_to_update.project_id = task.project_id
            task_to_update.status = task.status
            task_to_update.assigned_to = task.assigned_to
            return task_to_update
        return None

    def delete_task(self, task_id: int):
        task = self.get_task(task_id)
        if task:
            self.tasks.remove(task)
            return task
        return None
