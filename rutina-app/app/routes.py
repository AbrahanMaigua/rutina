from pathlib import Path

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.templating import Jinja2Templates

from .crud import load_initial_tasks, get_tasks, toggle_task, progress_percentage, next_task

router = APIRouter()
templates = Jinja2Templates(directory=str(Path(__file__).parent / "templates"))

@router.on_event("startup")
def startup_event():
    # populate DB from rutina.json if empty
    load_initial_tasks()

@router.get("/tasks")
def api_get_tasks():
    tareas = get_tasks()
    return tareas

@router.post("/tasks/{task_id}/toggle")
def api_toggle(task_id: int):
    t = toggle_task(task_id)
    if t is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return t

@router.get("/progress")
def api_progress():
    return {"progress": progress_percentage()}

@router.get("/next")
def api_next():
    nt = next_task()
    if nt is None:
        return JSONResponse(status_code=204, content={})
    return nt

@router.get("/")
def index(request: Request):
    tasks = get_tasks()
    progress = progress_percentage()
    next_activity = next_task()

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "tareas": tasks,
            "progreso": progress,
            "siguiente": next_activity,
        },
    )
