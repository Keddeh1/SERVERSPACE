import {createWireClient} from "./kex-wire-client.mjs";
import {mkdir,readFile,writeFile,rename} from "node:fs/promises";
import {join} from "node:path";
import {createHash} from "node:crypto";
import {setTimeout as sleep} from "node:timers/promises";
const root=process.env.KEX_STATE_DIR;
if(!root) throw new Error("KEX_STATE_DIR must identify the resident system volume");
await mkdir(root,{recursive:true,mode:0o700});
const client=createWireClient();
const path=join(root,"mesh-state.json");
let state;
try {state=JSON.parse(await readFile(path,"utf8"));} catch(e){if(e.code!=="ENOENT")throw e;state={peerKnowledge:[],lastDigest:null};}
let stop=false;
process.on("SIGTERM",()=>{stop=true;});
process.on("SIGINT",()=>{stop=true;});
const hash=x=>createHash("sha256").update(JSON.stringify(x)).digest("hex");
async function persist(next){await writeFile(path+".tmp",JSON.stringify(next),{mode:0o600});await rename(path+".tmp",path);state=next;}
while(!stop){
 try{
  const discovery=await client.discover();
  const local=JSON.parse(await readFile(join(root,"local-state.json"),"utf8"));
  const digest=hash(local);
  const classification=state.lastDigest===null?"new":state.lastDigest===digest?"inherited":"changed";
  if(classification!=="inherited"){
   await client.send("state.delta",{digest,classification});
   await client.send("knowledge.publish",{kind:"estate.capabilities",digest,capabilities:local.capabilities??[]});
  }
  const peer=await client.send("knowledge.query",{});
  await persist({...state,lastDigest:digest,classification,hubEpoch:discovery.epoch??null,peerKnowledge:peer,lastSync:new Date().toISOString(),lastError:null});
 }catch(e){await persist({...state,lastError:String(e.message),lastAttempt:new Date().toISOString()});}
 if(!stop)await sleep(25000);
}
