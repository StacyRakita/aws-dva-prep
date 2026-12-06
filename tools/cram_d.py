# Glossary and "if you see ... then think ..." triggers.
# GLOSSARY line format: "Term | meaning | коротко українською | topic"   (topic = quiz topic id, optional)

GLOSSARY_RAW = """
ARN | Amazon Resource Name: the unique ID of any AWS resource (arn:aws:s3:::bucket) | унікальний ідентифікатор ресурсу | iam
Principal | Who is making the request: user, role, service, account | хто робить запит | iam
Trust policy | Role policy that says who may assume the role | хто може «взяти» роль | iam
Permissions boundary | Maximum permissions an identity can ever get; never grants by itself | стеля прав | iam
SCP | Service Control Policy in Organizations: maximum permissions for an account | обмеження прав акаунта | iam
Least privilege | Give only the permissions that are needed | мінімально потрібні права | iam
Instance profile | Container that attaches an IAM role to an EC2 instance | спосіб дати роль EC2 | iam
Execution role | Role a Lambda function (or ECS agent) uses to do things | роль, під якою працює Lambda | lambda
Task role | Role the code inside an ECS task uses | роль для коду в контейнері | ecs
Task execution role | Role ECS uses to pull images, write logs, read secrets | роль самого ECS-агента | ecs
STS | Security Token Service: gives temporary credentials | тимчасові ключі | iam-adv
AssumeRole | STS call to get temporary credentials of a role | отримати права ролі | iam-adv
ExternalId | Extra value so a third party cannot trick you into giving it access (confused deputy) | захист від confused deputy | iam-adv
Federation | Use an outside identity (corporate, Google) to access AWS | вхід через зовнішнього провайдера | cognito
JWT | JSON Web Token: signed token with claims, used by Cognito and OIDC | підписаний токен | cognito
User pool | Cognito directory that signs users in and returns JWTs | каталог користувачів, автентифікація | cognito
Identity pool | Cognito service that swaps a token for temporary AWS credentials | обмін токена на ключі AWS | cognito
OIDC | OpenID Connect: login standard on top of OAuth 2.0 | стандарт входу | cognito
SAML | XML-based enterprise single sign-on standard | корпоративний SSO | iam-adv
KMS | Key Management Service: creates and uses encryption keys | керування ключами | security
CMK / KMS key | The key object in KMS (symmetric or asymmetric) | ключ у KMS | security
Envelope encryption | Encrypt data with a data key, encrypt the data key with a KMS key | шифрування даних ключем даних, а його — KMS | security
Data key | One-time key from GenerateDataKey used to encrypt data locally | ключ для шифрування даних | security
Key policy | Resource policy of a KMS key; always required | політика самого ключа | security
Grant | Temporary, specific permission on a KMS key for a service | тимчасовий дозвіл на ключ | security
Encryption context | Non-secret key/value bound to ciphertext; must match to decrypt; shows in CloudTrail | додаткові дані, прив'язані до шифрування | security
SSE-S3 / SSE-KMS / SSE-C | S3 server-side encryption with S3 keys / KMS keys / your own key | три види шифрування в S3 | s3
Secrets Manager | Stores secrets with automatic rotation | сховище секретів з ротацією | security
Parameter Store | Systems Manager store for config and secrets | сховище конфігів | security
SecureString | Parameter Store type encrypted with KMS | зашифрований параметр | security
ACM | Certificate Manager: free TLS certificates, auto renewal | сертифікати TLS | security
AppConfig | Feature flags and config with validation and gradual rollout | фіча-прапорці, поступове розгортання | patterns
Idempotent | Doing it twice has the same result as doing it once | повтор безпечний | patterns
Exponential backoff | Wait longer after each retry (1s, 2s, 4s...) | дедалі довші паузи між повторами | cli-sdk
Jitter | Random delay added to backoff so clients do not retry together | випадкова затримка | cli-sdk
Throttling | AWS rejects calls above the rate limit (429) | обмеження частоти запитів | troubleshoot
Event source mapping | Lambda poller that reads from SQS/Kinesis/DynamoDB Streams and invokes the function | Lambda сама читає чергу/потік | lambda
Cold start | Delay when Lambda creates a new execution environment | затримка першого запуску | lambda
Provisioned concurrency | Pre-warmed Lambda environments, no cold start | прогріті екземпляри | lambda
Reserved concurrency | Guaranteed and maximum concurrency for one function | гарантія і ліміт для функції | lambda
Alias | Named pointer to a Lambda version; can split traffic | іменований вказівник на версію | lambda
Version | Immutable snapshot of Lambda code and config | незмінна версія | lambda
Layer | Zip of shared libraries attached to Lambda | спільні бібліотеки | lambda
DLQ | Dead-letter queue: where failed messages go | черга для невдалих повідомлень | messaging
Destination | Where Lambda sends the result of an async invocation (success/failure) | куди Lambda надсилає результат | lambda
Visibility timeout | Time an SQS message is hidden while one consumer processes it | час, поки повідомлення приховане | messaging
Long polling | SQS receive that waits up to 20 s for messages | очікування повідомлень до 20 с | messaging
FIFO | First-in-first-out queue with ordering and deduplication | черга з порядком | messaging
MessageGroupId | FIFO ordering key: order kept within one group | група для порядку | messaging
Fan-out | One message delivered to many consumers (SNS to many SQS) | розсилка багатьом | messaging
Shard | Unit of Kinesis capacity and ordering | одиниця потоку Kinesis | messaging
Partition key | Value that decides the shard (Kinesis) or partition (DynamoDB) | ключ розподілу | dynamodb
Hot partition / hot shard | One key gets most traffic and is throttled | перевантажений ключ | dynamodb
Sort key | Second part of a DynamoDB primary key, orders items | ключ сортування | dynamodb
LSI | Local secondary index: same partition key, other sort key, created with the table | локальний індекс | dynamodb
GSI | Global secondary index: different keys, created any time, eventually consistent | глобальний індекс | dynamodb
RCU / WCU | Read / write capacity unit (4 KB read, 1 KB write per second) | одиниці читання/запису | dynamodb
Eventually consistent read | May return slightly old data, costs half | можливо трохи застарілі дані | dynamodb
Strongly consistent read | Returns latest data, costs full RCU | найсвіжіші дані | dynamodb
Conditional write | Write only if a condition holds (optimistic locking) | запис за умовою | dynamodb
TTL | Time to live: DynamoDB deletes expired items automatically | автовидалення за часом | dynamodb
DynamoDB Streams | Ordered log of item changes for 24 h | журнал змін | dynamodb
DAX | In-memory cache for DynamoDB, eventually consistent reads | кеш для DynamoDB | dynamodb
PartiQL | SQL-compatible query language for DynamoDB | SQL-подібна мова | dynamodb
Multi-AZ | Standby copy in another AZ for failover (HA) | відмовостійкість | rds
Read replica | Async copy to scale reads | репліка для читання | rds
RDS Proxy | Connection pooling for RDS/Aurora, good with Lambda | пул з'єднань | rds
Lazy loading | Cache pattern: fill cache on a miss | кешувати при промаху | rds
Write-through | Cache pattern: update cache whenever you write | оновлювати кеш при записі | rds
Multipart upload | Upload a big S3 object in parts in parallel | завантаження частинами | s3
Presigned URL | URL that grants temporary access with the signer's permissions | тимчасове посилання | presigned
Lifecycle rule | S3 rule that moves or deletes objects by age | правило життєвого циклу | s3
Replication (CRR/SRR) | Copy new S3 objects to another bucket (cross/same Region) | реплікація бакета | s3
Object Lock | WORM protection against delete/overwrite | захист від видалення | s3
CORS | Browser rule: which other origins may call this resource | міждоменні запити | s3
OAC / OAI | CloudFront identity to read a private S3 bucket (OAC is newer) | доступ CloudFront до приватного S3 | cloudfront
Edge location | CloudFront cache site close to users | вузол кешу біля користувача | cloudfront
Invalidation | Remove objects from CloudFront cache early | очистка кешу | cloudfront
Signed URL / cookie | CloudFront private content access (URL = one file, cookies = many) | доступ до приватного контенту | cloudfront
Lambda@Edge | Lambda running at CloudFront edge | Lambda на краю CDN | cloudfront
CloudFront Functions | Tiny JS functions at the edge for simple rewrites | легкі функції на краю | cloudfront
Alias record | Route 53 record pointing to an AWS resource, works at zone apex | запис Route 53 на ресурс AWS | r53
CNAME | DNS name pointing to another name; not allowed at apex | псевдонім імені | r53
Security group | Stateful instance-level firewall (allow rules) | firewall для інстансу | vpc
NACL | Stateless subnet-level firewall (allow and deny) | firewall для підмережі | vpc
NAT Gateway | Lets private subnets reach the Internet outbound | вихід у інтернет з приватної мережі | vpc
Internet Gateway | VPC door to the Internet | вихід VPC в інтернет | vpc
VPC endpoint | Private connection to AWS services (gateway for S3/DynamoDB, interface for others) | приватне з'єднання із сервісом | vpc
PrivateLink | Technology behind interface endpoints | технологія interface endpoint | vpc
Spot Instance | Spare capacity with big discount, can be interrupted | дешеві переривчасті інстанси | ec2
User data | Script run once at EC2 first boot | скрипт першого запуску | ec2
IMDSv2 | Token-based, safer EC2 metadata service | захищений доступ до метаданих | cli-sdk
ALB | Application Load Balancer, layer 7 | балансувальник L7 | elb-asg
NLB | Network Load Balancer, layer 4, static IP | балансувальник L4 | elb-asg
Target group | Set of targets an ALB/NLB routes to | група цілей | elb-asg
Sticky session | Keeps a user on the same target | «липка» сесія | elb-asg
Deregistration delay | Time to finish requests before a target is removed | час на завершення запитів | elb-asg
Target tracking | Auto Scaling policy that keeps a metric near a target value | підтримка метрики біля цілі | elb-asg
Launch template | Blueprint of an instance for Auto Scaling | шаблон інстансу | elb-asg
Lifecycle hook | Pause an ASG instance to run custom actions | пауза для дій при запуску/зупинці | elb-asg
Task definition | ECS blueprint of containers (image, CPU, memory, roles) | опис контейнерів ECS | ecs
Fargate | Run containers without managing servers | контейнери без серверів | ecs
ECR | Elastic Container Registry: private Docker images | реєстр образів | ecs
EKS | Managed Kubernetes | керований Kubernetes | ecs
IRSA | IAM roles for service accounts: pod-level AWS permissions in EKS | ролі для подів | ecs
.ebextensions | Folder of config files to customise Elastic Beanstalk | налаштування Beanstalk | beanstalk
Immutable deployment | EB deploys to a new set of instances, then swaps | розгортання на нових інстансах | beanstalk
Blue/green | Two environments; switch traffic to the new one | два середовища, перемикання | patterns
Canary | Send a small percentage of traffic to the new version first | спочатку мала частка трафіку | patterns
Linear | Shift traffic in equal steps over time | рівними кроками | patterns
In-place deployment | Update the existing instances | оновлення на місці | cicd
Change set | Preview of CloudFormation changes | попередній перегляд змін | cfn
Drift | Real resources differ from the template | розбіжність з шаблоном | cfn
StackSet | Deploy a stack to many accounts/Regions | стек у багатьох акаунтах | cfn
Nested stack | Stack inside a stack to reuse templates | вкладений стек | cfn
Custom resource | Lambda-backed logic inside a CloudFormation template | власний ресурс | cfn
DeletionPolicy | What happens to a resource when the stack is deleted (Retain/Snapshot/Delete) | що робити з ресурсом при видаленні | cfn
Fn::ImportValue | Read an exported output from another stack | імпорт значення зі стека | cfn
Transform | CloudFormation macro such as SAM that expands the template | розширення шаблону | sam
SAM | Serverless Application Model: shorthand CloudFormation for serverless | спрощений CloudFormation | sam
Construct | CDK building block (L1, L2, L3) | будівельний блок CDK | cdk
Bootstrap | One-time `cdk bootstrap` setup of an account/Region | початкове налаштування CDK | cdk
Synth | `cdk synth` makes the CloudFormation template | генерація шаблону | cdk
buildspec | CodeBuild instructions file | інструкції для CodeBuild | cicd
appspec | CodeDeploy deployment instructions file | інструкції для CodeDeploy | cicd
CodeArtifact | Private package repository | сховище пакетів | cicd
Artifact | Output passed between pipeline stages (zip, image) | результат етапу | cicd
Metric | A time-ordered set of data points in CloudWatch | метрика | monitoring
Namespace / dimension | CloudWatch grouping of metrics / name-value that identifies one | простір імен / вимір | monitoring
Alarm | CloudWatch watcher that triggers actions | сигналізація | monitoring
Metric filter | Turns log text patterns into metrics | метрика з логів | monitoring
Subscription filter | Streams logs to Kinesis/Firehose/Lambda | потік логів далі | monitoring
Logs Insights | CloudWatch query tool for logs | запити до логів | monitoring
EMF | Embedded Metric Format: metrics inside JSON logs | метрики в JSON-логах | monitoring
Trace / segment | X-Ray record of a request / one service's part of it | трасування запиту | monitoring
Annotation | X-Ray indexed key/value you can filter on | індексована мітка X-Ray | monitoring
Service map | X-Ray graph of services and latency | карта сервісів | monitoring
CloudTrail | Audit log of API calls | журнал аудиту API | monitoring
Data events | CloudTrail logs of S3 objects/Lambda invokes, off by default | події даних, вимкнені за замовч. | monitoring
EventBridge | Event bus with rules, schedules, targets | шина подій | messaging
AWS Config | Records resource configuration and checks compliance | історія конфігурацій | monitoring
Step Functions | Serverless workflow service | оркестрація процесів | stepfunctions
State machine | The workflow definition in Step Functions | опис процесу | stepfunctions
Callback / task token | Pause a workflow until an external system answers | пауза до відповіді ззовні | stepfunctions
GraphQL / AppSync | Query API where client picks fields / AWS managed GraphQL | GraphQL-API | stepfunctions
Foundation model | Large pre-trained AI model offered through Bedrock | базова AI-модель | ai
Bedrock | Managed API for foundation models | керований доступ до AI-моделей | ai
Converse API | Unified Bedrock API for chat across models | єдиний API для чату | ai
Guardrails | Bedrock filters for content, PII, topics, prompt attacks | фільтри безпеки AI | ai
Prompt injection | Input text that hijacks the model's instructions | підміна інструкцій у запиті | ai
RAG | Retrieval-Augmented Generation: add your documents to the prompt | відповіді з вашими даними | ai
Knowledge Base | Bedrock managed RAG over your data and a vector store | керований RAG | ai
Embedding | Vector of numbers representing meaning of text | числове представлення смислу | aidev
Vector store | Database for embeddings and similarity search | сховище векторів | ai
Agent | AI that plans steps and calls tools | AI, що викликає інструменти | ai
Action group | Bedrock Agent tools defined by Lambda and an API schema | набір інструментів агента | ai
AgentCore | AWS runtime services for agents: identity, memory, gateway, observability | сервіси для запуску агентів | ai
MCP | Model Context Protocol: standard for AI to use tools | протокол для інструментів AI | aidev
Kiro | AWS agentic IDE with specs, steering and hooks | агентна IDE | aidev
Steering | Kiro files with persistent project rules/context | постійні правила проєкту | aidev
Spec-driven development | Write requirements, design and tasks first; AI implements | розробка від специфікації | aidev
Amazon Q Developer | AI coding assistant in IDE/CLI | AI-помічник для коду | aidev
Temperature | Model setting: higher = more random | випадковість відповіді | aidev
Token | Piece of text the model counts; limits context | одиниця тексту для моделі | aidev
Hallucination | Confident but wrong model output | вигадана відповідь | ai
Pagination | Getting results in pages with a token/marker | отримання по сторінках | cli-sdk
JMESPath | Query language used by `--query` in the CLI | мова запитів CLI | cli-sdk
Idempotency key | Value that makes a retried request safe | ключ безпечного повтору | patterns
"""

# Triggers: ("if the question says", "think", "why / trap")
TRIGGERS = [
    ("Credentials in code / on the instance", "IAM role (instance profile, execution role, task role)", "Never access keys"),
    ("Temporary access to a private S3 object, no public bucket", "Presigned URL", "Creator's permissions, expires"),
    ("Many private files on CloudFront", "Signed cookies", "One file = signed URL"),
    ("Users sign in to the app", "Cognito user pool", "Gives JWT, not AWS keys"),
    ("User needs temporary AWS credentials (upload to S3)", "Cognito identity pool", "Authorization to AWS"),
    ("Encrypt data larger than 4 KB with KMS", "Envelope encryption: GenerateDataKey", "Encrypt API is 4 KB"),
    ("Rotate a database password automatically", "Secrets Manager", "Parameter Store has no native rotation"),
    ("Cheapest way to store config and a few secrets", "Parameter Store (SecureString)", ""),
    ("Gradually roll out a config change / feature flag", "AppConfig", ""),
    ("Cross-account access", "Role in target account + sts:AssumeRole", "Both sides allow"),
    ("Third party accesses your account", "Role with ExternalId", "Confused deputy"),
    ("Lambda needs to reach RDS safely at scale", "RDS Proxy (+ VPC config)", "Connection storms"),
    ("Lambda cold start hurts latency", "Provisioned concurrency (or SnapStart)", "Reserved is a limit, not warm"),
    ("Limit one function so it cannot starve the rest / protect DB", "Reserved concurrency", ""),
    ("Shift 10% of Lambda traffic to a new version", "Alias with weights / CodeDeploy canary", ""),
    ("Process 15+ minutes of work", "Step Functions / ECS Fargate / split the job", "Lambda max 15 min"),
    ("Order matters, no duplicates", "SQS FIFO", "MessageGroupId, dedup 5 min"),
    ("Same message to many consumers", "SNS + SQS fan-out", ""),
    ("Messages processed twice", "Visibility timeout too short; make idempotent", "Standard SQS is at-least-once"),
    ("Failed messages keep coming back", "DLQ + maxReceiveCount", ""),
    ("Replay old stream records, multiple consumers", "Kinesis Data Streams", "SQS cannot replay"),
    ("Load streaming data to S3 without code", "Kinesis Data Firehose", ""),
    ("Route events by rule or schedule a job", "EventBridge", ""),
    ("Long workflow with retries, approval, branches", "Step Functions (Standard)", "Callback = waitForTaskToken"),
    ("High-volume short workflow (IoT events)", "Step Functions Express", ""),
    ("Microsecond reads from DynamoDB", "DAX", "Eventually consistent only"),
    ("Query on a different key, added later", "GSI", "LSI only at creation"),
    ("Strongly consistent read on a secondary index", "LSI", "GSI is eventual only"),
    ("Prevent overwriting changes (two writers)", "Conditional write / version attribute", "Optimistic locking"),
    ("Increment a counter safely", "UpdateItem atomic counter (ADD)", ""),
    ("All-or-nothing across items", "TransactWriteItems", "2x capacity"),
    ("DynamoDB ProvisionedThroughputExceeded", "Backoff, better key, capacity / on-demand, DAX", "Hot partition"),
    ("Expire items automatically", "DynamoDB TTL", "Not instant"),
    ("React to table changes", "DynamoDB Streams + Lambda", "24 h"),
    ("Scale reads on RDS", "Read replica", "Multi-AZ is HA, not scale"),
    ("Survive an AZ failure on RDS", "Multi-AZ", ""),
    ("Cache with persistence and replication", "ElastiCache Redis", "Memcached = simple"),
    ("Always-fresh cache vs only requested data", "Write-through vs lazy loading", ""),
    ("API timeout over 29 seconds", "Async pattern (SQS / Step Functions), not API Gateway", "29 s hard limit"),
    ("API Gateway returns 502 with Lambda", "Malformed proxy response", "statusCode, string body"),
    ("Limit calls per customer", "Usage plan + API key", "Not authentication"),
    ("Custom auth logic / third-party token", "Lambda authorizer", ""),
    ("Cheap, simple REST proxy with JWT", "API Gateway HTTP API", "Fewer features"),
    ("Real-time two-way communication", "API Gateway WebSocket / AppSync subscriptions", ""),
    ("Fixed IP addresses for load balancer", "NLB (Elastic IP) / Global Accelerator", "ALB has none"),
    ("Route by URL path to different services", "ALB listener rules", ""),
    ("Private subnet instance needs Internet", "NAT Gateway in public subnet", ""),
    ("Private access to S3 / DynamoDB at no cost", "Gateway endpoint", ""),
    ("Private access to other AWS services", "Interface endpoint (PrivateLink)", ""),
    ("Zero downtime, instant rollback", "Blue/green", "Double cost"),
    ("Beanstalk safest deployment", "Immutable (or traffic splitting)", ""),
    ("Preview infrastructure changes", "CloudFormation change set / cdk diff", ""),
    ("Reuse values across stacks", "Export + Fn::ImportValue", ""),
    ("Keep a database when the stack is deleted", "DeletionPolicy Retain / Snapshot", ""),
    ("Run SAM function locally", "sam local invoke / start-api", "Needs Docker"),
    ("Deploy CDK first time in an account/Region", "cdk bootstrap", ""),
    ("Build and test automatically", "CodeBuild + buildspec.yml", ""),
    ("Deploy to EC2 with hooks and rollback", "CodeDeploy + appspec.yml", "Agent needed"),
    ("Manual approval before production", "CodePipeline approval action", ""),
    ("Container cannot pull image / write logs", "Task execution role", "Task role is for app code"),
    ("Container app calls S3", "Task role", ""),
    ("No servers for containers", "ECS on Fargate", ""),
    ("Memory metric for EC2", "CloudWatch agent", "Not default"),
    ("Find the slow microservice", "X-Ray (service map)", ""),
    ("Who made this API call", "CloudTrail", "Data events off by default"),
    ("Metrics from application logs", "Metric filter or EMF", ""),
    ("Query and search logs", "CloudWatch Logs Insights", ""),
    ("Filter traces by customer id", "X-Ray annotation", "Metadata is not searchable"),
    ("Private access to Bedrock from a VPC", "Interface VPC endpoint (PrivateLink)", ""),
    ("Block harmful or PII content in LLM input/output", "Bedrock Guardrails", ""),
    ("Answer from company documents, no retraining", "RAG / Knowledge Bases", ""),
    ("Agent could be tricked into doing harmful actions", "Least-privilege tool roles, input validation, human approval", "Prompt injection"),
    ("Audit prompts and responses", "Enable model invocation logging", "Off by default"),
    ("Spec-driven AI IDE with steering files", "Kiro", ""),
    ("AI assistant to upgrade Java version / write tests", "Amazon Q Developer", ""),
    ("Least operational overhead", "Managed / serverless service", ""),
]
