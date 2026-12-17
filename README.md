<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="Alejandro Cavallo, site reliability, platform and cloud engineer, 22 years in production" width="100%">
</picture>

# Alejandro Cavallo

**Platform and site reliability engineer. I keep payment systems, and the teams behind them, out of trouble.**

22 years in production infrastructure, including two payments companies and a cloud practice of my own. I work on the parts that wake people up: reliability, cloud architecture, Terraform and delivery pipelines. I still write code when the job calls for it, and documentation because future me has to operate what present me ships.

**Now:** co-founder at [StoneIT Cloud](https://stoneitcloud.com), and building Linia, an AI customer-service agent for regulated verticals (fintech, healthcare, travel).

<p align="center">
  <a href="https://www.linkedin.com/in/alejandrocavallo/"><img src="https://img.shields.io/badge/LinkedIn-Alejandro%20Cavallo-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn: Alejandro Cavallo"></a>
  <a href="https://github.com/alecavallo"><img src="https://img.shields.io/badge/GitHub-alecavallo-0A0E14?style=flat-square&logo=github&logoColor=white" alt="GitHub: alecavallo"></a>
  <a href="https://stoneitcloud.com"><img src="https://img.shields.io/badge/StoneIT%20Cloud-stoneitcloud.com-0F766E?style=flat-square" alt="StoneIT Cloud"></a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/proof-dark.svg">
    <img src="assets/proof-light.svg" alt="22 years in production, Venmo and Form3 payments platforms, legacy app load time cut from 12 seconds to 1 second, roughly 40 percent less deploy time and errors" width="100%">
  </picture>
</p>

## What I do

| Focus | In practice |
| --- | --- |
| **Reliability engineering** | Designing for failure: multi-region active-active setups, graceful shutdown for clustered services, WAF and DDoS protections, runbooks that hold up under pressure. At Venmo I kept QA and production clusters deployable and auditable. At Form3 I owned the Terraform Enterprise cluster the rest of the company provisioned with. |
| **Cloud and platform architecture** | Mostly AWS: Lambda, SQS, S3, CloudWatch, CloudFront, EC2, plus DigitalOcean and Rackspace when the workload or the budget fits better. Migrated a production Rails app off Engine Yard, rebuilt a legacy PHP app in React and Node, cut its load time from about 12 seconds to 1 second, and led a client through PCI DSS certification using Vault. |
| **Infrastructure as code and delivery** | Terraform, OpenTofu, Packer, Vault, Kubernetes, Helm, Docker and GitHub Actions. I build pipelines that lint, analyse and enforce conventions on every pull request, and I've written Go features into platform tooling when configuration alone wasn't enough. |
| **Security and compliance** | Security is cheaper to design in than to bolt on. I've split databases so cardholder data stays inside PCI scope, evaluated egress filtering tools, written documents auditors could follow, and helped teams adopt secure coding practices without turning every merge into a negotiation. |

## Where I've worked

| Years | Role | Company |
| --- | --- | --- |
| 2024 to now | Co-founder | [StoneIT Cloud](https://stoneitcloud.com), Argentina |
| 2022 to 2024 | Senior Platform Engineer | Form3, London |
| 2020 to 2022 | Site Reliability Engineer | Venmo, San Jose |
| 2008 to 2020 | Independent developer and systems administrator | Freelance, US and Argentina |
| 2004 to 2008 | Network operations, developer, support | UTN labs, Centro Privado de Computos, i2T |

## Selected work

- **Form3:** Go feature for graceful node shutdown during cluster scale-in and updates, cutting cost without dropping user requests. CI pipeline for static analysis, conventions and security checks. WAF, DDoS protection, CDN and custom error pages for incident response.
- **Venmo:** resiliency and security work across QA and production, cross-environment deployment simplification, and audit documentation external auditors accepted.
- **StoneIT Cloud:** delivery for small companies, including one through PCI DSS certification and a legacy rebuild that cut deploy time and errors by roughly 40%.
- **Open source:** [`gemini-code-review-action`](https://github.com/Stone-IT-Cloud/gemini-code-review-action) (AI review across Gemini, OpenAI, Anthropic and DeepSeek), [`tofuops`](https://github.com/Stone-IT-Cloud/tofuops) (OpenTofu S3 state backend in one Go binary), [`ai-security-analyzer`](https://github.com/alecavallo/ai-security-analyzer), and glucose monitor decoders built with the open-source diabetes community.

## Toolbox

**Cloud and platform**

![AWS](https://img.shields.io/badge/AWS-232F3E?style=flat-square&logo=amazonwebservices&logoColor=white)
![Terraform](https://img.shields.io/badge/Terraform-7B42BC?style=flat-square&logo=terraform&logoColor=white)
![OpenTofu](https://img.shields.io/badge/OpenTofu-FFDA18?style=flat-square&logo=opentofu&logoColor=black)
![Packer](https://img.shields.io/badge/Packer-02A8EF?style=flat-square&logo=packer&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white)
![Helm](https://img.shields.io/badge/Helm-0F1689?style=flat-square&logo=helm&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Vault](https://img.shields.io/badge/Vault-FFEC6E?style=flat-square&logo=vault&logoColor=black)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black)

**Languages and frameworks**

![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-339933?style=flat-square&logo=nodedotjs&logoColor=white)
![React](https://img.shields.io/badge/React-61DAFB?style=flat-square&logo=react&logoColor=black)
![PHP](https://img.shields.io/badge/PHP-777BB4?style=flat-square&logo=php&logoColor=white)
![Ruby](https://img.shields.io/badge/Ruby-CC342D?style=flat-square&logo=ruby&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white)

**Also:** LLM integrations (Gemini, OpenAI, Anthropic, DeepSeek, OpenRouter), agent workflows, CloudWatch, WAF, IDS, static analysis. Spoken languages: Spanish (native), English (full professional).

## How I work

- Boring beats clever. I pick the tool the next engineer can understand at 3am.
- Automate a task the second time you do it by hand.
- Docs are part of the delivery. If the runbook is wrong, the system is wrong.
- Security and observability belong in design review, not in the postmortem.

> "Alejandro displayed a deep understanding of the tasks at hand and effectively guided the project to completion, ensuring that we met all deadlines." — Martin Tamashiro, LinkedIn recommendation

**Education and certifications:** Systems engineering, Universidad Tecnológica Nacional (UTN). Certified in Terraform (HashiCorp), Kubernetes, Helm and Go.

## Let's talk

I'm open to senior platform, site reliability and cloud architecture roles. Remote from Santa Fe, Argentina (UTC-3), with plenty of overlap for US and European teams. I've worked with colleagues across the US, the UK and Latin America.

Advisory and project work runs through [StoneIT Cloud](https://stoneitcloud.com). For roles, [LinkedIn](https://www.linkedin.com/in/alejandrocavallo/) is the fastest route.
