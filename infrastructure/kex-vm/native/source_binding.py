"""Keddeh Systems | Source materialisation, independent of Actions.
Aboudy Keddeh — Systems Architect. See repository LICENSE.
"""
import argparse, pathlib, re, subprocess, json

def git(root,*args):
    return subprocess.check_output(["git","-C",str(root),*args],text=True).strip()

def materialise(repository, revision, destination):
    repository=pathlib.Path(repository).resolve()
    destination=pathlib.Path(destination).resolve()
    if not re.fullmatch(r"[0-9a-f]{40}",revision):
        raise ValueError("Full commit identifier required")
    if destination.exists():
        raise FileExistsError(destination)
    if git(repository,"rev-parse",revision+"^{commit}")!=revision:
        raise ValueError("Commit mismatch")
    git(repository,"worktree","add","--detach",str(destination),revision)
    if git(destination,"rev-parse","HEAD")!=revision or git(destination,"status","--porcelain"):
        raise RuntimeError("Materialisation verification failed")
    return {"revision":revision,"tree":git(destination,"rev-parse","HEAD^{tree}"),"path":str(destination)}

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("repository")
    p.add_argument("revision")
    p.add_argument("destination")
    a=p.parse_args()
    print(json.dumps(materialise(a.repository,a.revision,a.destination)))
