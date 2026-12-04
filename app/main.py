from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from .database import (
    get_connection,
    initialize_database,
    get_all_tasks
)

app = FastAPI(
    title="Student Task Management System",
    description="An API for managing academic assignments at Tumba College",
    version="1.0.0"
)

initialize_database()


class TaskCreate(BaseModel):
    title: str = Field(min_length=1)
    description: str = ""
    due_date: str = ""


class TaskUpdate(BaseModel):
    title: str = Field(min_length=1)
    description: str = ""
    due_date: str = ""


@app.get("/")
def home():
    return {
        "message": "Welcome to Student Task Management System",
        "documentation": "/docs"
    }


@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate):
    connection = get_connection()
    cursor = connection.execute(
        """INSERT INTO tasks (title, description, due_date)
           VALUES (?, ?, ?)""",
        (task.title, task.description, task.due_date)
    )
    connection.commit()
    task_id = cursor.lastrowid
    connection.close()

    return {"message": "Task created successfully", "id": task_id}


@app.get("/tasks")
def view_tasks():
    return get_all_tasks()


@app.get("/tasks/{task_id}")
def view_task(task_id: int):
    connection = get_connection()
    task = connection.execute(
        "SELECT * FROM tasks WHERE id = ?", (task_id,)
    ).fetchone()
    connection.close()

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return dict(task)


@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: TaskUpdate):
    connection = get_connection()
    cursor = connection.execute(
        """UPDATE tasks
           SET title = ?, description = ?, due_date = ?
           WHERE id = ?""",
        (task.title, task.description, task.due_date, task_id)
    )
    connection.commit()
    connection.close()

    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Task not found")

    return {"message": "Task updated successfully"}


@app.patch("/tasks/{task_id}/complete")
def complete_task(task_id: int):
    connection = get_connection()
    cursor = connection.execute(
        "UPDATE tasks SET completed = 1 WHERE id = ?",
        (task_id,)
    )
    connection.commit()
    connection.close()

    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Task not found")

    return {"message": "Task marked as completed"}


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    connection = get_connection()
    cursor = connection.execute(
        "DELETE FROM tasks WHERE id = ?", (task_id,)
    )
    connection.commit()
    connection.close()

    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Task not found")

    return {"message": "Task deleted successfully"}
