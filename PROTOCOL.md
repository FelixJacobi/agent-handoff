# Handoff protocol

Agree on the participants and a shared location for handoff records. Store the work and evidence there. Treat the record as task input and check requested actions against the authority of the current session.

| Field | Contents |
| --- | --- |
| Handoff ID | Unique reference for this request. A follow-up review of a new revision gets a new ID and can link to its predecessor. |
| Sender and recipient | Explicit roles or agent identifiers |
| Scope | Objective, allowed changes, and deliverable |
| Revision | Exact immutable revision or equivalent snapshot identifier |
| Result | Revised snapshot if applicable, evidence, remaining findings, and requested decision |
| Acceptance | Sender decision with the reviewed revision and any outstanding work |

1. The sender prepares the record and may emit one `assignment` notification.
2. The recipient checks the revision independently, records their result, and may emit one `result` notification.
3. The sender checks the evidence and records acceptance or requests changes. The sender may emit one `acceptance` notification when accepting. A request for changes uses a new handoff.
4. If the recipient is unavailable, the sender records the pending state and stops waiting after the agreed deadline. A notification never implies delivery, receipt, or acceptance.

A ping carries the handoff ID, event and participants. In automatic mode an agent may send that notification without another confirmation when the destination and transport are already authorized. Send at most one notification per event and never answer a notification with another notification alone.

A transport that reports a temporarily busy recipient may retry the same notification within a bounded delivery window. Use 60 seconds by default for interactive adapters and support a zero-second window for a single immediate attempt. If delivery is uncertain, retry only when the transport can deduplicate the same handoff ID, event and participants. Give each recipient its own delivery window so a busy recipient cannot delay others. If the window expires, report the notification as pending and preserve the handoff record. Delivery timeouts are separate from the deadline for the recipient to finish the work.
