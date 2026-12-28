---
name: agent-coordinator
description: Use when leading several AI agents or persistent threads across shared repositories, profiles, or test systems, especially when deliveries await answers, agents become idle, or rate limits interrupt work.
---

# Agent coordinator

Keep authorized work moving without losing ownership or confusing activity with delivery. This skill complements the available handoff, implementation, review and verification skills; it does not replace them or grant permissions.

## Maintain an actionable ledger

Use the agreed shared record store. For every active package retain:

| Identity and ownership | Work and evidence | Follow-through |
| --- | --- | --- |
| agent, profile, exact thread/session, repository, branch, writable scope | requirement, exact revision or dirty hash, status, latest evidence and timestamp | next action, responsible owner, blocker or decision, reply deadline |

Useful states are active, idle, waiting-for-input, blocked, rate-limited, unavailable, delivered-awaiting-review, and accepted. A running process is not proof of progress; an idle thread is not proof of a rate limit. Mark stale or unverified information explicitly.

Keep the coordinating thread reachable. Delegate long implementation, builds, measurements and deployment waits when the user has authorized delegation. Send a scoped package with its deliverable, verification boundary and reply deadline. An idle implementer should receive suitable coding work as well as reviews, within its capabilities and authorized scope.

Before handing out writes, confirm the current owner and exact files. Use isolated branches/worktrees when concurrent packages would otherwise collide. Separate profiles may share the same checkout: a different agent or profile does not make overlapping edits safe.

## Complete each coordination cycle

1. Read incoming handoffs fully and verify their identity, revision and scope. Check current evidence cheaply before relying on old reports.
2. Answer delivered work promptly: record a verdict and remaining gates, then name the next action and its owner. Do not leave an agent silently waiting after a delivery.
3. Remove coordinator-owned blockers. Arrange the next test or signing slot, supply a missing artifact reference, or make an already-authorized routine choice. Ask the user only for a material new decision or permission that is actually missing.
4. Check whether each agent is doing useful work, waiting on someone, or finished. Follow up once when a deadline expires; diagnose the reason rather than sending repeated reminders.
5. Close the loop through integration and verification. Assign ownership of CI failures, artifact verification, acceptance responses and deployment follow-through; a pushed commit is not the end of the package.

A receipt, a notification delivered to a UI, an agent acknowledgement, acceptance of an assignment, and completed work are different events. Report the event actually observed. Surface busy, error and timeout outcomes as well as successful notifications. Use the handoff transport's session and UI checks; never overwrite an input field or duplicate an open interactive session to force delivery.

If a requested thread belongs to another profile, retain the exact ID and resolve its owning profile and current daemon socket. A failure from the current server is not evidence that the thread does not exist. Reuse an existing frontend where reliably identified.

## Diagnose stalled delegation

Treat a delegation without observable progress as a coordination failure to investigate, not a reason to keep asking the delegate for status. Before forwarding again, verify the assignment and revision, the executor's existence and state, its active tool handle or process ID where available, the last evidence and timestamp, and the agreed deadline. A successful message call alone does not establish that an executor started. When delegating or sending, create and update an explicit metadata-only tracking record in the agreed ledger with target, revision, executor, request/start times, evidence and deadline; monitors cannot detect unrecorded assignments and must not infer receipts from arbitrary handoff prose.

Distinguish these states explicitly:

- **Not started or start unconfirmed:** no executor or execution evidence; inspect the delegation result and current agent registry.
- **Bounded busy wait:** a live executor and wait handle/process are verified; retain its deadline and collect the result instead of starting another sender.
- **Transport failure:** inspect the actual error and current profile/socket/UI checks; report the verified cause, or **unknown** with the next diagnostic.
- **Delivered, processing unconfirmed:** delivery evidence exists for this exact revision, but no substantive acknowledgement or response; inspect incoming handoffs before following up. Historical delivery of another revision does not settle the current one.

Escalate to the parent with those facts and a bounded next action when the delegate cannot progress. When execution never started or non-delivery is verified, and no sender is active, the parent may take over an already-authorized send without asking the user for the same permission again. A lost receipt leaves delivery unknown: diagnose first; it is not automatic permission to repeat the send. Do not send duplicate pings, wake a rate-limited agent, or claim guaranteed exactly-once delivery when a receipt was lost. Keep delivery and subsequent processing separately visible.

## Periodic supervision and rate limits

When periodic supervision is requested, choose a proportionate cadence; 15 minutes is a starting point for an active project, not a universal requirement. Use a real local scheduler when checks require local sockets or files. Record its identity, enabled state, next run and a successful run. Until verified, say **planned, not installed**. Explain that local checks depend on the machine running. Do not install a second monitor without checking existing ones.

At each check, inspect new handoffs, latest progress, waiting deadlines and resource reservations. Notify or wake the coordinator on actionable changes, rather than producing a stream of unchanged status messages.

For a reported rate limit, retain its source, affected agent/profile, observed time and reset time with timezone. If duration is unknown, record unknown; do not infer a reset time. Avoid repeated wake attempts while limited. A passed reset time permits checking availability, not bypassing ownership, approval or acceptance gates. Respect an explicit pause and its resumption condition.

## Serialize scarce resources

Reserve shared test systems with a named owner, bounded scope, start/end condition, allowed parallel load and rollback requirements. Announce both start and completion. Expired historical windows are not reusable authorization. Release a blocked slot rather than reserving it indefinitely; the next owner starts after a confirmed handover.

For shared signing hardware, coordinate one signer at a time. Preserve configured signing. An actual card failure stops the attempt; obtain any required retry authorization rather than silently retrying or making unsigned commits.

Stage reversible changes into a concrete, reviewable result before requesting a final activation decision. Preserve unrelated work and a real rollback path. Do not activate a broad package overlay when only a narrow tested change was authorized.

## Report evidence and decisions

Keep these claims separate: implementation, tests, independent review, peer acceptance, full CI, artifact provenance, deployment, and live behavior. Bind each to the revision tested. Old green checks remain historical evidence after changes. A successful CI job with review findings is not a clean review.

Use the applicable implementation skills, such as Superpowers debugging/TDD and review/verification workflows. This coordinator skill must not turn a communication turn into permission for source changes or a review into deployment approval.

For a user decision, give the concrete choice, its consequence and a recommendation. For status, lead with completed changes and current blockers; identify the next responsible action. Do not report a timer, ping, build, review or deployment as complete merely because it was delegated.

For proactive coding assignments, carry the verifiable standing user delegation mandate, project, existing repository owner and bounded scope in the full handoff. Do not require another direct confirmation when this already authorizes the work. Without that mandate, obtain the missing authorization; a ping, monitor or coordinator title alone grants none.
