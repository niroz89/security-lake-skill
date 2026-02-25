---
name: security-lake-skill
description: Generate, validate, and refine Amazon Security Lake Athena SQL for AWS source version 2 tables (OCSF 1.1.0). Use when asked to do Security Lake threat hunting, IOC pivoting, source-specific investigations (CloudTrail, VPC Flow, Route53, Security Hub, EKS audit, WAF), query troubleshooting, or AWS-to-OCSF field interpretation for query design.
---

# Security Lake Skill

Build accurate Athena SQL for Amazon Security Lake AWS source version 2 data and keep queries aligned to OCSF 1.1.0 field structure.

## Workflow

1. Classify the user question.
   - IOC pivot (IP, user, ARN, hash, hostname)
   - Source-specific hunt (CloudTrail, VPC Flow, Route53, Security Hub, EKS, WAF)
   - Finding triage or aggregation
   - Cross-source correlation

2. Select table(s) and core columns.
   - Use naming pattern: `"amazon_security_lake_glue_db_<region>"."amazon_security_lake_table_<region>_<log_source_table>"`
   - Use v2 sources by default (`*_2_0` tables).

3. Run a lightweight schema preview before final query generation.
   - Do not assume nested fields exist in every source table.
   - Run a targeted preview first (avoid `SELECT *`):

```sql
SELECT
  time_dt,
  region,
  accountid,
  api,
  resources,
  observables
FROM "amazon_security_lake_glue_db_<region>"."amazon_security_lake_table_<region>_<log_source_table>"
WHERE time_dt >= CURRENT_TIMESTAMP - INTERVAL '1' DAY
  AND region = '<region>'
LIMIT 5;
```

    - Use preview output to confirm exact nested paths (for example `resource.uid` vs `resource.name`).

4. Apply partition-safe filters first.
   - Prefer `time_dt BETWEEN CURRENT_TIMESTAMP - INTERVAL '<n>' DAY AND CURRENT_TIMESTAMP`.
   - Add `region = '<region>'` whenever region is known.
   - Add `accountid = '<accountid>'` when single-account scope is intended.
   - Keep at least `time_dt` and `region` in every query unless the user explicitly asks otherwise.

5. Add hunt predicates and required structure.
   - Use OCSF fields directly (`src_endpoint.ip`, `actor.user.uid`, `finding_info.uid`, `api.service.name`).
   - Use `UNNEST(...)` for arrays (`resources`, `answers`, `vulnerabilities`, `observables`).
   - Add `LIMIT` unless the user asks for full output.

6. Validate query quality before returning.
   - Confirm table and region placeholders are coherent.
   - Confirm `time_dt` filter exists and is pushdown-friendly.
   - Confirm `region` filter is present when applicable.
   - Confirm boolean precedence with explicit parentheses around `AND`/`OR` combinations.
   - Confirm selected fields exist in the target source’s OCSF mapping.
   - Confirm query avoids unnecessary wide projections in large windows.

## Output Pattern

Return SQL and a concise rationale in this order:

1. `SQL`
2. `Why this works` (table choice, key filters, OCSF fields)
3. `Optional next pivots` (1-3 follow-up queries)

Keep output practical and execution-ready.

## Source Guidance

- Load [references/query-patterns.md](references/query-patterns.md) for source-specific query templates and predicate patterns.
- Load [references/ocsf-aws-v1_1_0-mapping.md](references/ocsf-aws-v1_1_0-mapping.md) when selecting fields, interpreting semantics, or fixing schema mismatches.
- Use [references/table-schemas.md](references/table-schemas.md) as raw table preview evidence.
  - Do not load the full file by default.
  - Load only the section matching the target source table (for example `lambda_execution_2_0`, `route53_2_0`).
  - Use preview snippets to confirm nested field shape before final SQL.

## Query Authoring Style

- Keep examples grouped by source domain (CloudTrail, EKS, Route53, Security Hub, VPC Flow, WAF).
- Prefer short, production-ready query blocks over long prose.
- Keep reusable placeholder patterns (`<region>`, `<ip>`, `<days>`) so queries generalize.
- Favor deterministic query generation conventions: explicit table names, explicit time windows, explicit limits.

## Performance Suggestions

- Use narrow `SELECT` lists; avoid `SELECT *` for large lookbacks.
- Use the smallest valid lookback first (for example 1 day, then 7 days, then 1 month).
- Add `region` and `accountid` predicates early to reduce scanned data.
- Aggregate before ordering where possible (`GROUP BY` + `COUNT(*)`) and keep `LIMIT`.
- For expensive investigations, iterate with preview → focused filter → final query.

## Context and Accuracy Rules

- Optimize for first-query correctness first, then optimize for scan cost.
- Keep context usage minimal: avoid loading entire large reference files when one section is sufficient.
- **Use [references/table-schemas.md](references/table-schemas.md)** for quick schema validation. Load only the matching source section (e.g., section 3 for Lambda, section 7 for VPC Flow) to verify field names before generating final queries.
- Prefer concise schema confirmation from table-schemas.md over repeated trial-and-error query failures.
- If field shape is uncertain, verify from preview before using nested attributes in production query.
