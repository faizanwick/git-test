from fastapi import APIRouter, Depends
from services.task_service import TaskService
from repositories.task_repo import TaskRepository
from schemas.task import TaskCreate, TaskUpdate, TaskReplace, TaskResponse
from typing import Annotated

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)

def get_service() -> TaskService:
    repo = TaskRepository()
    return TaskService(repo)

ServiceDepn = Annotated[TaskService, Depends(get_service)]

@router.get("/", response_model=list[TaskResponse])
def tasks(service : ServiceDepn):
    return service.get_all()

@router.get("/{task_id}", response_model=TaskResponse)
def task(service : ServiceDepn, task_id : str):
    return service.get_task(task_id)

@router.post("/create", response_model=TaskResponse)
def create(service : ServiceDepn, task : TaskCreate):
    return service.create_task(task)

@router.put("/replace/{task_id}", response_model=TaskResponse)
def replace(service : ServiceDepn, task : TaskReplace, task_id : str):
    return service.put_task(task_id, task)

@router.patch("/update/{task_id}", response_model=TaskResponse)
def update(service : ServiceDepn, task : TaskUpdate, task_id : str):
    return service.patch_task(task_id, task)

@router.delete("/delete/{task_id}")
def delete(service : ServiceDepn, task_id : str):
    return service.delete_task(task_id)