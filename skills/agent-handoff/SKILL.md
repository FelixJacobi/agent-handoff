---
name: agent-handoff
description: Hand off scoped work to an authorized peer agent and verify evidence before accepting the result.
---

Write the task to the agreed location before notifying the peer. Include a stable handoff ID, sender, recipient, exact revision, scope, deliverable and deadline.

Independently verify the referenced work. Record the revision reviewed, evidence, remaining findings and the decision requested. The sender checks the evidence and records acceptance or opens a new handoff for changes. Participation does not expand either agent's authority.

Use an authorized transport to notify the peer at most once per assignment, result or acceptance. A notification-only ping is allowed in automatic mode when the destination and transport are already authorized. A ping carries only a reference and does not itself call for a reply. Stop waiting at the agreed deadline and record unfinished work.

Use the shared record store agreed with the peer. A private shared directory works. If both agents already have authorized Engram access to the same project and store, use a unique topic key per handoff and read the full matching record. Confirm the ID, participants and revision before acting.

An explicit standing user mandate may authorize a coordinator to delegate work. The handoff must identify verifiable authorization, project, existing repository owner and bounded scope. After reading the full record and checking those facts, the recipient may start within that mandate without a repeated direct user confirmation. A quoted approval without a verified delegation mandate is insufficient. A reference-only notification does not impose a new read-only turn on independently authorized work; explicit user restrictions still apply. Neither a notification nor monitoring expands scope or authorizes signing retries or deployment.

When a Codex recipient uses a different known aip profile, a `thread not loaded` response from the current app server only describes that server. Use the running daemon for the recipient's profile. For example, for profile `home`, pass the exact thread ID and a reference-only message:

```sh
(
  eval "$(aip env codex home)"
  socket_path=$(codex app-server daemon version | jq -er 'select(.status == "running") | .socketPath') || exit
  codex queue --remote "unix://${socket_path}" --thread "$thread_id" --message "$ping"
)
```

For a notification-only handoff, omit `--resume`. `Queued message` confirms that the target daemon accepted the message. Record it as queued and use the shared handoff record to verify receipt.
