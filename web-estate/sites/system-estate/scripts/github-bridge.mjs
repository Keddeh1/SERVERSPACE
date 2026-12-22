import { createServer } from "node:http";
import { createHmac, timingSafeEqual } from "node:crypto";
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";
const secret = process.env.KEDDEH_GITHUB_WEBHOOK_SECRET;
const repository = process.env.KEDDEH_GITHUB_REPOSITORY || "Keddeh1/SERVERSPACE";
const branch = process.env.KEDDEH_GIT_BRANCH || "estate/native-operating-environment";
const checkout = process.env.KEDDEH_CHECKOUT;
if (!secret || !checkout) throw new Error("Configure webhook secret and owner checkout");
const script = fileURLToPath(new URL("./reconcile-git.sh", import.meta.url));
let busy = false;
createServer(async (req,res) => {
  const reply = (status, data) => {res.writeHead(status, {"content-type":"application/json"});res.end(JSON.stringify(data));};
  if(req.method==="GET" && req.url==="/healthz") return reply(200,{service:"estate-git-bridge",busy});
  if(req.method!=="POST" || req.url!=="/github/webhook") return reply(404,{error:"not found"});
  try {
    const chunks=[];let size=0;
    for await(const chunk of req){size+=chunk.length;if(size>1048576)return reply(413,{error:"payload too large"});chunks.push(chunk);}
    const body=Buffer.concat(chunks);
    const expected=Buffer.from("sha256="+createHmac("sha256",secret).update(body).digest("hex"));
    const actual=Buffer.from(String(req.headers["x-hub-signature-256"]||""));
    if(actual.length!==expected.length||!timingSafeEqual(actual,expected))return reply(401,{error:"invalid signature"});
    if(req.headers["x-github-event"]!=="push")return reply(200,{ignored:true});
    const event=JSON.parse(body.toString("utf8"));
    if(event.repository?.full_name!==repository||event.ref!=="refs/heads/"+branch||event.deleted)return reply(200,{ignored:true});
    if(busy)return reply(503,{error:"reconciliation busy; retry"});
    busy=true;
    const child=spawn("bash",[script,"pull","origin",branch],{cwd:checkout,stdio:"inherit",timeout:120000});
    child.once("error",()=>{busy=false;reply(500,{error:"execution failed"});});
    child.once("close",code=>{busy=false;if(!res.writableEnded)reply(code===0?200:409,{reconciled:code===0,exitCode:code});});
  }catch{if(!res.writableEnded)reply(400,{error:"invalid request"});}
}).listen(Number(process.env.PORT||8788),"127.0.0.1");
