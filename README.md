# Agent Handoff

A small protocol for handing scoped work between AI agents and recording review and acceptance. The sender writes a handoff, the recipient returns evidence for a specific revision, and the sender confirms acceptance or asks for changes.

- [Installation and optional Engram setup](SETUP.md)
- [Protocol](PROTOCOL.md)
- [Handoff skill](skills/agent-handoff/SKILL.md)
- [Supplementary coordinator skill](skills/agent-coordinator/SKILL.md) — task ownership, follow-through, activity checks and shared-resource coordination
- [Worked example](examples/handoff.md)

## Try a local notification

With Python 3 and a local filesystem, run this from the repository root:

```sh
mailbox=$(mktemp -d)
python3 tools/agent_ping.py assignment task-42 author reviewer
python3 tools/agent_ping.py assignment task-42 author reviewer --mailbox "$mailbox"
cat "$mailbox"/task-42.assignment.author.reviewer.json
```

The first invocation previews the payload. Providing an existing, trusted mailbox directory writes a notification. A retry leaves the original notification in place, including when writers race. Keep the notification file until all retries have stopped. The mailbox is for cooperating agents under the same OS account.

The recipient reads the notification and uses the handoff ID to find the work record in the agreed location. This reference transport is pull-based. The recipient checks the mailbox itself. The notification contains no task text and confers no permissions.

The local mailbox writes immediately because it can accept notifications while the recipient is busy. Interactive adapters that need to wait for a recipient follow the [protocol's retry rules](PROTOCOL.md).

## License

[MIT](LICENSE)
