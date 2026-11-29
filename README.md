# data-platform

E-commerce Data Platform (ECDP) — an enterprise-style, end-to-end data engineering project.

**Azure SQL** (batch) + **Confluent Kafka** (streaming) → **Azure Databricks** (Unity Catalog, Bronze / Silver / Gold) → **Power BI**, built with **Terraform** and **GitHub Actions** across DEV / TEST / PROD.

> Learning project. Uses **fake data only** (Python Faker). No real personal data, no secrets in this repository.

## Architecture (high level)

```
Azure SQL DB ──(JDBC / Lakeflow Connect)──┐
                                          ├─► Databricks Workflows ─► ADLS Gen2 Bronze → Silver → Gold ─► Power BI
Confluent Kafka ──(Structured Streaming)──┘        ▲
                                                   └── secrets from Key Vault-backed secret scope
```

| Area | Choice |
|---|---|
| Cloud / region | Azure, Central US |
| Processing & orchestration | Azure Databricks + Workflows (no ADF) |
| Governance | Unity Catalog (external locations, storage credentials) |
| Streaming | Confluent Cloud (Kafka) |
| Infrastructure as Code | Terraform |
| CI/CD | GitHub Actions (OIDC to Azure) |
| Work management | Jira — space `ECDP` |

## Repository layout

| Folder | Contents |
|---|---|
| `infra/` | Terraform (resource groups, storage, Key Vault, Databricks, SQL) |
| `databricks/` | Databricks Asset Bundle: jobs, pipelines, Python modules |
| `powerbi/` | Power BI project files (PBIP) |
| `tests/` | Unit tests (pytest) and data quality tests |
| `docs/` | Setup guides, backlog, ADRs (`docs/adr/`) |

## Ways of working

- Every change starts from a Jira ticket (`ECDP-<id>`).
- Branch: `feature/ECDP-<id>-<short-name>` or `bugfix/ECDP-<id>-<short-name>`.
- Commit message: `ECDP-<id>: <what changed>`.
- No direct pushes to `main` — pull request with 1 approval required (ruleset `protect-main`).
- Workflow: To Do → In Progress → Review (PR open) → Done (PR merged).

## Team

| Role | GitHub |
|---|---|
| Lead Engineer | @asifmahaldar56 |
| Data Engineer | _tbd_ |
