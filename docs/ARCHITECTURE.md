# KEDDEH SYSTEMS | Architecture and interfaces

## System boundaries
KEX owns continuing state, identity and addressing. BRAINK governs execution and evidence. IL-LLM interprets knowledge and intent. GitHub exchanges source and results; DNS resolves network endpoints; neither is computational authority.

## Implementation traceability
| Requirement | Source | Assessment |
|---|---|---|
| Population and rehydration | infrastructure/kex-vm/native/population.py | Text population only; not whole-machine continuation |
| Resident execution | infrastructure/kex-vm/native/runner.py | Local sequential prototype |
| Bilateral exchange | infrastructure/kex-vm/native/github_return.py | Outbound commit status only |
| Mesh | web-estate/sites/system-estate/scripts/mesh-resident.mjs | State and knowledge exchange; dispatch incomplete |
| Human interface | web-estate/sites/system-estate/app/page.tsx | Catalogue; operational integration incomplete |

## Invariants
Identity is not a digest alone. A seed and its materialised system constitute the continuing worker. Evidence must distinguish execution from source retention. Peer knowledge cannot silently replace authoritative local state. External service failure must not destroy local computation.

## Acceptance
Demonstrate interrupted workload continuation with equivalent state and output, independent execution during provider outage, bilateral reconciliation after reconnect, and measured CPU/GPU scaling. No compliance or performance claim without results.

---
Keddeh Systems · ENGINEER · AUTOMATE · SCALE · Aboudy Keddeh — Systems Architect · https://keddeh.com
