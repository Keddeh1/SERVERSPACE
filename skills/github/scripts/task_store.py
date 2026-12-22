"""Persistent engineering records; application storage adapter, not a KEX kernel."""
import json, sqlite3
from task_check import check

class TaskStore:
    def __init__(self,path,schema):
        self.path,self.schema=path,schema
        with self.connect() as db:
            db.execute("CREATE TABLE IF NOT EXISTS revisions (task_id TEXT, revision INTEGER, body TEXT NOT NULL, PRIMARY KEY(task_id,revision))")
    def connect(self):
        db=sqlite3.connect(self.path,timeout=10)
        db.execute("PRAGMA journal_mode=WAL")
        return db
    def put(self,task_id,task,expected_revision=0):
        if not isinstance(task_id,str) or not task_id.strip() or len(task_id)>128:
            raise ValueError("invalid task identity")
        errors=check(task,self.schema)
        if errors: raise ValueError("; ".join(errors))
        body=json.dumps(task,ensure_ascii=False,allow_nan=False)
        with self.connect() as db:
            db.execute("BEGIN IMMEDIATE")
            current=db.execute("SELECT COALESCE(MAX(revision),0) FROM revisions WHERE task_id=?",(task_id,)).fetchone()[0]
            if current!=expected_revision: raise ValueError("revision conflict")
            revision=current+1
            db.execute("INSERT INTO revisions VALUES (?,?,?)",(task_id,revision,body))
        return {"task_id":task_id,"revision":revision,"task":task}
    def get(self,task_id,revision=None):
        with self.connect() as db:
            row=db.execute("SELECT revision,body FROM revisions WHERE task_id=? AND (? IS NULL OR revision=?) ORDER BY revision DESC LIMIT 1",(task_id,revision,revision)).fetchone()
        return None if row is None else {"task_id":task_id,"revision":row[0],"task":json.loads(row[1])}
