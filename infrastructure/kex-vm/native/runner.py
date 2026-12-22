#!/usr/bin/env python3
"""Owner-local Keddeh runner. GitHub Actions interoperability uses register-runner.sh."""
import argparse,json,sqlite3,subprocess,time,os,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
OPERATIONS={"population":[sys.executable,str(ROOT/"test_population.py")],"compute":[sys.executable,str(ROOT.parent/"benchmark.py")]}
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--state",required=True)
    p.add_argument("action",choices=["submit","run","status"])
    p.add_argument("--id")
    p.add_argument("--operation",choices=OPERATIONS)
    a=p.parse_args()
    root=Path(a.state);root.mkdir(mode=0o700,parents=True,exist_ok=True)
    db=sqlite3.connect(root/"runner.sqlite",timeout=30)
    db.execute("PRAGMA journal_mode=WAL")
    db.execute("CREATE TABLE IF NOT EXISTS jobs(id TEXT PRIMARY KEY,operation TEXT NOT NULL,status TEXT NOT NULL,output TEXT,exit_code INTEGER)")
    if a.action=="submit":
        if not a.id or not a.operation:p.error("submit requires id and operation")
        db.execute("INSERT OR IGNORE INTO jobs VALUES(?,?,'queued',NULL,NULL)",(a.id,a.operation))
        existing=db.execute("SELECT operation FROM jobs WHERE id=?",(a.id,)).fetchone()
        if existing[0]!=a.operation:raise ValueError("Job identity conflict")
        db.commit()
    elif a.action=="status":
        print(json.dumps(db.execute("SELECT * FROM jobs ORDER BY rowid").fetchall()))
    else:
        while True:
            db.execute("BEGIN IMMEDIATE")
            job=db.execute("SELECT id,operation FROM jobs WHERE status='queued' ORDER BY rowid LIMIT 1").fetchone()
            if job:db.execute("UPDATE jobs SET status='running' WHERE id=?",(job[0],))
            db.commit()
            if not job:time.sleep(2);continue
            try:
                result=subprocess.run(OPERATIONS[job[1]],capture_output=True,text=True,timeout=1200,cwd=ROOT)
                code=result.returncode;output=result.stdout+result.stderr
            except Exception as e:code=1;output=str(e)
            db.execute("UPDATE jobs SET status=?,output=?,exit_code=? WHERE id=?",("complete" if code==0 else "failed",output,code,job[0]))
            db.commit()
if __name__=="__main__":main()
