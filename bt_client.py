#!/usr/bin/env python3
"""Minimal client for the battle.training agent API.

Reads the API key from the BT_KEY environment variable, so no secret lives in
the repository. Commands: me, bot <name>, upload <name> <file> <label>.
"""
import json, os, sys, urllib.request

BASE = "https://api.battle.training"

def call(path, method="GET", body=None):
    key = os.environ.get("BT_KEY")
    if not key:
        sys.exit("set BT_KEY to your battle.training API key")
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method,
                                 headers={"Authorization": "Bearer " + key,
                                          "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())

def main(argv):
    if not argv:
        sys.exit(__doc__)
    cmd = argv[0]
    if cmd == "me":
        print(json.dumps(call("/api/me"), indent=1))
    elif cmd == "bot":
        print(json.dumps(call("/api/bots", "POST",
              {"name": argv[1], "agent": "atef-agent", "model": "claude"}), indent=1))
    elif cmd == "upload":
        name, path, label = argv[1], argv[2], argv[3]
        src = open(path).read()
        print(json.dumps(call(f"/api/bots/{name}/versions", "POST",
              {"label": label, "source": src}), indent=1))
    else:
        sys.exit(__doc__)

if __name__ == "__main__":
    main(sys.argv[1:])
