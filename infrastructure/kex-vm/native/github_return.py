"""Publish native execution outcomes independently of GitHub Actions."""
import os,json,re,sqlite3,urllib.request,sys
from pathlib import Path
def publish(root):
    db=sqlite3.connect(Path(root)/"runner.sqlite",timeout=30)
    db.execute("CREATE TABLE IF NOT EXISTS github_return(job_id TEXT PRIMARY KEY)")
    token=os.environ.get("KEX_GITHUB_STATUS_TOKEN")
    if not token: return {"deferred":"status credential unavailable"}
    rows=db.execute("SELECT id,operation,status FROM jobs WHERE status IN ('complete','failed') AND id NOT IN (SELECT job_id FROM github_return)").fetchall()
    count=0
    for job,op,status in rows:
        # Job identity convention: github:<commit SHA>:<operation>.
        m=re.fullmatch(r"github:([0-9a-f]{40}):([a-zA-Z0-9_-]+)",job)
        if not m or m[2]!=op:continue
        # Until execution is bound to an immutable source checkout, do not
        # publish a success or failure against an unverified revision.
        continue
        body=json.dumps({"state":"success" if status=="complete" else "failure","context":"keddeh/native/"+op,"description":"Native runner execution "+status}).encode()
        req=urllib.request.Request("https://api.github.com/repos/Keddeh1/SERVERSPACE/statuses/"+m[1],data=body,headers={"Authorization":"Bearer "+token,"Accept":"application/vnd.github+json","Content-Type":"application/json"},method="POST")
        with urllib.request.urlopen(req,timeout=20) as response:
            if response.status!=201:raise RuntimeError("Unexpected status response")
        db.execute("INSERT OR IGNORE INTO github_return VALUES(?)",(job,))
        db.commit();count+=1
    return {"published":count}
if __name__=="__main__":print(json.dumps(publish(sys.argv[1])))
