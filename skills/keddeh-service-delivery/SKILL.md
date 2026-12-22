---
name: keddeh-service-delivery
description: Build and qualify reusable Keddeh service applications across System Estate, existing repositories, Google AI Studio, KEX carriers and customer operations.
---

# Keddeh Systems · Service delivery

Architecture owner — Aboudy Keddeh, Systems Architect

## Identify the job

Use one real customer task per test. Record the buyer, operator, existing tools, cost of the current process, measurable result, risk, authority and permitted examples. Interview the operator separately from the buyer. Choose one metric before altering the design. Record time to complete, unassisted completion, failure reason, recovery and the user's own description of the result. Do not infer sales from email drafts.

## Inventory before implementation

Read the active System Estate version and exact native Git revision, then inspect the owning repository and the applicable AI Studio export or running interface. Record route, authentication, owner, data format, read and write operations, tested revision and failure behaviour. A search returning no accessible files leaves coverage unknown. Preserve dedicated applications and never publish client data, private connector URLs or credentials.

## Compose modules

Use the native Site's lib/estate/modules.ts to declare a module ID, label, dependencies and record groups. Register the UI in app/retail/Retail.tsx. Extend the strict schema in lib/retail.ts, including a version migration for existing exports. Add the composition to builds, test its dependency closure and check both hosted and offline entry points. A filtered view still includes all records. A new tenant requires isolated storage and access checks.

For AI Studio or GitHub exchange, consume a validated keddeh.retail.v1 JSON export. Use a separate adapter for any different source format. Reject extra authority fields and duplicate business keys. Never execute imported HTML or put broker keys in a client. Require a scoped agreement before moving any live customer data.

## Verification and release

1. Record baseline, success criteria and rollback before writing. Preserve audience and customer boundaries. Use the canonical Site checkout. The older GitHub import has a different baseline.
2. Run npm run verify and the production build. Test keyboard operation, narrow screens, error correction, wrong role, duplicate delivery, stale writes and interruption. Run the migration on a fresh local database. Preserve historical migrations.
3. Test a synthetic shop across staff registration, hazard assignment, invoice calculation and ledger entry. Export. On a clean device reopen the carrier, compare original records, add work and recover the next copy. Alter one byte and expect rejection. Test account recovery separately. A local ledger contribution does not establish connection to a remote IL-LLM ledger.
4. Require an independent reviewer for a customer assurance claim. Record evidence of restored records, measured outage and loss window. Keep a protected copy off-device and test recovery without the original deployment. Source, state and ledger hashes detect changes against trusted references. They provide neither confidentiality nor signer identity.
5. Publish the exact tested commit. Verify URL, policy and runtime result. For rollback restore the last working release and handle data recovery separately. Record failed tests and unresolved access.
6. Review support demand, observed user failures, quotes, actual hours, settlement and contribution each week. Improve the highest-cost repeated problem and rerun the same scenario.

## Commercial release decision

Specify deliverables, exclusions, customer obligations, access, privacy, SLA, deployment costs, supported hours, upgrade policy, termination, data return, price, milestones and acceptance. Keep unapproved rates out of public source. Treat compliance records as evidence for review. Test account isolation, restores, billing reconciliation and escalation before promising managed operations.

**Keddeh Systems** · ENGINEER · AUTOMATE · SCALE
