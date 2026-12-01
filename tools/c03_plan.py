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


PLAN = [
    day("Tue 1 Dec · IAM, CLI/SDK and S3",
        [("IAM & AWS CLI", 58), ("AWS CLI, SDK, IAM Roles & Policies", 26), ("Amazon S3 Introduction", 49), ("Advanced Amazon S3", 23), ("Amazon S3 Security", 49)],
        ["iam", "cli-sdk", "s3"], ["iam", "cli-sdk", "s3"], 30),
    day("Wed 2 Dec · Lambda (a core topic: do not rush)",
        [("Lambda: intro, invocations, events, destinations, permissions, env vars, monitoring", 92), ("Lambda: VPC, performance, layers, concurrency, versions, URLs, limits", 92)],
        ["lambda"], ["lambda"], 35),
    day("Thu 3 Dec · DynamoDB and API Gateway",
        [("DynamoDB", 106), ("API Gateway", 82)],
        ["dynamodb", "apigw"], ["dynamodb", "apigw"], 35),
    day("Fri 4 Dec · SQS, SNS, Kinesis, Cognito, Step Functions",
        [("SQS, SNS & Kinesis", 102), ("Cognito", 39), ("Other Serverless: Step Functions & AppSync", 58)],
        ["messaging", "cognito", "stepfunctions"], ["messaging", "cognito", "stepfunctions"], 35),
    day("Sat 5 Dec · Infrastructure as code, Beanstalk and testing",
        [("CloudFormation", 71), ("SAM", 35), ("CDK", 26), ("Elastic Beanstalk", 59)],
        ["cfn", "sam", "cdk", "beanstalk"], ["cfn", "sam", "cdk", "beanstalk", "testing"], 35),
    day("Sun 6 Dec · CI/CD and containers (ECR, ECS, EKS, Fargate)",
        [("AWS CICD", 91), ("ECS, ECR & Fargate", 71)],
        ["cicd", "ecs", "patterns"], ["cicd", "ecs", "containers"], 35,
        read=[("ECR lifecycle policies", 15, ECR + "LifecyclePolicies.html"),
              ("ECS deployment circuit breaker", 10, ECS + "deployment-circuit-breaker.html")]),
    day("Mon 7 Dec · Security: KMS, secrets, STS, CloudFront and presigned URLs",
        [("AWS Security & Encryption", 89), ("Advanced Identity", 23), ("CloudFront", 49)],
        ["security", "iam-adv", "cloudfront"], ["security", "iam-adv", "presigned", "cloudfront"], 35,
        read=[("S3 presigned URLs: who signs, expiry, GET and PUT", 20, S3 + "using-presigned-url.html")]),
    day("Tue 8 Dec · NEW in C03: securing AI services (task 2.3)",
        quiz=["ai"], target=25,
        read=[("Amazon Bedrock Guardrails: policy types and how to use them", 25, BG + "guardrails.html"),
              ("Guardrails: the prompt attack filter", 10, BG + "guardrails-prompt-attack.html"),
              ("Bedrock and interface VPC endpoints (AWS PrivateLink)", 10, BG + "vpc-interface-endpoints.html"),
              ("Bedrock model invocation logging", 10, BG + "model-invocation-logging.html"),
              ("What is Amazon Bedrock AgentCore: the components", 15, AC + "what-is-bedrock-agentcore.html"),
              ("AgentCore Runtime sessions and isolation", 10, AC + "runtime-sessions.html"),
              ("Bedrock Agents: return of control", 10, BG + "agents-returncontrol.html")]),
    day("Wed 9 Dec · Monitoring and troubleshooting (domain 4 is 22%)",
        [("CloudWatch, X-Ray, CloudTrail", 108)],
        ["monitoring", "troubleshoot"], ["monitoring"], 40),
    day("Thu 10 Dec · Mock 1 (65 questions, 130 minutes)",
        theory=["exam"], tasks="Sit Mock 1 in one go, without pauses. Then go through every mistake (Progress tab) and note your two or three weakest topics for tomorrow.",
        act="exam", target=0, mock="m1"),
    day("Fri 11 Dec · Fix Mock 1 gaps, then EC2, load balancing, RDS (notes first, videos at 2x only where weak)",
        [("EC2 Fundamentals (optional, 2x)", 80), ("ELB + ASG (optional, 2x)", 96), ("RDS + Aurora + ElastiCache (optional, 2x)", 64)],
        ["ec2", "elb-asg", "rds"], ["ec2", "elb-asg", "rds"], 30),
    day("Sat 12 Dec · Mock 2 and weak topics",
        theory=["limits"], tasks="Sit Mock 2. Then Practice → Weak topics until the weakest topics are above 75%. Mock 3 and 4 are spare papers if you have energy.",
        act="exam", target=0, mock="m2"),
    day("Sun 13 Dec · Light review, rest. The exam is tomorrow",
        theory=["limits", "exam"], tasks="No new material. Due reviews, Key numbers, Exam tips, and the AI security and container questions you missed. Prepare your ID and sleep well.",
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
