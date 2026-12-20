#!/usr/bin/env python3
"""Add mini mocks (30 questions, 60 minutes) to D.MOCKS. Each big mock is split into two halves (A, B) and 5 questions stay out.
The big mocks are not changed. Idempotent: existing mini entries are replaced. NOTE: tools/make_mocks.py rebuilds D.MOCKS
from scratch and would drop the minis, so run this script again after it.
Half counts follow the exam weights scaled to 30: dev 9, sec 8, dep 7, ts 6. Multi-answer questions are shared evenly.
"""
import json, os, random, re
from collections import Counter

INDEX = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "index.html")
ser = lambda d: json.dumps(d, ensure_ascii=False).replace("</", "<\\/")
HALF = {"dev": 9, "sec": 8, "dep": 7, "ts": 6}


def main():
    s = open(INDEX, encoding="utf-8").read()
    raw = re.search(r"var D = (\{.*?\});\n", s, re.S).group(1)
    D = json.loads(raw)
    assert ser(D) == raw
    byid = {q["id"]: q for q in D["Q"]}
    big = [m for m in D["MOCKS"] if not m.get("mini")]
    minis = []
    for mi, mk in enumerate(big):
        rnd = random.Random(30000 + mi)
        halves = [[], []]
        for dom, need in HALF.items():
            qs = [byid[i] for i in mk["ids"] if byid[i]["d"] == dom]
            multi = [q for q in qs if isinstance(q["a"], list)]
            single = [q for q in qs if not isinstance(q["a"], list)]
            rnd.shuffle(multi); rnd.shuffle(single)
            # multi-answer questions alternate between halves (the start alternates per domain and per mock)
            order = multi + single
            a, b = [], []
            for k, q in enumerate(multi):
                ((a, b)[(k + mi + len(halves[0])) % 2]).append(q)
            for q in single:
                if len(a) < need: a.append(q)
                elif len(b) < need: b.append(q)
            a, b = a[:need], b[:need]
            halves[0] += a; halves[1] += b
        for hi, h in enumerate(halves):
            rnd.shuffle(h)
            minis.append({"id": "%s%s" % (mk["id"], "ab"[hi]), "name": "Mini %s%s" % (mk["id"][1:], "AB"[hi]),
                          "ids": [q["id"] for q in h], "mini": True, "minutes": 60})
    ids = [i for m in minis for i in m["ids"]]
    assert len(ids) == len(set(ids)), "duplicate question across minis"
    bigids = {i for m in big for i in m["ids"]}
    assert set(ids) <= bigids
    for m in minis:
        assert len(m["ids"]) == 30, (m["id"], len(m["ids"]))
        assert dict(Counter(byid[i]["d"] for i in m["ids"])) == HALF, m["id"]
    D["MOCKS"] = big + minis
    s = s.replace("var D = " + raw + ";\n", "var D = " + ser(D) + ";\n", 1)
    open(INDEX, "w", encoding="utf-8").write(s)
    for m in minis:
        qs = [byid[i] for i in m["ids"]]
        print(m["name"], len(qs), dict(Counter(q["d"] for q in qs)), "multi", sum(isinstance(q["a"], list) for q in qs))
    print("minis", len(minis), "questions", len(ids), "left out", len(bigids) - len(ids))


if __name__ == "__main__":
    main()
