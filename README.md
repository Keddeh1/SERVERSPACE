# KEDDEH SYSTEMS | SERVERSPACE

**ENGINEER · AUTOMATE · SCALE**

Owner-hosted computational infrastructure, software custody and web estate integration.

## Primary engineering skill

[GitHub engineering master skill and complete task specification](GITHUB-SKILL.md) — native execution, resource inventory, dependencies, acceptance and first task.

## Architecture
KEX provides state, identity and addressing; BRAINK governs execution; IL-LLM provides semantic and knowledge processing. Hosting, transport, storage and authority remain distinct. The objective is continuing seed-systems rather than disposable workers.

## Repository navigation
| Area | Purpose |
| --- | --- |
| [Infrastructure](infrastructure/kex-vm/README.md) | Native population, runner, VM provisioning, DNS and benchmarks |
| [Web estate](web-estate/) | Retained Sites source and deployment material |
| [System Estate](web-estate/sites/system-estate/) | Integrated human-facing operating environment |
| [Keddeh.com](web-estate/sites/keddeh-com/) | Main website source |
| [Architect profile](web-estate/sites/aboudy-keddeh/) | Aboudy Keddeh site |
| [Runtime](web-estate/sites/keddeh-runtime/) | Runtime site source |
| [Workflows](.github/workflows/) | Automated build and computational testing |
| [Evidence](web-estate/evidence/) | Retained evidence |
| colab_substrate_mount.py | Retained substrate source; inspect before execution |
| k_cloud_substrate_master_daemon.py | Retained daemon source; inspect before execution |
| android-apk-servers (1).zip | Retained archive; contents require separate review |

## Getting started
Read the infrastructure README before running software. Use an owner-managed checkout, Python 3.11+ and the documented runtime prerequisites. Test native population with `python3 infrastructure/kex-vm/native/test_population.py`. Do not place credentials in source.

## Engineering status
Source retention is not deployment verification. Native population and runner are partial implementations; consult workflow logs for actual execution. Do not infer production readiness from source availability.

## Governance
See [documentation standard](docs/DOCUMENTATION-STANDARD.md), [contribution guidance](CONTRIBUTING.md) and [security guidance](SECURITY.md).

## Licensing
The existing root [Boost Software License 1.0](LICENSE) is preserved. Individual imported components may have separate terms; preserve their notices and verify scope before redistribution.

---
**Keddeh Systems** · ENGINEER · AUTOMATE · SCALE  
Aboudy Keddeh — Systems Architect · [keddeh.com](https://keddeh.com)

## Governing system engineering specification

[System Estate — complete engineering specification](SYSTEM-ENGINEERING.md): architecture, dependency derivation, necessity analysis, work breakdown, recursive correction and acceptance.
