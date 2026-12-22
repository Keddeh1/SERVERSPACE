#!/usr/bin/env python3
import os,ipaddress,subprocess,socket,json,sys
domain=os.getenv("KEX_DOMAIN","keddeh.com").rstrip(".")
name=os.getenv("KEX_NODE_FQDN","kex-node-01.keddeh.com").rstrip(".")
if domain!="keddeh.com" or not name.endswith("."+domain) or any(not x or not x.replace("-","").isalnum() for x in name.split(".")):raise ValueError("Invalid owner namespace")
records={}
for kind,var,version in [("A","KEX_NODE_IPV4",4),("AAAA","KEX_NODE_IPV6",6)]:
    value=os.getenv(var)
    if value:
        addr=ipaddress.ip_address(value)
        if addr.version!=version:raise ValueError(var)
        records[kind]=str(addr)
if "--apply" in sys.argv:
    if not records:raise ValueError("Explicit node address required")
    server=os.environ["KEX_DNS_SERVER"]
    if not server or any(c.isspace() for c in server):raise ValueError("Invalid DNS server")
    lines=[f"server {server}",f"zone {domain}."]
    for kind,value in records.items():
        lines.extend([f"update delete {name}. {kind}",f"update add {name}. 300 {kind} {value}"])
    lines.append("send")
    subprocess.run(["nsupdate","-k",os.environ["KEX_DNS_KEY_FILE"]],input="\n".join(lines)+"\n",text=True,check=True,timeout=30)
def query(kind):
    p=subprocess.run(["dig","+short","+time=3","+tries=1",name,kind],capture_output=True,text=True,check=True,timeout=10)
    return p.stdout.splitlines()
actual={kind:query(kind) for kind in ("A","AAAA")}
print(json.dumps({"domain":domain,"fqdn":name,"kex_uri":os.getenv("KEX_APP_URI","kex://system-estate/node-01"),"expected":records,"resolved":actual},indent=2))
if records and any(v not in actual[k] for k,v in records.items()):sys.exit(1)
if not any(actual.values()):sys.exit(2)
