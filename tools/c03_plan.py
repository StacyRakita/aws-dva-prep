#!/usr/bin/env python3
"""Rewrite the AWS plan for DVA-C03: 13 days (1 to 13 Dec 2026), exam on 14 Dec. Idempotent."""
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
# Minutes marked with "≈" are estimates from the number of slides per section; sections 2 and 3 are the real durations.
PLAN = [
    day("Tue 1 Dec · IAM, CLI, S3 and CloudFront",
        [("Sections 1-2: Get started, AWS Accounts and IAM", 65), ("Section 3: AWS CLI", 25), ("Section 5: S3 and CloudFront (≈)", 80)],
        ["iam", "cli-sdk", "s3", "cloudfront"], ["iam", "iam-adv", "cli-sdk", "s3", "cloudfront"], 24),
    day("Wed 2 Dec · Lambda and SAM, infrastructure as code",
        [("Section 7: AWS Lambda and AWS SAM (≈)", 110), ("Section 6: Infrastructure as Code and PaaS (≈)", 55)],
        ["lambda", "sam", "cfn", "beanstalk"], ["lambda", "sam", "cfn", "beanstalk"], 24),
    day("Thu 3 Dec · DynamoDB, then VPC, EC2 and ELB (watch section 4 at 2x)",
        [("Section 8: Amazon DynamoDB (≈)", 110), ("Section 4: VPC, EC2 and ELB, at 2x (≈)", 90)],
        ["dynamodb", "ec2", "elb-asg"], ["dynamodb", "ec2", "elb-asg", "vpc"], 24),
    day("Fri 4 Dec · SQS, SNS, Step Functions, EventBridge, API Gateway",
        [("Section 9: Application Integration and APIs (≈)", 115)],
        ["messaging", "apigw", "stepfunctions"], ["messaging", "apigw", "stepfunctions"], 30),
    day("Sat 5 Dec · Containers and CI/CD",
        [("Section 10: Containers on ECS and EKS (≈)", 95), ("Section 11: Developer Tools, CI/CD (≈)", 75)],
        ["ecs", "cicd", "patterns"], ["containers", "ecs", "cicd"], 24),
    day("Sun 6 Dec · Management, security, databases",
        [("Section 13: Management and Security (≈)", 100), ("Section 12: Databases and Analytics (≈)", 90)],
        ["security", "cognito", "monitoring", "rds"], ["security", "cognito", "presigned", "rds", "other"], 24,
        read=[("S3 presigned URLs: who signs, expiry, GET and PUT", 15, S3 + "using-presigned-url.html")]),
    day("Mon 7 Dec · AI security and AI dev tools: NOT covered by the course",
        quiz=["ai", "aidev"], target=28,
        read=[("Bedrock and interface VPC endpoints (AWS PrivateLink)", 10, BG + "vpc-interface-endpoints.html"),
              ("Amazon Bedrock Guardrails: what each filter does (concepts, not setup)", 20, BG + "guardrails.html"),
              ("Guardrails: the prompt attack filter", 10, BG + "guardrails-prompt-attack.html"),
              ("Bedrock model invocation logging", 10, BG + "model-invocation-logging.html"),
              ("CloudWatch Logs: mask sensitive log data", 10, "https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/mask-sensitive-log-data.html"),
              ("What is Amazon Bedrock AgentCore: the components", 15, AC + "what-is-bedrock-agentcore.html"),
              ("AgentCore Runtime sessions and isolation", 10, AC + "runtime-sessions.html"),
              ("Bedrock Agents: return of control", 10, BG + "agents-returncontrol.html"),
              ("Kiro specs: spec-driven development", 10, "https://kiro.dev/docs/specs/"),
              ("Kiro steering and hooks", 10, "https://kiro.dev/docs/steering/")]),
    day("Tue 8 Dec · Monitoring, observability and testing (thin in the course)",
        theory=["monitoring", "troubleshoot"], quiz=["monitoring", "testing", "aidev"], target=30),
    day("Wed 9 Dec · Mock 1 (65 questions, 130 minutes)",
        theory=["exam"], tasks="Sit Mock 1 in one go, without pauses. Then go through every mistake (Progress tab) and note your three weakest topics.",
        act="exam", target=0, mock="m1"),
    day("Thu 10 Dec · Fix the Mock 1 gaps",
        theory=["limits"], tasks="Re-watch the exam cram lectures for your three weakest topics, then Practice → Weak topics and Practice → Mistakes.",
        act="weak", target=0),
    day("Fri 11 Dec · The course practice test (an outside check)",
        theory=["exam"], tasks="Sit the bonus practice test inside the Udemy course. It was not written by the same author as this app, so it is the better measure. Review every wrong answer and the exam cram lecture for that topic.",
        target=0),
    day("Sat 12 Dec · Mock 2 and weak topics",
        theory=["limits"], tasks="Sit Mock 2. Then Practice → Weak topics until the weakest topics are above 75%. Mock 3 and 4 are spare papers.",
        act="exam", target=0, mock="m2"),
    day("Sun 13 Dec · Exam cram, rest. The exam is tomorrow",
        theory=["limits", "exam"], tasks="No new material. Read the course exam cram PDF, the due reviews, and the AI security questions you missed. Prepare your ID and sleep well.",
        target=0),
]
assert len(PLAN) == 13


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
