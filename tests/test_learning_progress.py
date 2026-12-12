import sqlite3
import tempfile
import unittest
from contextlib import contextmanager
from pathlib import Path
from unittest.mock import patch
from fastapi import FastAPI, Request
from fastapi.testclient import TestClient
from backend import learning_progress

class LearningProgressTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
  self.path=Path(self.tmp.name)/'learning.db'
  @contextmanager
  def connection():
   db=sqlite3.connect(self.path);db.row_factory=sqlite3.Row
   try:
    with db:yield db
   finally:db.close()
  self.connection=connection
  with connection() as db:learning_progress.migrate(db)
  self.patch=patch.object(learning_progress,'connection',connection);self.patch.start();self.addCleanup(self.patch.stop)
  app=FastAPI()
  @app.middleware('http')
  async def fixture(request:Request,call_next):
   request.state.user={'id':request.headers.get('test-user','alice'),'role':request.headers.get('test-role','student')}
   return await call_next(request)
  app.include_router(learning_progress.router);self.client=TestClient(app)
  self.body={'skill':'SQL','url':'https://example.org/course','title':'SQL course','completed':True}
 def test_persistence_idempotence_and_isolation(self):
  for _ in range(2):self.assertEqual(self.client.put('/api/learning-progress',json=self.body).status_code,200)
  rows=self.client.get('/api/learning-progress').json();self.assertEqual(len(rows),1);self.assertTrue(rows[0]['completed_at'])
  self.assertEqual(self.client.get('/api/learning-progress',headers={'test-user':'bob'}).json(),[])
  self.client.put('/api/learning-progress',json={**self.body,'completed':False},headers={'test-user':'bob'})
  self.assertEqual(len(self.client.get('/api/learning-progress').json()),1)
  self.client.put('/api/learning-progress',json={**self.body,'completed':False})
  self.assertEqual(self.client.get('/api/learning-progress').json(),[])
 def test_role_and_forged_identity_rejected(self):
  self.assertEqual(self.client.put('/api/learning-progress',json=self.body,headers={'test-role':'faculty'}).status_code,403)
  self.assertEqual(self.client.get('/api/learning-progress',headers={'test-role':'industry'}).status_code,403)
  self.assertEqual(self.client.put('/api/learning-progress',json={**self.body,'student_id':'bob'}).status_code,422)
 def test_non_web_url_rejected(self):
  self.assertEqual(self.client.put('/api/learning-progress',json={**self.body,'url':'javascript:alert(1)'}).status_code,422)
