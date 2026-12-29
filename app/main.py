from fastapi import FastAPI, HTTPException
from app.models import Task

app = FastAPI(
    title="Task Manager API",
    description="A project for learning CI/CD",
    version="1.0.0"
)

# Temporary database
tasks = []

@app.get("/")
def home():
    return {
        "message": "Welcome to Task Manager API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


# CREATE TASK
@app.post("/tasks")
def create_task(task: Task):

    for existing_task in tasks:
        if existing_task.id == task.id:
            raise HTTPException(
                status_code=400,
                detail="Task already exists"
            )

    tasks.append(task)

    return task


# READ ALL TASKS
@app.get("/tasks")
def get_tasks():
    return tasks


# READ SINGLE TASK
@app.get("/tasks/{task_id}")
def get_task(task_id: int):

    for task in tasks:
        if task.id == task_id:
            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


# UPDATE TASK
@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: Task):

    for index, task in enumerate(tasks):

        if task.id == task_id:

            if updated_task.id != task_id:
                raise HTTPException(
                    status_code=400,
                    detail="Task ID cannot be changed"
                )

            tasks[index] = updated_task

            return updated_task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


# DELETE TASK
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):

    for index, task in enumerate(tasks):

        if task.id == task_id:

            deleted_task = tasks.pop(index)

            return {
                "message": "Task deleted successfully",
                "task": deleted_task
            }

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )