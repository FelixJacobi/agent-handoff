#!/usr/bin/env python3
"""Preview or deposit an idempotent handoff notification."""

import argparse
import json
import os
from pathlib import Path
import re
import tempfile


def identifier(value):
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}", value):
        raise argparse.ArgumentTypeError("expected 1–64 letters, digits, underscores or hyphens, starting with a letter or digit")
    return value


def deposit(destination, payload):
    """Make the complete notification visible without replacing a prior one."""
    with tempfile.NamedTemporaryFile(dir=destination.parent) as staged:
        staged.write(payload.encode("utf-8"))
        staged.flush()
        try:
            os.link(staged.name, destination)
        except FileExistsError:
            print(f"Already present: {destination.name}")
        else:
            print(f"Delivered to mailbox: {destination.name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("event", choices=("assignment", "result", "acceptance"))
    parser.add_argument("handoff", type=identifier)
    parser.add_argument("sender", type=identifier)
    parser.add_argument("recipient", type=identifier)
    parser.add_argument("--mailbox", type=Path, help="existing local mailbox; omit to preview")
    args = parser.parse_args()
    if args.sender == args.recipient:
        parser.error("sender and recipient must differ")

    notification = {
        "version": 1,
        "event": args.event,
        "handoff": args.handoff,
        "sender": args.sender,
        "recipient": args.recipient,
    }
    payload = json.dumps(notification) + "\n"
    if args.mailbox is None:
        print(payload, end="")
        return

    filename = f"{args.handoff}.{args.event}.{args.sender}.{args.recipient}.json"
    try:
        deposit(args.mailbox / filename, payload)
    except OSError as error:
        parser.exit(1, f"Could not deposit notification: {error}\n")


if __name__ == "__main__":
    main()
