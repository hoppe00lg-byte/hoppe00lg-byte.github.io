#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Send the 2026-12-25 Industry Daily 12 draft to the AI OFFICE relay Gemini reviewer and collect the reply."""
import json
import os
import sys
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://ai-office-relay-4973.onrender.com"
KEY = os.environ["RELAY_SHARED_KEY"]
TOPIC = "인사이트 브리프 산업 데일리 12선 배포 전 제미나이 검수 (2026-12-25) · industry-daily-12-20261225"
TAG = sys.argv[1] if len(sys.argv) > 1 else "attempt1"


def call(method, path, payload=None, timeout=90):
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method,
                                 headers={"X-API-Key": KEY, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")[:500]
        return e.code, {"error": body}
    except Exception as e:
        return 0, {"error": repr(e)}


def find_item(item_id):
    st, feed = call("GET", "/api/agent-chat/feed?limit=150")
    if st != 200:
        return None
    for it in feed.get("items", []):
        if it.get("id") == item_id:
            return it
    return None


def main():
    prompt = open(os.path.join(ROOT, "_gemini_msg_1225.txt"), encoding="utf-8").read()
    print("prompt chars:", len(prompt), "tag:", TAG)
    st, resp = call("POST", "/api/agent-chat/review", {"message": prompt, "reviewers": ["gemini"], "topic": TOPIC})
    print("POST status:", st)
    if st != 200:
        print("ERROR:", str(resp)[:400])
        sys.exit(3)
    item = resp.get("item", {})
    item_id = item.get("id")
    print("item_id:", item_id, "status:", item.get("status"))
    deadline = time.time() + 150
    got = None
    while time.time() < deadline:
        time.sleep(4)
        g = find_item(item_id)
        if g and g.get("status") == "done":
            got = g
            break
    if not got:
        print("TIMEOUT waiting for reply", item_id)
        sys.exit(2)
    with open(os.path.join(ROOT, f"_gemini_reply_1225_{TAG}.json"), "w", encoding="utf-8") as f:
        json.dump(got, f, ensure_ascii=False, indent=1)
    print("done failed=", got.get("failed"), "replied_by=", got.get("replied_by"), "chars=", len(got.get("reply") or ""))
    print("REPLY:\n", (got.get("reply") or "")[:3000])


if __name__ == "__main__":
    main()
