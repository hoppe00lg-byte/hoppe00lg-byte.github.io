#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12-27 산업 데일리 12선 2차 제미나이 재검수 — POST 후 since 로 폴링(피드 limit<=100)."""
import json, os, sys, time, urllib.request, urllib.error, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://ai-office-relay-4973.onrender.com"
KEY = os.environ["RELAY_SHARED_KEY"]
TOPIC = "인사이트 브리프 산업 데일리 12선 배포 전 제미나이 검수 (2026-12-27) · industry-daily-12-20261227"
TAG = sys.argv[1] if len(sys.argv) > 1 else "attempt2"


def call(method, path, payload=None, timeout=90):
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method,
                                 headers={"X-API-Key": KEY, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode("utf-8", "replace")[:500]}
    except Exception as e:
        return 0, {"error": repr(e)}


def main():
    prompt = open(os.path.join(ROOT, "_gemini_msg_1227b.txt"), encoding="utf-8").read()
    print("prompt chars:", len(prompt), "tag:", TAG)
    since = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    st, resp = call("POST", "/api/agent-chat/review", {"message": prompt, "reviewers": ["gemini"], "topic": TOPIC})
    print("POST status:", st)
    if st != 200:
        print("ERROR:", str(resp)[:400]); sys.exit(3)
    item = resp.get("item", {})
    item_id = item.get("id")
    print("item_id:", item_id, "status:", item.get("status"), "since:", since)
    deadline = time.time() + 200
    got = None
    while time.time() < deadline:
        time.sleep(5)
        s, feed = call("GET", f"/api/agent-chat/feed?since={since}&limit=100")
        if s != 200:
            print("feed", s, str(feed)[:150]); continue
        for it in feed.get("items", []):
            if it.get("id") == item_id and it.get("status") == "done":
                got = it; break
        if got: break
    if not got:
        print("TIMEOUT waiting for reply", item_id); sys.exit(2)
    with open(os.path.join(ROOT, f"_gemini_reply_1227_{TAG}.json"), "w", encoding="utf-8") as f:
        json.dump(got, f, ensure_ascii=False, indent=1)
    print("done failed=", got.get("failed"), "replied_by=", got.get("replied_by"), "chars=", len(got.get("reply") or ""))
    print("REPLY:\n", got.get("reply"))


if __name__ == "__main__":
    main()
