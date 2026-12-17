<img src="assets/banner.svg" alt="Alejandro Cavallo, site reliability, platform and cloud engineer, 22 years in production" width="100%"/>

# Alejandro Cavallo

**Platform and site reliability engineer. I keep payment systems, and the teams behind them, out of trouble.**

22 years in production infrastructure, including two payments companies and a cloud practice of my own. I work on the parts that wake people up: reliability, cloud architecture, Terraform and delivery pipelines. I still write code when the job calls for it, and documentation because future me has to operate what present me ships.

**Now:** co-founder at [StoneIT Cloud](https://stoneitcloud.com), and building Linia, an AI customer-service agent for regulated verticals (fintech, healthcare, travel).

[LinkedIn](https://www.linkedin.com/in/alejandrocavallo/) · [GitHub](https://github.com/alecavallo) · [StoneIT Cloud](https://stoneitcloud.com)

## What I do

### Reliability engineering

Systems fail, and the design should assume it. I've built multi-region, active-active setups, graceful shutdown for clustered services, WAF and DDoS protections, and runbooks that hold up under pressure. At Venmo I kept QA and production clusters deployable and auditable. At Form3 I owned the Terraform Enterprise cluster the rest of the company used to provision infrastructure.

### Cloud and platform architecture

Cloud and platform engineering work is mostly AWS: Lambda, SQS, S3, CloudWatch, CloudFront, EC2, plus DigitalOcean and Rackspace when the workload or the budget fits better. I've migrated a production Rails app off Engine Yard, rebuilt a legacy PHP application in React and Node and cut its load time from about 12 seconds to 1 second, and led a client through PCI DSS certification using Vault to keep payment data locked down.

### Infrastructure as code and delivery

Terraform, OpenTofu, Packer, Vault, Kubernetes, Helm, Docker and GitHub Actions. I build pipelines that lint, analyse and enforce conventions on every pull request, and I've written Go features into platform tooling when configuration alone wasn't enough. Deployment time and error rates dropped roughly 40% after one of those rebuilds.

### Security and compliance

Security is cheaper to design in than to bolt on. I've split databases so cardholder data stays inside PCI scope, evaluated egress filtering tools, written documents auditors could follow, and helped teams adopt secure coding practices without turning every merge into a negotiation.

## Experience

**Co-founder, StoneIT Cloud** · 2024 to now

Cloud, DevOps and platform work for small companies and startups. I run delivery, mentor engineers and keep the technical bar high. Consulting and project engagements go through the company.

**Senior Platform Engineer, Form3** · 2022 to 2024 · London

Owned the Terraform Enterprise cluster, wrote the Go feature that lets nodes drain gracefully during scale-in and updates, built the CI pipeline for static analysis and secure coding checks, and hardened the cluster with WAF, DDoS protection and a CDN.

**Site Reliability Engineer, Venmo** · 2020 to 2022 · San Jose

Worked on resiliency and security across QA and production, helped engineers debug and deploy safely, reduced deployment complexity across environments, and produced the audit documentation external auditors asked for.

**Independent developer and systems administrator** · 2008 to 2020

Twelve years of freelance work for US and Argentine clients: PHP and CakePHP backends, release automation with Makefiles and rollback checkpoints, database splits for PCI DSS, performance work, and infrastructure across AWS, DigitalOcean, Rackspace and SoftLayer.

**Earlier** · 2004 to 2008

Started at UTN labs and network operations, then developer and support roles. Networking, IDS, firewalls and penetration testing from the start.

## Open source and side builds

- [`gemini-code-review-action`](https://github.com/Stone-IT-Cloud/gemini-code-review-action): AI code review GitHub Action that works with Gemini, OpenAI, Anthropic and DeepSeek models, splits large diffs and reads existing PR discussion before posting one review.
- [`tofuops`](https://github.com/Stone-IT-Cloud/tofuops): single Go binary that provisions, verifies and runs an OpenTofu S3 state backend on AWS.
- [`ai-security-analyzer`](https://github.com/alecavallo/ai-security-analyzer): generates security documentation for a project with an LLM pass.
- Glucose device tooling: decoders and reporting helpers for Medtronic and Contour monitors, built with the open-source diabetes community.

## Toolbox

- **Cloud:** AWS (Lambda, SQS, S3, CloudWatch, CloudFront, EC2), DigitalOcean, Rackspace, SoftLayer
- **IaC and delivery:** Terraform, OpenTofu, Packer, Vault, Kubernetes, Helm, Docker, GitHub Actions
- **Languages:** Go, Python, TypeScript, JavaScript, PHP (CakePHP), Ruby, SQL, Bash
- **Frontend when needed:** React, Node.js
- **AI:** LLM integrations (Gemini, OpenAI, Anthropic, DeepSeek, OpenRouter), agent workflows
- **Security and observability:** CloudWatch, WAF, DDoS protection, IDS, static analysis, PCI DSS
- **Spoken languages:** Spanish (native), English (full professional)

## How I work

- Boring beats clever. I pick the tool the next engineer can understand at 3am.
- Automate a task the second time you do it by hand.
- Docs are part of the delivery. If the runbook is wrong, the system is wrong.
- Security and observability belong in design review, not in the postmortem.

## Education and certifications

Systems engineering at Universidad Tecnológica Nacional (UTN). Certified in Terraform (HashiCorp), Kubernetes, Helm and Go.

## Let's talk

I'm open to senior platform, site reliability and cloud architecture roles. Remote from Santa Fe, Argentina (UTC-3), with plenty of overlap for US and European teams. I've worked with colleagues across the US, the UK and Latin America.

Advisory and project work runs through [StoneIT Cloud](https://stoneitcloud.com). For roles, [LinkedIn](https://www.linkedin.com/in/alejandrocavallo/) is the fastest route.
