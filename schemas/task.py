from pydantic import BaseModel
from typing import Literal
from datetime import datetime

class TaskCreate(BaseModel):
    id : str
    title : str
    description : str
    priority : Literal["low", "med", "high"]
    status : Literal["acitve", "pending", "completed"]
    due_date : datetime

class TaskReplace(BaseModel):
    title : str
    description : str
    priority : Literal["low", "med", "high"]
    status : Literal["acitve", "pending", "completed"]
    due_date : datetime

class TaskUpdate(BaseModel):
    id : str | None = None
    title : str | None = None
    description : str | None = None
    priority : Literal["low", "med", "high"] | None = None
    status : Literal["acitve", "pending", "completed"] | None = None
    due_date : datetime | None = None

class TaskResponse(BaseModel):
    id : str
    title : str
    description : str
    priority : Literal["low", "med", "high"]
    status : Literal["acitve", "pending", "completed"]
    due_date : datetime