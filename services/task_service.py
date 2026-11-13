from repositories.task_repo import TaskRepository
from schemas.task import TaskCreate, TaskReplace, TaskUpdate, TaskResponse
from fastapi import HTTPException


class TaskService:
    def __init__(self, repository : TaskRepository):
        self.repository = repository

    def get_all(self) -> list[TaskResponse]:
        data = self.repository.load_data()
        return [
            TaskResponse(**task)
            for task in data.values()
        ]

    def get_task(self, task_id : str) -> TaskResponse:
        data = self.repository.load_data()

        return TaskResponse(**data[task_id])

    def create_task(self, task : TaskCreate) -> TaskResponse:
        data = self.repository.load_data()

        if task.id in data:
            raise HTTPException(status_code=409, detail="Task Already Exist")

        data[task.id] = task.model_dump(mode="json")
        self.repository.save_data(data)
        return TaskResponse(**data[task.id])

    def put_task(self, task_id : str, task : TaskReplace) -> TaskResponse:
        data = self.repository.load_data()

        if task_id not in data:
            raise HTTPException(status_code=404, detail="Task Not Found")

        existing_task = data[task_id]
        updated_task = task.model_dump(mode="json")

        for key, val in updated_task.items():
            existing_task[key] = val

        data[task_id] = existing_task
        self.repository.save_data(data)
        return TaskResponse(**data[task_id])

    def patch_task(self, task_id : str, task : TaskUpdate) -> TaskResponse:
        data = self.repository.load_data()

        if task_id not in data:
            raise HTTPException(status_code=404, detail="Task Not Found")

        updated_task = task.model_dump(mode="json", exclude_unset=True)

        data[task_id].update(updated_task)
        self.repository.save_data(data)
        return TaskResponse(**data[task_id])

    def delete_task(self, task_id : str):
        data = self.repository.load_data()

        if task_id not in data:
            raise HTTPException(status_code=404, detail="Task Not Found")

        del data[task_id]
        self.repository.save_data(data)
        return {"message" : "Task Deleted"}