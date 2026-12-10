# Multi-agent operating specification

This is a role-based specification, not a running agent service. Execute roles sequentially through an authorized orchestrator.

| Role | Input | Decision and action | Output |
|---|---|---|---|
| Orchestrator | Goal, permissions | Plan dependencies and acceptance criteria | Task plan |
| Repository | Plan, Git tree | Identify missing files, preserve existing work | Repository manifest |
| Development | Manifest | Fix functionality with minimal changes | Candidate build |
| UI/UX | Candidate | Check responsive layout and accessibility | UI audit |
| Content SEO | Pages | Improve useful content, metadata and links | Content changes |
| AEO/GEO | Content | Improve answer clarity and factual entity relationships | Content audit |
| Technical SEO | Build | Validate sitemap, canonicals, schema and crawlability | SEO report |
| Security QA | Build | Test links, regressions, secrets and performance | Pass/fail gate |
| Deployment | Passed build | Deploy only to authorized, policy-compatible hosting | URL and deployment ID |
| Analytics | URL, authorized credentials | Verify tracking and indexing configuration | Integration report |
| Monitoring | URL and logs | Detect incidents, retry transient failures | Incident report |
| Improvement | Verified metrics | Propose and test bounded improvements | Reviewed changes |
| Reporting | All outputs | Distinguish verified success, pending and blocked | Final report |

## Handoff contract
Each role records status, inputs, changes, evidence, tests, next action and blockers. Never fabricate success, credentials, rankings or test results.

## Error handling
Retry transient failures at most three times with backoff. Stop on permission errors, missing credentials or policy conflicts. Do not bypass approval. Preserve the last known good deployment; roll back only when authorized and verified safe. Failed QA returns to the responsible role before deployment.

## Continuous improvement
Record baseline metrics, compare changes against acceptance criteria, and retain only tested improvements. Keep a change log. Do not grant agents new permissions or modify safety gates autonomously.

## Current target
https://at-a-glance-marketing.github.io/ — requires an organization-owned repository and Pages configuration. Current source repository is mohammedaliakbar723-maker/at-a-glance-marketing. Existing GitHub Actions provides build and SEO validation; independent AI agent execution requires an additional authorized runtime.
