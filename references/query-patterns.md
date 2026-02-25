# Security Lake Query Patterns (AWS source v2, OCSF 1.1.0)

## Table of Contents

- [Table Naming Pattern](#table-naming-pattern)
- [Always-Apply Query Skeleton](#always-apply-query-skeleton)
- [First-Query Success Pattern (Preview Then Build)](#first-query-success-pattern-preview-then-build)
- [Time and Retention Rules](#time-and-retention-rules)
- [IOC and Observable Pivots](#ioc-and-observable-pivots)
- [Source-Specific Patterns](#source-specific-patterns)
  - [CloudTrail (`cloud_trail_mgmt_2_0`)](#cloudtrail-cloud_trail_mgmt_2_0)
  - [EKS Audit (`eks_audit_2_0`)](#eks-audit-eks_audit_2_0)
  - [Route53 (`route53_2_0`)](#route53-route53_2_0)
  - [Security Hub (`sh_findings_2_0`)](#security-hub-sh_findings_2_0)
  - [VPC Flow (`vpc_flow_2_0`)](#vpc-flow-vpc_flow_2_0)
  - [WAF (`waf_2_0`)](#waf-waf_2_0)
- [Query Safety Checks](#query-safety-checks)
- [Speed-Up Checklist](#speed-up-checklist)
- [Query Authoring Style](#query-authoring-style)

## Table Naming Pattern

Use this fully qualified format:

`"amazon_security_lake_glue_db_<region>"."amazon_security_lake_table_<region>_<source_table>"`

Common source tables:

- `cloud_trail_mgmt_2_0`
- `lambda_execution_2_0`
- `s3_data_2_0`
- `route53_2_0`
- `sh_findings_2_0`
- `vpc_flow_2_0`
- `eks_audit_2_0`
- `waf_2_0`

## Always-Apply Query Skeleton

```sql
SELECT <columns>
FROM "amazon_security_lake_glue_db_<region>"."amazon_security_lake_table_<region>_<source_table>"
WHERE time_dt BETWEEN CURRENT_TIMESTAMP - INTERVAL '<days>' DAY AND CURRENT_TIMESTAMP
  AND region = '<region>'
  -- AND accountid = '<accountid>'
  AND <hunt_predicate>
ORDER BY time_dt DESC
LIMIT 25;
```

## First-Query Success Pattern (Preview Then Build)

Before writing complex SQL, preview nested objects in the target table:

```sql
SELECT
  time_dt,
  region,
  accountid,
  api,
  resources,
  observables
FROM "amazon_security_lake_glue_db_<region>"."amazon_security_lake_table_<region>_<source_table>"
WHERE time_dt >= CURRENT_TIMESTAMP - INTERVAL '1' DAY
  AND region = '<region>'
LIMIT 5;
```

Then construct the final query using only confirmed field paths.

## Time and Retention Rules

- Prefer `time_dt` filters for partition pushdown.
- Prefer `region` filters for partition pushdown when region is known.
- Prefer `accountid` filters for partition pushdown when account scope is known.
- Keep a bounded time window unless user asks otherwise.
- For retention-sensitive environments, prefer windows inside expected retention.
- If the user asks for legacy v1 source tables, map to `eventDay` examples only when necessary.

## IOC and Observable Pivots

Use direct fields first:

- IP: `src_endpoint.ip`, `dst_endpoint.ip`
- User / principal: `actor.user.uid`, `actor.user.name`, `actor.user.credential_uid`
- API dimension: `api.service.name`, `api.operation`

Use observable pivots for cross-source correlation:

```sql
SELECT time_dt, observable.name, observable.value
FROM "amazon_security_lake_glue_db_<region>"."amazon_security_lake_table_<region>_<source_table>",
UNNEST(observables) AS t(observable)
WHERE time_dt BETWEEN CURRENT_TIMESTAMP - INTERVAL '7' DAY AND CURRENT_TIMESTAMP
  AND observable.name = '<observable_name>'
  AND observable.value = '<observable_value>'
LIMIT 25;
```

## Source-Specific Patterns

### CloudTrail (`cloud_trail_mgmt_2_0`)

- Unauthorized operations:
  - Filter `api.response.error` in access-denied family.
- IAM activity:
  - Filter `api.service.name = 'iam.amazonaws.com'`.
- Source IP activity:
  - Filter `src_endpoint.ip = '<ip>'`.

### EKS Audit (`eks_audit_2_0`)

- URL-focused activity:
  - Filter `http_request.url.path` + `activity_name`.
- Resource-focused activity:
  - `UNNEST(resources)` then filter `resource.name`.

### Route53 (`route53_2_0`)

- Failed DNS resolutions:
  - `cardinality(answers) = 0`.
- Domain-focused query:
  - `query.hostname LIKE '<domain_pattern>'`.
- Specific answer IP:
  - `UNNEST(answers)` and filter `answer.rdata`.

### Security Hub (`sh_findings_2_0`)

- Severity triage:
  - `severity_id >= 3` for medium+.
- Status triage:
  - Filter `status`.
- Type pivots:
  - `CROSS JOIN UNNEST(finding_info.types)`.
- Vulnerability pivots:
  - `any_match(vulnerabilities, ...)` or `UNNEST(vulnerabilities)`.

### VPC Flow (`vpc_flow_2_0`)

- Directional traffic:
  - `connection_info.direction IN ('Inbound','Outbound')`.
- Denied traffic:
  - Filter `action = 'Denied'`.
- Port-focused investigations:
  - Filter on `src_endpoint.port` / `dst_endpoint.port`.

### WAF (`waf_2_0`)

- Method/path analysis:
  - Filter `activity_name`, `http_request.url.path`.
- Rule-based detections:
  - Filter `firewall_rule.type`, `firewall_rule.condition`, `firewall_rule.uid`.
- Geographic analysis:
  - Group by `src_endpoint.location.country`.

## Query Safety Checks

- Add parentheses around mixed `AND`/`OR` conditions.
- Keep selected columns scoped to actual source fields.
- Prefer `COUNT(*)`, `COUNT(DISTINCT ...)`, and grouped projections for summaries.
- Use `LIMIT` for exploratory queries.

## Speed-Up Checklist

- Start with 1-day lookback and widen only if needed.
- Avoid `SELECT *` on large windows.
- Include `region` and optionally `accountid` in `WHERE` to prune partitions.
- Keep expensive `UNNEST` only when array fields are required.
- Aggregate first, then join/expand detail rows in a follow-up query.

## Query Authoring Style

Organize examples by source sections and keep direct Athena-ready SQL blocks. Use concise titles, single-query patterns, clear filters, and bounded time windows.
