#!/usr/bin/env bash
set -euo pipefail
# Run on the owner-operated Linux virtualization host.
: "${KEX_VM_IMAGE:?Set path to existing verified Debian cloud image}"
: "${KEX_VM_IMAGE_SHA256:?Set verified image digest}"
: "${KEX_SSH_PUBLIC_KEY:?Set path to owner SSH public key}"
: "${KEX_VM_BRIDGE:?Set existing routed host bridge}"
NAME="${KEX_VM_NAME:-kex-node-01}"
[[ "$NAME" =~ ^[a-zA-Z0-9-]+$ ]]
CPUS="${KEX_VM_CPUS:-16}"
[[ "$CPUS" =~ ^[0-9]+$ ]] && (( CPUS >= 16 )) || { echo "Minimum 16 vCPUs required" >&2; exit 1; }
for tool in virsh virt-install qemu-img cloud-localds sha256sum; do command -v "$tool" >/dev/null; done
printf '%s  %s\n' "$KEX_VM_IMAGE_SHA256" "$KEX_VM_IMAGE" | sha256sum -c -
virsh dominfo "$NAME" >/dev/null 2>&1 && { virsh vcpucount "$NAME"; virsh domifaddr "$NAME" --source agent; exit 0; }
ROOT="/var/lib/libvirt/images/$NAME"
install -d -m 0755 "$ROOT"
[[ ! -e "$ROOT/system.qcow2" ]] || { echo "Existing volume; reconcile before provisioning" >&2; exit 1; }
qemu-img convert -O qcow2 "$KEX_VM_IMAGE" "$ROOT/system.qcow2"
qemu-img resize "$ROOT/system.qcow2" "${KEX_VM_DISK:-100G}"
KEY=$(cat "$KEX_SSH_PUBLIC_KEY")
[[ "$KEY" =~ ^ssh-(ed25519|rsa)[[:space:]][A-Za-z0-9+/=]+([[:space:]].*)?$ ]]
[[ "$KEY" != *$'\n'* ]]
# JSON quoting is also valid YAML.
python3 - "$NAME" "$KEY" "$ROOT" <<'PY'
import json,sys,pathlib
name,key,root=sys.argv[1:]
p=pathlib.Path(root)
(p/'meta-data').write_text(json.dumps({'instance-id':name,'local-hostname':name}))
(p/'user-data').write_text('#cloud-config\n'+json.dumps({'hostname':name,'users':[{'name':'keddeh','groups':['sudo'],'sudo':'ALL=(ALL) NOPASSWD:ALL','shell':'/bin/bash','ssh_authorized_keys':[key]}],'ssh_pwauth':False,'disable_root':True,'packages':['qemu-guest-agent','git','curl','python3','ca-certificates','pciutils','clinfo'],'runcmd':[['systemctl','enable','--now','qemu-guest-agent']]}))
PY
cloud-localds "$ROOT/seed.iso" "$ROOT/user-data" "$ROOT/meta-data"
GPU_ARGS=()
if [[ -n "${KEX_GPU_PCI:-}" ]]; then
  [[ "$KEX_GPU_PCI" =~ ^[0-9a-fA-F]{4}:[0-9a-fA-F]{2}:[0-9a-fA-F]{2}\.[0-7]$ ]] || exit 2
  GPU_ARGS+=(--hostdev "$KEX_GPU_PCI")
fi
virt-install "${GPU_ARGS[@]}" --name "$NAME" --memory "${KEX_VM_RAM_MB:-8192}" --vcpus "${KEX_VM_CPUS:-16}" --cpu host-passthrough --import --os-variant debian12 --disk "path=$ROOT/system.qcow2,format=qcow2,bus=virtio" --disk "path=$ROOT/seed.iso,device=cdrom" --network "bridge=$KEX_VM_BRIDGE,model=virtio" --channel unix,target.type=virtio,target.name=org.qemu.guest_agent.0 --graphics none --noautoconsole
virsh autostart "$NAME"
for i in $(seq 1 60); do
  ADDR=$(virsh domifaddr "$NAME" --source agent 2>/dev/null || true)
  if grep -q 'ipv4' <<<"$ADDR"; then printf '%s\n' "$ADDR"; exit 0; fi
  sleep 5
done
echo "VM created; guest address not yet discovered" >&2
exit 1
