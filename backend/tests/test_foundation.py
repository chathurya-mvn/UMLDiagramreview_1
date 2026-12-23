import os,tempfile
from pathlib import Path
os.environ['DATABASE_URL']='sqlite:///'+str(Path(tempfile.mkdtemp())/'test.db')
from fastapi.testclient import TestClient
from app.main import app
import pytest
@pytest.fixture
def client():
    with TestClient(app) as c: yield c

def test_health(client): assert client.get('/api/health').json()['status']=='ok'
def test_home(client): assert 'DiagramMind AI' in client.get('/').text
def test_assets(client): assert client.get('/assets/app.js').status_code==200
def test_crud(client):
    r=client.post('/api/projects',json={'name':' Library ','requirements':'Borrow books'}); assert r.status_code==201
    p=r.json(); assert p['name']=='Library'; url='/api/projects/'+p['id']; assert client.get(url).json()==p
    assert any(x['id']==p['id'] for x in client.get('/api/projects').json())
    assert client.put(url,json={'name':'Updated','requirements':'Return books'}).json()['requirements']=='Return books'
    assert client.delete(url).status_code==204; assert client.get(url).status_code==404
@pytest.mark.parametrize('name',['','   ','x'*121])
def test_bad_name(client,name): assert client.post('/api/projects',json={'name':name}).status_code==422
def test_missing(client): assert client.put('/api/projects/missing',json={'name':'Test'}).status_code==404
def test_source(client): assert '@startuml' in client.get('/api/render/sample/source').text
def test_missing_renderer(client,monkeypatch):
    monkeypatch.delenv('PLANTUML_JAR',raising=False); assert client.get('/api/render/sample').status_code==503

def test_persistence(client):
    p=client.post('/api/projects',json={'name':'Persistent'}).json()
    with TestClient(app) as reopened: assert reopened.get('/api/projects/'+p['id']).json()==p
    client.delete('/api/projects/'+p['id'])
