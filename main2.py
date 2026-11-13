from fastapi import FastAPI, HTTPException
import json
from pydantic import BaseModel
from typing import Literal
from datetime import date

app = FastAPI()

class TaskCreate(BaseModel):
    id : str
    title : str
    description : str
    priority : Literal["low", "high"]
    status : Literal["active", "completed"]
    due_date : date

class TaskUpdate(BaseModel):
    id : str | None = None
    title : str | None = None
    description : str | None = None
    priority : Literal["low", "high"] | None = None
    status : Literal["active", "completed"] | None = None
    due_date : date | None = None

class TaskReplace(BaseModel):
    title : str
    description : str
    priority : Literal["low", "high"]
    status : Literal["active", "completed"]
    due_date : date

def load_data():
    with open("data/tasks.json", "r") as f:
        return json.load(f)

def save_data(data):
    with open("data/tasks.json", "w") as f:
        json.dump(data, f, indent=4)

@app.get("/")
def home():
    return {"message" : "FastAPI is Running..."}

@app.get("/view")
def view_tasks():
    data = load_data()
    return data

@app.get("/view_tasks/{task_id}")
def view_task(task_id : str):
    data = load_data()

    if task_id not in data:
        raise HTTPException(status_code=404, detail="Task Not Found")

    return data[task_id]

@app.post("/create")
def create_task(task : TaskCreate):
    data = load_data()

    if task.id in data:
        raise HTTPException(status_code=409, detail="Task Already Exist")

    data[task.id] = task.model_dump(mode="json")

    save_data(data)
    return task

@app.put("/replace/{task_id}")
def replace_task(task_id : str, task : TaskReplace):
    data = load_data()

    if task_id not in data:
        raise HTTPException(status_code=404, detail="Task Not Found")

    existing_task = data[task_id]

    updated_task = task.model_dump(mode="json")

    for key, val in updated_task.items():
        existing_task[key] = val

    data[task_id] = existing_task
    save_data(data)
    return task

@app.patch("/update/{task_id}")
def update_task(task_id : str, task : TaskUpdate):
    data = load_data()

    if task_id not in data:
        raise HTTPException(status_code=404, detail="Task Not Found")

    updated_task = task.model_dump(mode="json", exclude_unset=True)

    data[task_id].update(updated_task)
    save_data(data)
    return task

@app.delete("/delete/{task_id}")
def delete_task(task_id : str):
    data = load_data()

    if task_id not in data:
        raise HTTPException(status_code=404, detail="Task Not Found")

    del data[task_id]
    save_data(data)
    return {"message" : "Task Deleted"}