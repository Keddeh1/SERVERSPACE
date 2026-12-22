#!/usr/bin/env python3
import concurrent.futures as cf
import hashlib,json,os,platform,shutil,subprocess,time
def work(n):
    x=b'KEX baseline'
    for _ in range(n): x=hashlib.sha256(x).digest()
    return n
def probe(cmd):
    if not shutil.which(cmd[0]): return {"available":False}
    try:
        p=subprocess.run(cmd,capture_output=True,text=True,timeout=30)
        return {"exit":p.returncode,"output":p.stdout,"error":p.stderr}
    except subprocess.TimeoutExpired: return {"error":"timeout"}
if __name__=="__main__":
    cores=len(os.sched_getaffinity(0)) if hasattr(os,"sched_getaffinity") else os.cpu_count()
    results=[]
    for n in sorted(set(min(cores,x) for x in (1,2,4,8,16,cores))):
        samples=[]
        for _ in range(3):
            t=time.perf_counter()
            with cf.ProcessPoolExecutor(n) as pool: total=sum(pool.map(work,[500000]*n))
            samples.append(total/(time.perf_counter()-t))
        results.append({"workers":n,"hashes_per_second":samples})
    print(json.dumps({"platform":platform.platform(),"available_cpus":cores,"cpu":results,"gpu":{"pci":probe(["lspci","-nn"]),"nvidia":probe(["nvidia-smi"]),"rocm":probe(["rocminfo"]),"opencl":probe(["clinfo"])},"scope":"Conventional CPU baseline and GPU discovery only; not KEX efficiency proof"},indent=2))
