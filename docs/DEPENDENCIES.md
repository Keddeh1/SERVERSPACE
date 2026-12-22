# KEDDEH SYSTEMS | Dependency engineering

| Dependency | Actual function | Mitigation | Residual dependency |
|---|---|---|---|
| GitHub Actions | Job scheduling and result display | Native runner and commit-status adapter | GitHub credentials for remote publication |
| SQLite | Durable local job records | Explicit persistence interface needed for KEX VFS | Current runner uses SQLite |
| Linux/systemd | Process lifecycle | Portable foreground runner | OS resources remain necessary |
| DNS | Network name resolution | Owner authoritative DNS | Routed IP and delegation |
| Sites | Hosted projection | Retained source and independent build | Native Sites sync not established |
| Node/pnpm | Web build and runtime | Retain locked dependencies and offline cache | Compatible runtime required |

Test each dependency by removing its availability in an isolated environment, observing local continuity, then restoring it and checking reconciliation. Never substitute a hash for a complete seed.

---
Keddeh Systems · ENGINEER · AUTOMATE · SCALE · Aboudy Keddeh — Systems Architect · https://keddeh.com
