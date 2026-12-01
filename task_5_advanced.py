from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, field_validator


app = FastAPI(title="Лабораторная работа №8 — TDD")


class TaskInput(BaseModel):
    title: str

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Название задачи не может быть пустым")
        return value


class TaskUpdate(BaseModel):
    completed: bool


class Task(TaskInput):
    id: int
    completed: bool = False


tasks: dict[int, Task] = {}
next_task_id = 1


@app.post("/tasks", response_model=Task, status_code=201)
def create_task(data: TaskInput):
    global next_task_id

    task = Task(
        id=next_task_id,
        title=data.title
    )

    tasks[task.id] = task
    next_task_id += 1

    return task


@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    task = tasks.get(task_id)

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Задача не найдена"
        )

    return task


@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, data: TaskUpdate):
    task = tasks.get(task_id)

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Задача не найдена"
        )

    task.completed = data.completed

    return task


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(
            status_code=404,
            detail="Задача не найдена"
        )

    del tasks[task_id]