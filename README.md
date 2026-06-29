# Rutina App

Pequeña app con FastAPI para gestionar una rutina diaria.

Instalación rápida:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
``````

Visita `http://127.0.0.1:8000/` para ver la interfaz.
 
# tree

```bash
├── README.md
└── rutina-app
    ├── app
    │   ├── crud.py
    │   ├── database.py
    │   ├── main.py
    │   ├── models.py
    │   ├── routes.py
    │   ├── rutina.json
    │   ├── static
    │   └── templates
    ├── requirements.txt
    └── rutina.db
```