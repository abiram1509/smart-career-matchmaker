"""Student-reported resource completion; independent of assessed skills."""
from datetime import datetime, timezone
from fastapi import APIRouter, Request, HTTPException
from pydantic import BaseModel, Field, HttpUrl, ConfigDict
from .accounts import connection
router=APIRouter(prefix='/api/learning-progress')
def migrate(db):
 db.execute('''CREATE TABLE IF NOT EXISTS learning_progress (student_id TEXT NOT NULL REFERENCES accounts(id), skill TEXT NOT NULL, url TEXT NOT NULL, title TEXT NOT NULL, completed_at TEXT NOT NULL, PRIMARY KEY(student_id,skill,url))''')
class Completion(BaseModel):
 model_config=ConfigDict(extra='forbid')
 skill:str=Field(min_length=1,max_length=200)
 url:HttpUrl
 title:str=Field(min_length=1,max_length=300)
 completed:bool

def student(request):
 user=request.state.user
 if user['role']!='student':raise HTTPException(403,'Student account required.')
 return user['id']
@router.get('')
def listing(request:Request):
 identity=student(request)
 with connection() as db:return [dict(r) for r in db.execute('SELECT skill,url,title,completed_at FROM learning_progress WHERE student_id=?',(identity,))]
@router.put('')
def save(body:Completion,request:Request):
 identity=student(request)
 with connection() as db:
  if body.completed:
   db.execute('INSERT INTO learning_progress VALUES (?,?,?,?,?) ON CONFLICT(student_id,skill,url) DO NOTHING',(identity,body.skill,str(body.url),body.title,datetime.now(timezone.utc).isoformat()))
  else:db.execute('DELETE FROM learning_progress WHERE student_id=? AND skill=? AND url=?',(identity,body.skill,str(body.url)))
 return {'saved':True}
