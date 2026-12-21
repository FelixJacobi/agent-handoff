---
name: agent-handoff
description: Hand off scoped work to an authorized peer agent and verify evidence before accepting the result.
---

Write the task to the agreed location before notifying the peer. Include a stable handoff ID, sender, recipient, exact revision, scope, deliverable and deadline.

Independently verify the referenced work. Record the revision reviewed, evidence, remaining findings and the decision requested. The sender checks the evidence and records acceptance or opens a new handoff for changes. Participation does not expand either agent's authority.

Use an authorized transport to notify the peer at most once per assignment, result or acceptance. A notification-only ping is allowed in automatic mode when the destination and transport are already authorized. A ping carries only a reference and does not itself call for a reply. Stop waiting at the agreed deadline and record unfinished work.

Use the shared record store agreed with the peer. A private shared directory works. If both agents already have authorized Engram access to the same project and store, use a unique topic key per handoff and read the full matching record. Confirm the ID, participants and revision before acting.
