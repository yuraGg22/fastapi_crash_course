from fastapi import APIRouter
from schemas import STaskAdd
from repository import TaskRepository
from typing import Annotated
from fastapi import Depends
from schemas import STask, STaskId
router = APIRouter(
    prefix="/tasks",
    tags=["Таски"],

)


@router.post("")
async def add_task(
    task: Annotated[STaskAdd, Depends()],

)-> STaskId:
    task_id = await TaskRepository.add_one(task)
    return {"ok":True,"task_id": task_id}




@router.get("")
async def get_tasks() ->STask:
    tasks = await TaskRepository.find_all()
    return tasks