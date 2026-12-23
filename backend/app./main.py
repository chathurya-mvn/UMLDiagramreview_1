import os, re, subprocess, uuid, tempfile
from pathlib import Path
from contextlib import asynccontextmanager
from datetime import datetime, timezone
from fastapi import FastAPI, HTTPException
from fastapi.responses import Response, FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, field_validator
from sqlalchemy import create_engine, String, Text, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session

ROOT = Path(__file__).resolve().parents[2]
DB = os.getenv('DATABASE_URL', 'sqlite:///' + str(ROOT / 'diagrammind.db'))
engine = create_engine(DB, connect_args={'check_same_thread': False} if DB.startswith('sqlite') else {})
class Base(DeclarativeBase): pass
class Project(Base):
    __tablename__ = 'projects'
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    name: Mapped[str] = mapped_column(String(120))
    requirements: Mapped[str] = mapped_column(Text, default='')
    created_at: Mapped[str] = mapped_column(String(40))
class ProjectInput(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    requirements: str = Field(default='', max_length=50000)
    @field_validator('name')
    @classmethod
    def clean(cls, value):
        if not value.strip(): raise ValueError('Name cannot be blank')
        return value.strip()

def serialize(p):
    return dict(id=p.id,name=p.name,requirements=p.requirements,created_at=p.created_at)
@asynccontextmanager
async def lifespan(app):
    Base.metadata.create_all(engine)
    yield
app = FastAPI(title='DiagramMind AI', version='0.1.0', lifespan=lifespan)
@app.get('/api/health')
def health():
    with Session(engine) as s: s.execute(select(Project.id).limit(1))
    return {'status':'ok','database':'sqlite' if DB.startswith('sqlite') else 'postgresql','plantuml_available': bool(os.getenv('PLANTUML_JAR') and Path(os.environ['PLANTUML_JAR']).is_file()),'phase':1}
@app.get('/api/projects')
def projects():
    with Session(engine) as s: return [serialize(p) for p in s.scalars(select(Project).order_by(Project.created_at.desc()))]
@app.post('/api/projects',status_code=201)
def create(data: ProjectInput):
    with Session(engine) as s:
        p=Project(id=str(uuid.uuid4()),name=data.name,requirements=data.requirements,created_at=datetime.now(timezone.utc).isoformat()); s.add(p); s.commit(); return serialize(p)
@app.get('/api/projects/{pid}')
def get(pid: str):
    with Session(engine) as s:
        p=s.get(Project,pid)
        if not p: raise HTTPException(404,'Project not found')
        return serialize(p)
@app.put('/api/projects/{pid}')
def update(pid: str,data: ProjectInput):
    with Session(engine) as s:
        p=s.get(Project,pid)
        if not p: raise HTTPException(404,'Project not found')
        p.name=data.name;p.requirements=data.requirements;s.commit();return serialize(p)
@app.delete('/api/projects/{pid}',status_code=204)
def delete(pid: str):
    with Session(engine) as s:
        p=s.get(Project,pid)
        if not p: raise HTTPException(404,'Project not found')
        s.delete(p);s.commit()
    return Response(status_code=204)
SAMPLE='''@startuml
left to right direction
actor Student
rectangle Library {
  usecase "Search books" as Search
  usecase "Borrow books" as Borrow
}
Student -- Search
Student -- Borrow
@enduml
'''
@app.get('/api/render/sample/source')
def source(): return Response(SAMPLE,media_type='text/plain')
@app.get('/api/render/sample')
def render():
    jar=os.getenv('PLANTUML_JAR','')
    if not jar or not Path(jar).is_file(): raise HTTPException(503,'PlantUML is not configured. Set PLANTUML_JAR or use Docker.')
    try:
        result=subprocess.run(['java','-DPLANTUML_SECURITY_PROFILE=SANDBOX','-jar',jar,'-tsvg','-pipe'],input=SAMPLE.encode(),capture_output=True,timeout=30)
    except (OSError, subprocess.TimeoutExpired): raise HTTPException(503,'Renderer unavailable or timed out')
    if result.returncode or b'<svg' not in result.stdout: raise HTTPException(502,'PlantUML rendering failed')
    return Response(result.stdout,media_type='image/svg+xml',headers={'Content-Security-Policy':"default-src 'none'; style-src 'unsafe-inline'"})
static=ROOT/'frontend'/'offline'
app.mount('/assets',StaticFiles(directory=static),name='assets')
@app.get('/')
def index(): return FileResponse(static/'index.html')
