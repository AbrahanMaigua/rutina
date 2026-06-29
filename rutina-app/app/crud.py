from sqlmodel import Session, select
from datetime import datetime
import json
from pathlib import Path

from .database import engine
from .models import Task

DATA_FILE = Path(__file__).parent / "rutina.json"

def load_initial_tasks():
    with Session(engine) as session:
        exists = session.exec(select(Task)).first()
        if not exists and DATA_FILE.exists():
            data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
            for item in data:
                t = Task(
                    titulo=item["titulo"],
                    hora_inicio=item["hora_inicio"],
                    hora_fin=item["hora_fin"],
                    icono=item.get("icono", ""),
                    completado=item.get("completado", False),
                )
                session.add(t)
            session.commit()

def get_tasks():
    with Session(engine) as session:
        return session.exec(select(Task)).all()

def toggle_task(task_id: int):
    with Session(engine) as session:
        task = session.get(Task, task_id)
        if not task:
            return None
        task.completado = not task.completado
        session.add(task)
        session.commit()
        session.refresh(task)
        return task

def progress_percentage():
    tasks = get_tasks()
    if not tasks:
        return 0
    done = sum(1 for t in tasks if t.completado)
    return int(done / len(tasks) * 100)


def next_task():
    now = datetime.now().time()
    tasks = get_tasks()

    def parse_time(s: str):
        # expect HH:MM
        try:
            return datetime.strptime(s, "%H:%M").time()
        except Exception:
            return None

    upcoming = []
    for t in tasks:
        hi = parse_time(t.hora_inicio)
        hf = parse_time(t.hora_fin)
        if hi is None:
            continue
        # if task is in future (or ongoing) consider it
        if hi >= now or (hf and hi <= now <= hf):
            upcoming.append((hi, t))

    if not upcoming:
        return None
    upcoming.sort(key=lambda x: x[0])
    return upcoming[0][1]
