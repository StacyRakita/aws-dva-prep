#!/usr/bin/env python3
"""Rewrite the AWS plan for DVA-C03: 8 days (6 to 13 Dec 2026), exam on 14 Dec. Idempotent."""
import json, os, re

INDEX = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "index.html")
ser = lambda d: json.dumps(d, ensure_ascii=False).replace("</", "<\\/")

BG = "https://docs.aws.amazon.com/bedrock/latest/userguide/"
AC = "https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/"
ECR = "https://docs.aws.amazon.com/AmazonECR/latest/userguide/"
ECS = "https://docs.aws.amazon.com/AmazonECS/latest/developerguide/"
S3 = "https://docs.aws.amazon.com/AmazonS3/latest/userguide/"
CF = "https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/"
EXAM_GUIDE = "https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/developer-associate-03.html"


def day(title, videos=(), theory=(), quiz=(), target=40, tasks="", act="", read=(), mock=""):
    p = {"title": title, "videos": [list(v) for v in videos], "theory": list(theory), "quiz": list(quiz),
         "target": target, "tasks": tasks, "act": act}
    if read:
        p["read"] = [list(r) for r in read]
    if mock:
        p["mock"] = mock
    return p


# Course: Neal Davis, "AWS Certified Developer Associate Exam Training DVA-C03" (13 sections, about 17 h).
# Real durations: sections 1-6 (9 min, 60 min, 25 min, 2 h 28 min, 1 h 48 min, 59 min). Others are estimates, marked with "≈".
# 8 days left (6-13 Dec 2026), exam on 14 Dec: sections 1-2 are already watched, section 4 and 12 are optional.
PLAN = [
    day("Sun 6 Dec · S3, CloudFront, CLI and CloudFormation (sections 3, 5, 6)",
        [("Section 3: AWS CLI", 25), ("Section 5: S3 and CloudFront", 108), ("Section 6: Infrastructure as Code and PaaS", 59)],
        ["cli-sdk", "s3", "cloudfront", "cfn", "beanstalk"], ["iam", "iam-adv", "cli-sdk", "s3", "cloudfront", "cfn"], 22),
    day("Mon 7 Dec · Lambda, SAM and DynamoDB (sections 7, 8: the biggest topics)",
        [("Section 7: AWS Lambda and AWS SAM (≈)", 96), ("Section 8: Amazon DynamoDB (≈)", 98)],
        ["lambda", "sam", "dynamodb"], ["lambda", "sam", "dynamodb"], 26),
    day("Tue 8 Dec · SQS, SNS, API Gateway, then security and monitoring (sections 9, 13)",
        [("Section 9: Application Integration and APIs (≈)", 102), ("Section 13: Management and Security (≈)", 87)],
        ["messaging", "apigw", "stepfunctions", "security", "cognito", "monitoring"], ["messaging", "apigw", "security", "cognito", "monitoring"], 22),
    day("Wed 9 Dec · Containers, CI/CD and databases (sections 10, 11; section 12 only if time allows)",
        [("Section 10: Containers on ECS and EKS (≈)", 82), ("Section 11: Developer Tools, CI/CD (≈)", 65), ("Section 12: Databases and Analytics, at 2x, optional (≈)", 80)],
        ["ecs", "cicd", "patterns", "rds"], ["containers", "ecs", "cicd", "rds"], 22),
    day("Thu 10 Dec · NEW in C03: AI security and AI dev tools (not in the course)",
        quiz=["ai", "aidev"], target=26,
        read=[("Bedrock and interface VPC endpoints (AWS PrivateLink)", 10, BG + "vpc-interface-endpoints.html"),
              ("Amazon Bedrock Guardrails: what each filter does (concepts, not setup)", 15, BG + "guardrails.html"),
              ("Guardrails: the prompt attack filter", 10, BG + "guardrails-prompt-attack.html"),
              ("Bedrock model invocation logging", 10, BG + "model-invocation-logging.html"),
              ("What is Amazon Bedrock AgentCore: the components", 15, AC + "what-is-bedrock-agentcore.html"),
              ("AgentCore Runtime sessions and isolation", 10, AC + "runtime-sessions.html"),
              ("Bedrock Agents: return of control", 10, BG + "agents-returncontrol.html"),
              ("Kiro specs: spec-driven development", 10, "https://kiro.dev/docs/specs/"),
              ("Kiro steering and hooks", 10, "https://kiro.dev/docs/steering/")]),
    day("Fri 11 Dec · Mock 1 (65 questions, 130 minutes)",
        theory=["exam"], tasks="Sit Mock 1 in one go, without pauses. Then go through every mistake (Progress tab) and note your three weakest topics.",
        act="exam", target=0, mock="m1"),
    day("Sat 12 Dec · Fix the gaps, then Mock 2",
        theory=["limits"], tasks="Morning: Practice → Weak topics and Practice → Mistakes for your weakest topics (about an hour), plus section 4 (VPC, EC2, ELB) at 2x if EC2 or load balancing was weak. Then sit Mock 2. If you prefer an outside check, take the course practice test instead.",
        act="exam", target=0, mock="m2"),
    day("Sun 13 Dec · Exam cram and rest. The exam is tomorrow",
        theory=["limits", "exam"], tasks="No new material. Open the Cram tab: Key numbers, the glossary (hide known terms) and the If-you-see list. Read the course exam cram PDF, redo the Mistakes, and look once more at the AI security questions you missed. Prepare your ID and sleep well.",
        target=0),
]
assert len(PLAN) == 8


def main():
    s = open(INDEX, encoding="utf-8").read()
    m = re.search(r"var D = (\{.*?\});\n", s, re.S)
    raw = m.group(1)
    D = json.loads(raw)
    assert ser(D) == raw
    for p in PLAN:
        for g in p["theory"]:
            assert g in D["GROUPS"], g
        for t in p["quiz"]:
            assert t in D["TOPICS"], t
    D["PLAN"] = PLAN
    s = s.replace("var D = " + raw + ";\n", "var D = " + ser(D) + ";\n", 1)

    # a "Read" card for plan days that point at AWS documentation (links open in the Telegram browser)
    marker = "  if(hasT&&D.GM){ var rl=readingList(p.theory);"
    if "p.read&&p.read.length" not in s:
        assert s.count(marker) == 1
        card = ("  if(p.read&&p.read.length){ h+='<div class=\"card\"><h3>'+(nn++)+'. Read (AWS documentation)</h3>'+p.read.map(function(r){ return '<a class=\"item\" data-ext=\"'+esc(r[2])+'\" href=\"'+esc(r[2])+'\" target=\"_blank\" rel=\"noopener\" style=\"text-decoration:none;color:inherit\"><span>'+esc(r[0])+'</span><span class=\"muted\">'+r[1]+' min</span></a>'; }).join(\"\")+'<div class=\"muted\" style=\"margin-top:6px\">About '+p.read.reduce(function(a,r){ return a+r[1]; },0)+' min. These are the official pages the questions are based on.</div></div>'; }\n")
        s = s.replace(marker, card + marker, 1)
        bind = "  main.innerHTML=h;\n  var b; if((b=main.querySelector('[data-go]')))"
        assert s.count(bind) == 1
        s = s.replace(bind, "  main.innerHTML=h;\n  main.querySelectorAll(\"[data-ext]\").forEach(function(a){ a.onclick=function(e){ if(tg&&tg.openLink){ e.preventDefault(); try{ tg.openLink(a.dataset.ext); }catch(x){ window.open(a.dataset.ext,\"_blank\"); } } }; });\n  var b; if((b=main.querySelector('[data-go]')))", 1)
    s = s.replace("days done. No dates: take it at your own pace.", "days done. Dates are in the day titles, exam on 14 Dec.")
    open(INDEX, "w", encoding="utf-8").write(s)
    print("plan: %d days, %d of them with AWS documentation reading" % (len(PLAN), sum(1 for p in PLAN if p.get("read"))))


if __name__ == "__main__":
    main()
