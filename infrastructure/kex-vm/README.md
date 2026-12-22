# Keddeh Systems — Native Compute Infrastructure

Owner and architect: Aboudy Keddeh, Keddeh Systems.

## Purpose
Reusable owner-hosted computation, independent of GitHub Actions. GitHub is a source and results exchange, not the computational authority. KEX carries state and identity; BRAINK governs execution; IL-LLM handles semantic processing.

## Installation
Use an owner-managed Linux checkout. Python 3.11+ is required. Run `python3 infrastructure/kex-vm/native/test_population.py` before installation. Install the resident service with the documented deployment script. Supply credentials through the host environment, never Git.

## Usage
From the checkout:
```sh
python3 infrastructure/kex-vm/native/runner.py --state ./local-state submit --id example-1 --operation population
python3 infrastructure/kex-vm/native/runner.py --state ./local-state run
```
In another terminal use the same state path with the status action. Current registered operations are population and compute; general capability integration is not yet implemented.

## Networking
Configure domain.env.example with actual routed addresses. dns.py verifies resolution; --apply requires owner-authorised TSIG credentials. DNS does not establish application reachability.

## Interoperability
register-runner.sh is optional GitHub Actions interoperability. github_return.py publishes terminal native job outcomes using an authorised commit-status credential. Native execution does not require either.

## Operational limitations
The current population seed contains population data, not an entire executable machine. Interrupted running jobs need reconciliation. GPU passthrough requires compatible hardware and host configuration. No live deployment or performance certification is asserted.

## Licensing
See LICENSE-NOTICE.md. No third-party redistribution grant is implied.
