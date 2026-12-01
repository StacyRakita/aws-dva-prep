#!/usr/bin/env python3
"""Payload limits for SQS, SNS, EventBridge and asynchronous Lambda invocations went from 256 KB to 1 MB in 2026
(AWS compute blog, January 2026; SNS announcement, September 2026). Fix the bank and the notes. Idempotent.
Step Functions (256 KB per state) is intentionally left as it is."""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ser = lambda d: json.dumps(d, ensure_ascii=False).replace("</", "<\\/")
NOTE = "1 MB (was 256 KB before 2026; older material may still say 256 KB)"

p = os.path.join(ROOT, "index.html")
s = open(p, encoding="utf-8").read()
raw = re.search(r"var D = (\{.*?\});\n", s, re.S).group(1)
D = json.loads(raw)
assert ser(D) == raw
for q in D["Q"]:
    if q["id"] == 1175048208:
        q["q"] = "A message larger than the maximum SQS message size (1 MB) must be sent through SQS. What is the standard approach?"
        q["o"] = ["Compress the message with gzip and send it as a binary message attribute",
                  "Store the payload in S3 and send a reference, for example with the SQS Extended Client Library",
                  "Switch to a FIFO queue, which accepts messages of any size",
                  "Raise the queue's maximum message size to 10 MB in the queue settings"]
        q["a"] = 1
        q["e"] = "SQS messages are limited to <b>1 MB</b> (raised from 256 KB in 2026). For larger payloads the <b>Extended Client Library</b> stores the body in S3 and sends a pointer."
        q["w"] = "Attributes count toward the size limit. FIFO queues have the same size limit. The queue setting cannot exceed the service maximum."
cards = {2457946407: "6 MB / " + NOTE, 2949730598: NOTE, 3744358186: NOTE}
for c in D["C"]:
    if c["id"] in cards:
        c["b"] = cards[c["id"]]
s = s.replace("var D = " + raw + ";\n", "var D = " + ser(D) + ";\n", 1)
open(p, "w", encoding="utf-8").write(s)

p = os.path.join(ROOT, "guide.html")
g = open(p, encoding="utf-8").read()
pairs = [
    ("6 MB / 256 KB", "6 MB / 1 MB"),
    ("<b>256 KB</b><span>message", "<b>1 MB</b><span>message"),
    ("sync 6 MB, async 256 KB", "sync 6 MB, async 1 MB"),
    ("sync payload 6 MB, async 256 KB", "sync payload 6 MB, async 1 MB"),
    ("SQS</b>: 256 KB", "SQS</b>: 1 MB"), ("SQS : 256 KB", "SQS : 1 MB"),
    ("SNS</b>: 256 KB message", "SNS</b>: 1 MB message"), ("SNS : 256 KB message", "SNS : 1 MB message"),
    ("Message up to 256 KB (bigger", "Message up to 1 MB (bigger"),
    ("Message size 1 byte to 256 KB", "Message size 1 byte to 1 MB"),
    ("Message size 256 KB; message attributes", "Message size up to 1 MB; message attributes"),
]
n = 0
for a, b in pairs:
    n += g.count(a)
    g = g.replace(a, b)
open(p, "w", encoding="utf-8").write(g)
print("guide replacements:", n)
left = [g[max(0, m.start() - 80):m.end() + 20].replace("\n", " ") for m in re.finditer(r"256\s?KB", g)]
print("remaining 256 KB in guide:", len(left))
for x in left:
    print("  ", x)
