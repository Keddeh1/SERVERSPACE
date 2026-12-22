import { createHash } from "node:crypto";
const digest = value => createHash("sha256").update(JSON.stringify(value)).digest("hex");
const protocol = "kex-wire/1.0";
const types = new Set(["ping","state.delta","knowledge.publish","knowledge.query","dispatch.claim","dispatch.complete"]);
export function createWireClient(env = process.env, transport = fetch) {
  const hub = new URL(env.KEX_MESH_HUB_URL || "https://ais-pre-gpohvabqm3spykiknkvk2h-132342861193.asia-southeast1.run.app");
  const allowed = new Set(["ais-pre-gpohvabqm3spykiknkvk2h-132342861193.asia-southeast1.run.app","ais-dev-gpohvabqm3spykiknkvk2h-132342861193.asia-southeast1.run.app"]);
  if(hub.protocol !== "https:" || !allowed.has(hub.hostname) || hub.username || hub.password || hub.port) throw new Error("Invalid Genesis hub");
  const key = env.KEX_MESH_BROKER_KEY;
  const uri = env.KEX_APP_URI || "kex://system-estate/node-01";
  if(!key || !/^kex:\/\/[a-z0-9-]+\/[a-z0-9-]+$/i.test(uri)) throw new Error("Configure server broker identity");
  async function request(path, options = {}) {
    const response = await transport(new URL(path,hub), {...options,redirect:"error",signal:AbortSignal.timeout(15000)});
    if(!response.ok) throw new Error("Mesh HTTP "+response.status);
    return response.json();
  }
  return {
    async discover() {
      const result = await request("/api/mesh/discovery");
      if(result.protocol !== "keddeh-genesis-mesh/v2" || result.wireProtocol !== protocol) throw new Error("Incompatible mesh");
      return result;
    },
    async send(frameType,payload) {
      if(!types.has(frameType)) throw new Error("Unsupported frame type");
      const frame = {protocol,frameType,fromKexUri:uri,payload,payloadSha256:digest(payload)};
      const ack = await request("/api/kex/wire",{method:"POST",headers:{"Content-Type":"application/json",Authorization:"Bearer "+key},body:JSON.stringify(frame)});
      if(ack.protocol !== protocol || ack.frameType !== frameType+".ack" || ack.payload === undefined || ack.payloadSha256 !== digest(ack.payload)) throw new Error("Invalid wire acknowledgment");
      return ack.payload;
    }
  };
}
