# Inline hints: "term | short English meaning | коротко українською". Matching is whole-word.
# A term that contains a capital letter is matched case-sensitively; all-lowercase terms ignore case.
RAW = """
AZ | Availability Zone: one or more data centers in a Region, isolated from other AZs | зона доступності, окремий дата-центр у регіоні
Region | Geographic area with several AZs (eu-west-1) | регіон AWS, група зон
Multi-AZ | Copies in two or more AZs for failover | копії у кількох зонах
ENI | Elastic Network Interface: a virtual network card (private IP, security groups, MAC) | віртуальна мережева карта
ENA | Elastic Network Adapter: fast network driver for EC2 (up to 100 Gbps) | швидкий мережевий драйвер EC2
EFA | Elastic Fabric Adapter: network card for HPC and ML with very low latency | мережа для обчислень з мінімальною затримкою
SSRF | Server-Side Request Forgery: tricking a server into calling internal URLs (like metadata) | атака: змусити сервер звернутись до внутрішньої адреси
HPC | High-Performance Computing: big parallel calculations (science, simulations) | високопродуктивні обчислення
BYOL | Bring Your Own License: use a licence you already own | своя ліцензія
Nitro | AWS hardware and hypervisor platform behind modern EC2 instances | апаратна платформа сучасних EC2
AMI | Amazon Machine Image: template to launch an instance (OS + software) | образ для запуску інстансу
EBS | Elastic Block Store: network disk for EC2, lives in one AZ | мережевий диск для EC2
EFS | Elastic File System: shared network file system (NFS) | спільна файлова система
FSx | Managed file systems (Windows, Lustre, NetApp) | керовані файлові системи
IOPS | Input/output operations per second: disk speed measure | операцій вводу/виводу за секунду
IPv4 | Classic 32-bit IP address (192.168.1.1) | IP-адреса старого формату
IPv6 | Newer 128-bit IP address | IP-адреса нового формату
CIDR | Notation for an IP range, e.g. 10.0.0.0/16 | запис діапазону IP-адрес
VPC | Virtual Private Cloud: your private network in AWS | ваша приватна мережа в AWS
NACL | Network ACL: stateless subnet firewall with allow and deny rules | firewall для підмережі
NACLs | Network ACLs: stateless subnet firewalls | firewall для підмереж
SG | Security group: stateful firewall for instances | firewall для інстансу
SGs | Security groups | firewall-и для інстансів
IGW | Internet Gateway: VPC door to the Internet | вихід VPC в інтернет
NAT | Network Address Translation: lets private servers go out to the Internet | вихід у інтернет з приватної мережі
SNI | Server Name Indication: one IP serves many TLS certificates by host name | кілька сертифікатів на одній адресі
DNS | Domain Name System: turns names into IP addresses | перетворює імена на IP
CDN | Content Delivery Network: caches content close to users | кеш контенту ближче до користувачів
TLS | Transport Layer Security: encryption of data in transit (successor of SSL) | шифрування під час передачі
SSL | Older name of TLS | старе ім'я TLS
HTTPS | HTTP over TLS (encrypted) | захищений HTTP
CORS | Cross-Origin Resource Sharing: browser rule for calls between different sites | правила запитів між різними сайтами
WAF | Web Application Firewall: blocks SQL injection, XSS, bad bots | вебфаєрвол
DDoS | Distributed denial-of-service attack: flooding a service with traffic | атака перевантаженням
SQL injection | Attack that puts SQL code into an input field | атака через вставку SQL
XSS | Cross-site scripting: attacker script runs in a user's browser | атака скриптом у браузері користувача
IAM | Identity and Access Management | керування доступом
ARN | Amazon Resource Name: unique ID of a resource | унікальний ідентифікатор ресурсу
MFA | Multi-factor authentication: password plus a second proof | багатофакторна автентифікація
SSO | Single sign-on: one login for many apps | єдиний вхід
OIDC | OpenID Connect: login standard on top of OAuth 2.0 | стандарт входу
OAuth | Standard to give an app limited access without sharing the password | делегований доступ без пароля
SAML | XML-based enterprise SSO standard | корпоративний SSO
JWT | JSON Web Token: signed token with claims | підписаний токен
STS | Security Token Service: issues temporary credentials | тимчасові ключі
SCP | Service control policy (Organizations): maximum permissions for an account | обмеження прав акаунта
KMS | Key Management Service | сервіс керування ключами
HSM | Hardware Security Module: tamper-resistant key device | апаратний модуль ключів
CMK | Customer master key (now: KMS key) | головний ключ у KMS
SSE | Server-side encryption | шифрування на боці сервера
SSE-S3 | S3 encrypts with keys S3 manages | шифрування ключами S3
SSE-KMS | S3 encrypts with a KMS key you control and can audit | шифрування ключем KMS
SSE-C | S3 encrypts with a key you send on each request | шифрування вашим ключем
ACL | Access control list: older per-object permission list | старий список прав
WORM | Write once, read many: data cannot be changed or deleted | запис один раз, читання багато
PII | Personally identifiable information (names, emails, IDs) | персональні дані
API | Application Programming Interface: how programs talk | інтерфейс для програм
SDK | Software Development Kit: library to call AWS from code | бібліотека для виклику AWS
CLI | Command Line Interface | командний рядок
REST | Style of web API using HTTP methods and URLs | стиль веб-API
JSON | Text data format with key/value pairs | формат даних
YAML | Human-friendly data format (indentation) | формат конфігів
IaC | Infrastructure as Code | інфраструктура як код
CI/CD | Continuous integration / continuous delivery: automatic build, test, deploy | автоматичне збирання і розгортання
VM | Virtual machine | віртуальна машина
vCPU | Virtual CPU core | віртуальне ядро
GPU | Graphics processor, used for ML and graphics | графічний процесор
RAM | Memory used by running programs | оперативна пам'ять
TTL | Time to live: how long something stays (cache, record, item) | час життя
SLA | Service level agreement: promised availability | гарантований рівень сервісу
RPO | Recovery point objective: how much data loss is acceptable | допустима втрата даних
RTO | Recovery time objective: how long recovery may take | допустимий час відновлення
HA | High availability: keeps working when parts fail | висока доступність
DR | Disaster recovery | відновлення після аварії
ETL | Extract, transform, load data | витяг, перетворення, завантаження даних
SQL | Language for relational databases | мова запитів до реляційних БД
NoSQL | Databases without fixed tables (DynamoDB) | нереляційні бази
ACID | Atomicity, consistency, isolation, durability: reliable transactions | надійні транзакції
OLTP | Many small transactions (apps) | багато малих транзакцій
OLAP | Heavy analytical queries (reports) | аналітичні запити
RDS | Relational Database Service | керовані реляційні бази
VTL | Velocity Template Language used in API Gateway mapping | мова шаблонів API Gateway
ASL | Amazon States Language: JSON for Step Functions | мова опису Step Functions
DLQ | Dead-letter queue for failed messages | черга невдалих повідомлень
FIFO | First in, first out | перший прийшов, перший пішов
SQS | Simple Queue Service | черги повідомлень
SNS | Simple Notification Service | розсилка сповіщень
SES | Simple Email Service | відправка пошти
SAM | Serverless Application Model | спрощений CloudFormation
CDK | Cloud Development Kit | інфраструктура на мові програмування
ALB | Application Load Balancer (layer 7) | балансувальник HTTP
NLB | Network Load Balancer (layer 4) | балансувальник TCP
GWLB | Gateway Load Balancer for firewalls and appliances | балансувальник для фаєрволів
ASG | Auto Scaling group | група автомасштабування
ECS | Elastic Container Service | запуск контейнерів
ECR | Elastic Container Registry | реєстр образів
EKS | Elastic Kubernetes Service | керований Kubernetes
RCU | Read capacity unit (DynamoDB) | одиниця читання
WCU | Write capacity unit (DynamoDB) | одиниця запису
LSI | Local secondary index | локальний вторинний індекс
GSI | Global secondary index | глобальний вторинний індекс
DAX | DynamoDB Accelerator: in-memory cache | кеш для DynamoDB
KCL | Kinesis Client Library | бібліотека споживача Kinesis
KPL | Kinesis Producer Library | бібліотека виробника Kinesis
EMF | Embedded Metric Format: metrics inside log lines | метрики в логах
SDKs | Software development kits | бібліотеки
CRR | Cross-Region replication | реплікація між регіонами
SRR | Same-Region replication | реплікація в межах регіону
OAC | Origin Access Control: CloudFront reads a private S3 bucket | доступ CloudFront до приватного S3
OAI | Origin Access Identity: older version of OAC | старий варіант OAC
failover | Automatic switch to a standby when the main one fails | автоперемикання на резерв
throttling | Rejecting requests above a rate limit | обмеження частоти запитів
throttled | Rejected because of the rate limit | відхилено через ліміт
idempotent | Repeating it gives the same result as doing it once | повтор безпечний
idempotency | Safe to repeat | безпечність повтору
stateless | Keeps no data between requests | не зберігає стан
latency | Delay of a request | затримка
throughput | Amount of data or requests per second | пропускна здатність
burst | Short peak above normal rate | короткий сплеск
ephemeral | Temporary, lost on stop | тимчасовий
endpoint | Address where a service is reached | точка доступу
eventual consistency | Reads may be briefly out of date | дані можуть трохи відставати
eventually consistent | May return slightly old data | можливо трохи застарілі дані
strongly consistent | Always the latest data | завжди свіжі дані
sharding | Splitting data across partitions/shards | розбиття даних на частини
replication | Copying data to other places | копіювання даних
snapshot | Point-in-time copy of a disk or database | знімок у часі
immutable | Never changed after creation | незмінний
rollback | Return to the previous version | відкат
canary | Test with a small share of traffic first | спершу мала частка трафіку
blue/green | Two environments, switch traffic to the new one | два середовища, перемикання
orchestration | Central coordination of steps | центральне керування кроками
serverless | You run code without managing servers | без керування серверами
polling | Repeatedly asking for new data | періодичне опитування
payload | The data carried in a request or message | вміст запиту
jitter | Random delay added to retries | випадкова затримка
backoff | Waiting longer between retries | зростаюча пауза між повторами
fan-out | One message sent to many receivers | розсилка багатьом
tenant | One customer of a shared system | клієнт спільної системи
bootstrap | Initial setup when something starts | початкове налаштування
bootstrapping | Initial setup at start | початкове налаштування
provisioned | Reserved in advance (and paid) | зарезервовано заздалегідь
ingress | Incoming traffic | вхідний трафік
egress | Outgoing traffic | вихідний трафік
hot partition | One key gets too much traffic | перевантажений ключ
cold start | Delay while a new Lambda environment starts | затримка першого запуску
least privilege | Only the permissions that are really needed | мінімально потрібні права
confused deputy | Trick where a service is misused to act for an attacker | обман довіреного посередника
presigned | Signed URL giving temporary access | підписане тимчасове посилання
envelope encryption | Encrypt data with a data key, protect that key with KMS | шифрування ключа даних ключем KMS
data key | Key used to encrypt the data itself | ключ для шифрування даних
instance profile | Wrapper that attaches a role to an EC2 instance | спосіб дати роль EC2
user data | Script that runs at the first boot | скрипт першого запуску
dry run | Check permissions without performing the action | перевірка без виконання
marshalling | Converting data to a transfer format | перетворення даних у формат передачі
Hadoop | Big-data processing framework | фреймворк великих даних
Cassandra | Distributed NoSQL database | розподілена NoSQL база
Kafka | Streaming platform (Kinesis is the AWS counterpart) | платформа потоків
Kubernetes | Container orchestration system | оркестрація контейнерів
Docker | Container tool | інструмент контейнерів
container | Packaged app with its dependencies | запакований застосунок
microservice | Small independent service | малий незалежний сервіс
monolith | One big application | один великий застосунок
GraphQL | API where the client chooses the fields | API з вибором полів клієнтом
WebSocket | Two-way live connection | двостороннє живе з'єднання
gRPC | Fast binary API protocol | швидкий бінарний протокол
webhook | HTTP call sent when an event happens | виклик за подією
SaaS | Software as a service | програма як сервіс
PaaS | Platform as a service (Beanstalk) | платформа як сервіс
IaaS | Infrastructure as a service (EC2) | інфраструктура як сервіс
"""
