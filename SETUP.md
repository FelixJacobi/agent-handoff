# Set up Agent Handoff

Use an absolute path to the checkout in the commands below.

## Codex

```sh
codex plugin marketplace add "$PWD"
codex plugin add agent-handoff@handoff-local
```

Start a new session and look for the `agent-handoff` skill. See the [Codex plugin documentation](https://developers.openai.com/plugins/build/plugins).

## Claude Code

```sh
claude plugin marketplace add "$PWD"
claude plugin install agent-handoff@handoff-local --scope user
```

Start a new session and look for `/agent-handoff:agent-handoff`. For a single session use `claude --plugin-dir "$PWD"`. See the [Claude Code plugin documentation](https://code.claude.com/docs/en/plugins).

## Antigravity CLI

```sh
agy plugin install "$PWD"
agy plugin list
```

Check that `agent-handoff` is enabled and provides the `agent-handoff` and `agent-coordinator` skills, then start a new session. See the [Antigravity plugin documentation](https://antigravity.google/docs/plugins/).

## Other local agents

For a host with Agent Skills support, copy the complete [handoff skill directory](skills/agent-handoff) and, when needed, the supplementary [coordinator skill directory](skills/agent-coordinator) to its documented skills directory. From a separate shell, you can run the optional notification helper using the [checkout-based example](README.md#try-a-local-notification).

## Choose a shared record store

A private directory accessible to both agents is sufficient. Agree on the directory and how a handoff ID maps to a record before sending a ping. The file mailbox example needs only Python 3 and a local filesystem supporting hard links.

Engram is an optional shared record store. Use an existing [Engram MCP setup](https://github.com/Gentleman-Programming/engram/blob/main/docs/AGENT-SETUP.md) on both agents. Check that the connection exposes the memory tools needed to write, find and read records. Both agents must be authorized for the same store and project. For a test use a disposable store and a synthetic record. With a local Engram installation you can point both processes at the same absolute `ENGRAM_DATA_DIR`. Save the handoff under a unique topic key and have the second agent read the full observation and verify the ID, participants and revision. Only then try sending a notification carrying that ID.

The plugins provide the skill. Choose the record store and run the notification helper separately when needed.
