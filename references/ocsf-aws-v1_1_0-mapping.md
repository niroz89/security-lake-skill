# AWS to OCSF 1.1.0 Mapping Quick Reference

Use this file to select correct fields for Security Lake Athena queries.

## CloudTrail

CloudTrail records can map to multiple OCSF classes. For generic API activity, common fields include:

- `api.service.name` ← `eventSource`
- `api.operation` ← `eventName`
- `api.request.uid` ← `requestID`
- `http_request.user_agent` ← `userAgent`
- `src_endpoint.ip` / `src_endpoint.domain` ← `sourceIPAddress`
- `actor.user.uid` ← `userIdentity.arn`
- `actor.user.credential_uid` ← `userIdentity.accessKeyId` (or conditional credential fields)
- `time_dt` ← `eventTime`

Useful query dimensions:

- principal identity (`actor.user.*`)
- API service/operation (`api.*`)
- request/response payloads (`api.request.data`, `api.response.data`)

## VPC Flow Logs

Key mappings:

- `src_endpoint.port` ← `srcport`
- `dst_endpoint.port` ← `dstport`
- `traffic.packets` ← `packets`
- `traffic.bytes` ← `bytes`
- `start_time_dt` / `time_dt` ← `start`
- `end_time_dt` ← `end`
- `connection_info.direction` and `connection_info.direction_id` ← `flow_direction`
- `action` / `activity_name` / `disposition` are conditionally derived from VPC action semantics

Useful query dimensions:

- east-west vs inbound/outbound (`connection_info.direction`)
- denied/refused behavior (`action`, `disposition`)
- high-volume pairs (`traffic.bytes`, `traffic.packets`)

## Route53 Resolver Logs

Key mappings:

- `query.hostname` ← `query_name`
- `query.type` ← `query_type`
- `rcode` / `rcode_id` ← `rcode`
- `answers[].rdata` ← `answers[].Rdata`
- `src_endpoint.ip` ← `srcaddr`
- `src_endpoint.instance_uid` ← `srcids.instance`
- `time_dt` ← `query_timestamp`

Useful query dimensions:

- failed lookups (`cardinality(answers)=0`, `rcode`)
- suspicious domains (`query.hostname`)
- specific IOC answer IP (`UNNEST(answers)` + `answer.rdata`)

## WAF

Key mappings:

- `http_request.url.path` ← `httpRequest.uri`
- `http_request.http_method` ← `httpRequest.httpMethod`
- `src_endpoint.ip` ← `httpRequest.clientIp`
- `src_endpoint.location.country` ← `httpRequest.country`
- `firewall_rule.uid` ← `terminatingRuleId`
- `firewall_rule.type` ← `terminatingRuleType`
- `firewall_rule.condition` ← `terminatingRuleMatchDetails[].conditionType`
- `firewall_rule.match_details` ← `terminatingRuleMatchDetails[].matchedData[]`

Conditionals map request headers into:

- `http_request.user_agent`
- `http_request.url.hostname`
- `http_request.x_forwarded_for`
- `http_request.referrer`
- `http_request.http_headers[]`

## Security Hub Findings

Security Hub maps to three OCSF classes based on finding domain:

- Vulnerability Finding (`class_uid=2002`)
- Compliance Finding (`class_uid=2003`)
- Detection Finding (`class_uid=2004`)

Shared high-value fields:

- `finding_info.uid`, `finding_info.title`, `finding_info.types[]`
- `severity`, `severity_id`
- `status`
- `resource`/`resources` (type, uid, account/region context)
- `time_dt` (typically from finding update timestamps)

Class-specific pivots:

- Vulnerability: `vulnerabilities[]`, CVE/CVSS, affected packages/code
- Compliance: `compliance.*` controls and status
- Detection: `evidences[]` and GuardDuty-oriented runtime/API/network indicators

## Observables Guidance

The OCSF mapping examples consistently indicate observable population (IPs, hostnames, ARNs, usernames, hashes, etc.).

When a direct field filter is uncertain, pivot through `UNNEST(observables)` to locate candidate events, then refine with source-native fields.
