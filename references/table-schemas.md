# Security Lake Table Schema Samples

Real schema evidence from Security Lake v2 tables. Use to validate field existence before query generation.

## Table of Contents

- [1. CloudTrail Management Events (`cloud_trail_mgmt_2_0`)](#1-cloudtrail-management-events-cloud_trail_mgmt_2_0)
- [2. S3 Data Events (`s3_data_2_0`)](#2-s3-data-events-s3_data_2_0)
- [3. Lambda Execution (`lambda_execution_2_0`)](#3-lambda-execution-lambda_execution_2_0)
- [4. EKS Audit Logs (`eks_audit_2_0`)](#4-eks-audit-logs-eks_audit_2_0)
- [5. Route53 Resolver Query Logs (`route53_2_0`)](#5-route53-resolver-query-logs-route53_2_0)
- [6. Security Hub Findings (`sh_findings_2_0`)](#6-security-hub-findings-sh_findings_2_0)
- [7. VPC Flow Logs (`vpc_flow_2_0`)](#7-vpc-flow-logs-vpc_flow_2_0)
- [8. WAF Logs (`waf_2_0`)](#8-waf-logs-waf_2_0)

## 1. CloudTrail Management Events (`cloud_trail_mgmt_2_0`)

```sql
SELECT * FROM "amazon_security_lake_glue_db_ap_southeast_1"."amazon_security_lake_table_ap_southeast_1_cloud_trail_mgmt_2_0" LIMIT 1;
```

**Sample row (AssumeRole event):**

- **metadata**: `{product={version=1.08, name=CloudTrail, vendor_name=AWS, feature={name=Management}}, event_code=AwsApiCall, uid=..., profiles=[cloud, datetime], version=1.1.0}`
- **time**: `1740972165000`, **time_dt**: `2025-03-03 03:22:45.000000`
- **cloud**: `{region=ap-northeast-1, provider=AWS}`
- **api**: `{response={error=null, message=null, data={...}}, operation=AssumeRole, version=null, service={name=sts.amazonaws.com}, request={data={...}, uid=...}}`
- **actor**: `{user={type=AWSService, name=null, uid_alt=null, uid=null, account=null, credential_uid=null}, session=null, invoked_by=config.amazonaws.com, idp=null}`
- **http_request**: `{user_agent=config.amazonaws.com}`
- **src_endpoint**: `{uid=null, ip=null, domain=config.amazonaws.com}`
- **session**: `{uid=arn:aws:sts::..., uid_alt=..., credential_uid=..., issuer=null}`
- **user**: `{uid_alt=null, uid=arn:aws:iam::371703750452:role/..., name=ElasticLoadBalancingDescribeHandlerSession}`
- **class_name**: `Authentication`, **class_uid**: `3002`, **category_name**: `Identity & Access Management`, **category_uid**: `3`
- **activity_name**: `Logon`, **activity_id**: `1`, **type_uid**: `300201`, **type_name**: `Authentication: Logon`
- **severity_id**: `1`, **severity**: `Informational`
- **unmapped**: `{resources[].type=AWS::IAM::Role, sharedEventID=..., resources[].accountId=..., recipientAccountId=..., readOnly=true, managementEvent=true, resources[].ARN=...}`
- **accountid**: `371703750452`, **region**: `ap-northeast-1`, **asl_version**: `2_0`
- **observables**: `[{name=user.name, value=..., type=User Name, type_id=4}, {name=src_endpoint.domain, value=config.amazonaws.com, type=Hostname, type_id=1}]`

---

## 2. S3 Data Events (`s3_data_2_0`)

```sql
SELECT * FROM "amazon_security_lake_glue_db_ap_southeast_1"."amazon_security_lake_table_ap_southeast_1_s3_data_2_0" LIMIT 1;
```

**Sample row (GetObject failed with AccessDenied):**

- **metadata**: `{product={version=1.09, name=CloudTrail, vendor_name=AWS, feature={name=Data}}, event_code=AwsApiCall, uid=..., profiles=[cloud, datetime], version=1.1.0}`
- **time**: `1727587817000`, **time_dt**: `2024-09-29 05:30:17.000000`
- **cloud**: `{region=ap-southeast-1, provider=AWS}`
- **api**: `{response={error=AccessDenied, message=Access Denied, data=null}, operation=GetObject, version=null, service={name=s3.amazonaws.com}, request={data={...bucketName, Host, key...}, uid=...}}`
- **actor**: `{user={type=AWSService, name=null, uid_alt=null, uid=null, account=null, credential_uid=null}, session=null, invoked_by=cloudfront.amazonaws.com, idp=null}`
- **http_request**: `{user_agent=cloudfront.amazonaws.com}`
- **src_endpoint**: `{uid=null, ip=null, domain=cloudfront.amazonaws.com}`
- **resources**: `[{uid=arn:aws:s3:::bucket-name//index.html, owner=null, type=AWS::S3::Object}, {uid=arn:aws:s3:::bucket-name, owner={account={uid=...}}, type=AWS::S3::Bucket}]`
- **class_name**: `API Activity`, **class_uid**: `6003`, **category_name**: `Application Activity`, **category_uid**: `6`
- **activity_name**: `Read`, **activity_id**: `2`, **type_uid**: `600302`, **type_name**: `API Activity: Read`
- **severity_id**: `1`, **severity**: `Informational`
- **status**: `Failure`
- **unmapped**: `{additionalEventData.AuthenticationMethod=AuthHeader, sharedEventID=..., additionalEventData.SignatureVersion=SigV4, ...}`
- **accountid**: `028789939037`, **region**: `ap-southeast-1`, **asl_version**: `2_0`
- **observables**: `[{name=resources[].uid, value=..., type=Resource UID, type_id=10}, {name=src_endpoint.domain, value=..., type=Hostname, type_id=1}]`

---

## 3. Lambda Execution (`lambda_execution_2_0`)

```sql
SELECT * FROM "amazon_security_lake_glue_db_ap_southeast_1"."amazon_security_lake_table_ap_southeast_1_lambda_execution_2_0" LIMIT 1;
```

**Sample row (Lambda Invoke triggered by CloudFront):**

- **metadata**: `{product={version=1.11, name=CloudTrail, vendor_name=AWS, feature={name=Data}}, event_code=AwsApiCall, uid=..., profiles=[cloud, datetime], version=1.1.0}`
- **time**: `1771632003000`, **time_dt**: `2026-02-21 00:00:03.000000`
- **cloud**: `{region=us-east-1, provider=AWS}`
- **api**: `{response=null, operation=Invoke, version=null, service={name=lambda.amazonaws.com}, request={data={functionName=arn:aws:lambda:..., sourceArn=..., sourceAccount=...}, uid=...}}`
- **actor**: `{user={type=AWSService, name=null, uid_alt=null, uid=null, account=null, credential_uid=null}, session=null, invoked_by=cloudfront.amazonaws.com, idp=null}`
- **http_request**: `{user_agent=cloudfront.amazonaws.com}`
- **src_endpoint**: `{uid=null, ip=null, domain=cloudfront.amazonaws.com}`
- **resources**: `[{uid=arn:aws:lambda:us-east-1:590184117907:function:us-east-1.viewer_response_stg, owner={account={uid=590184117907}}, type=AWS::Lambda::Function}]`
- **class_name**: `API Activity`, **class_uid**: `6003`, **category_name**: `Application Activity`, **category_uid**: `6`
- **activity_name**: `Invoke`, **activity_id**: `99`, **type_uid**: `600399`, **type_name**: `API Activity: Other`
- **severity_id**: `1`, **severity**: `Informational`
- **status**: `Success`
- **unmapped**: `{sharedEventID=..., additionalEventData.customerEniId=, recipientAccountId=..., readOnly=false, managementEvent=false, additionalEventData.functionVersion=...}`
- **accountid**: `590184117907`, **region**: `us-east-1`, **asl_version**: `2_0`
- **observables**: `[{name=resources[].uid, value=..., type=Resource UID, type_id=10}, {name=src_endpoint.domain, value=cloudfront.amazonaws.com, type=Hostname, type_id=1}]`

**Key field note:** Lambda table has `resources[].uid` (full ARN) but NOT `resource.name`. Extract function name from ARN using regex.

---

## 4. EKS Audit Logs (`eks_audit_2_0`)

```sql
SELECT * FROM "amazon_security_lake_glue_db_ap_southeast_1"."amazon_security_lake_table_ap_southeast_1_eks_audit_2_0" LIMIT 1;
```

**Sample row (Kubernetes API update on coordination.k8s.io lease):**

- **metadata**: `{log_level=Metadata, product={version=audit.k8s.io/v1, vendor_name=AWS, name=Amazon EKS, feature={name=Elastic Kubernetes Service}}, profiles=[cloud, datetime], version=1.1.0}`
- **api**: `{request={uid=..., containers=null}, operation=update, version=v1, response={code=200, message=null, error=null, error_message=null, containers=null}, group={name=coordination.k8s.io}}`
- **message**: `ResponseComplete`
- **http_request**: `{url={path=/apis/coordination.k8s.io/v1/namespaces/kube-system/leases/eks-coredns-autoscaler}, user_agent=controller/v0.0.0 (linux/amd64) kubernetes/$Format/leader-election}`
- **actor**: `{user={name=eks:coredns-autoscaler, uid=null, groups=[{name=system:authenticated}], type_id=0}, session=null}`
- **cloud**: `{account=null, provider=AWS}`
- **src_endpoint**: `{ip=172.16.100.24, intermediate_ips=null}`
- **resources**: `[{namespace=kube-system, name=eks-coredns-autoscaler, uid=..., version=457273197, type=leases}]`
- **start_time_dt**: `2025-01-03 01:43:33.438000`, **time_dt**: `2025-01-03 01:43:33.444000`, **time**: `1735868613444`
- **class_name**: `API Activity`, **class_uid**: `6003`, **category_name**: `Application Activity`, **category_uid**: `6`
- **activity_name**: `Update`, **activity_id**: `3`, **type_uid**: `600303`, **type_name**: `API Activity: Update`
- **severity_id**: `1`, **severity**: `Informational`
- **unmapped**: `{annotations.authorization.k8s.io/decision=allow, sourceIPs[]=..., kind=Event, annotations.authorization.k8s.io/reason=..., eks_cluster_name=...}`
- **accountid**: `649129516562`, **region**: `ap-southeast-1`, **asl_version**: `2_0`
- **observables**: `[{name=actor.user.name, value=..., type=User Name, type_id=4}, {name=resources[].uid, value=..., type=Resource UID, type_id=10}, {name=http_request.url.path, value=..., type=URL String, type_id=6}, {name=src_endpoint.ip, value=..., type=IP Address, type_id=2}]`

---

## 5. Route53 Resolver Query Logs (`route53_2_0`)

```sql
SELECT * FROM "amazon_security_lake_glue_db_ap_southeast_1"."amazon_security_lake_table_ap_southeast_1_route53_2_0" LIMIT 1;
```

**Sample row (DNS A query for SQS endpoint):**

- **metadata**: `{product={version=1.100000, name=Route 53, feature={name=Resolver Query Logs}, vendor_name=AWS}, profiles=[cloud, security_control, datetime], version=1.1.0}`
- **cloud**: `{account={uid=975050290867}, region=ap-southeast-1, provider=AWS}`
- **src_endpoint**: `{vpc_uid=vpc-..., ip=10.68.80.49, port=43160, instance_uid=i-...}`
- **time**: `1739414576000`, **time_dt**: `2025-02-13 02:42:56.000000`
- **query**: `{hostname=sqs.ap-southeast-1.amazonaws.com., type=A, class=IN}`
- **answers**: `[{type=A, rdata=52.119.187.143, class=IN}]`
- **connection_info**: `{protocol_name=UDP, direction=Unknown, direction_id=0}`
- **class_name**: `DNS Activity`, **class_uid**: `4003`, **category_name**: `Network Activity`, **category_uid**: `4`
- **activity_name**: `Traffic`, **activity_id**: `6`, **type_uid**: `400306`, **type_name**: `DNS Activity: Traffic`
- **severity_id**: `1`, **severity**: `Informational`
- **rcode_id**: `0`, **rcode**: `NoError`
- **disposition**: `Unknown`, **action**: `Unknown`, **action_id**: `0`
- **accountid**: `975050290867`, **region**: `ap-southeast-1`, **asl_version**: `2_0`
- **observables**: `[{name=src_endpoint.instance_uid, value=..., type=Resource UID, type_id=10}, {name=answers[].rdata, value=..., type=IP Address, type_id=2}, {name=src_endpoint.ip, value=..., type=IP Address, type_id=2}, {name=query.hostname, value=..., type=Hostname, type_id=1}]`

---

## 6. Security Hub Findings (`sh_findings_2_0`)

```sql
SELECT * FROM "amazon_security_lake_glue_db_ap_southeast_1"."amazon_security_lake_table_ap_southeast_1_sh_findings_2_0" LIMIT 1;
```

**Sample row (CloudTrail.4 compliance control - log file validation):**

- **metadata**: `{log_version=2018-10-08, product={feature={uid=security-control/CloudTrail.4, name=null}, uid=arn:aws:securityhub:..., name=Security Hub, vendor_name=AWS, version=null}, processed_time_dt=..., profiles=[cloud, datetime], version=1.1.0, extensions=null}`
- **time**: `1771630810308`, **time_dt**: `2026-02-20 23:40:10.308000`
- **cloud**: `{account={uid=076347228737}, region=us-west-2, provider=AWS}`
- **resource**: `{type=AwsCloudTrailTrail, uid=arn:aws:cloudtrail:..., cloud_partition=aws, region=us-west-2, labels=null, data=null, criticality=null}`
- **finding_info**: `{created_time_dt=..., uid=..., desc=This AWS control checks whether CloudTrail log file validation is enabled., title=CloudTrail log file validation should be enabled, modified_time_dt=..., first_seen_time_dt=..., last_seen_time_dt=..., related_events=null, types=[Software and Configuration Checks/Industry and Regulatory Standards], src_url=null}`
- **remediation**: `{desc=For information on how to correct this issue..., references=[https://docs.aws.amazon.com/console/securityhub/CloudTrail.4/remediation]}`
- **compliance**: `{standards=[standards/aws-foundational-security-best-practices/v/1.0.0, ...], requirements=[...], control=CloudTrail.4, status=PASSED, status_detail=null, status_code=null}`
- **class_name**: `Compliance Finding`, **class_uid**: `2003`, **category_name**: `Findings`, **category_uid**: `2`
- **activity_name**: `Update`, **activity_id**: `2`, **type_uid**: `200302`, **type_name**: `Compliance Finding: Update`
- **severity_id**: `1`, **severity**: `Informational`
- **status**: `Resolved`
- **unmapped**: `{ProductFields.Resources:0/Id=..., FindingProviderFields.Types[]=..., UserDefinedFields.appteam=..., RecordState=ACTIVE, Severity.Normalized=0, Severity.Original=INFORMATIONAL, ...}`
- **accountid**: `076347228737`, **region**: `us-west-2`, **asl_version**: `2_0`
- **observables**: `[{name=resource.uid, value=..., type=Resource UID, type_id=10}]`

---

## 7. VPC Flow Logs (`vpc_flow_2_0`)

```sql
SELECT * FROM "amazon_security_lake_glue_db_ap_southeast_1"."amazon_security_lake_table_ap_southeast_1_vpc_flow_2_0" LIMIT 1;
```

**Sample row (NODATA flow - no packets observed):**

- **metadata**: `{product={version=5, name=Amazon VPC, feature={name=Flowlogs}, vendor_name=AWS}, profiles=[cloud, security_control, datetime], version=1.1.0}`
- **cloud**: `{account={uid=381492085847}, region=ap-southeast-1, zone=apse1-az1, provider=AWS}`
- **src_endpoint**: `{port=null, svc_name=-, ip=-, intermediate_ips=null, interface_uid=eni-..., vpc_uid=vpc-..., instance_uid=-, subnet_uid=subnet-...}`
- **dst_endpoint**: `{port=null, svc_name=-, ip=-, intermediate_ips=null, interface_uid=null, vpc_uid=null, instance_uid=null, subnet_uid=null}`
- **connection_info**: `{protocol_num=null, tcp_flags=null, protocol_ver=-, boundary_id=99, boundary=null, direction_id=99, direction=-}`
- **time**: `1752825247000`, **time_dt**: `2025-07-18 07:54:07.000000`
- **start_time_dt**: `2025-07-18 07:54:07.000000`, **end_time_dt**: `2025-07-18 07:56:04.000000`
- **status_code**: `NODATA`
- **class_name**: `Network Activity`, **class_uid**: `4001`, **category_name**: `Network Activity`, **category_uid**: `4`
- **activity_name**: `Unknown`, **activity_id**: `0`, **type_uid**: `400100`, **type_name**: `Network Activity: Unknown`
- **severity_id**: `1`, **severity**: `Informational`
- **action**: `-`, **action_id**: `99`, **disposition**: `-`
- **accountid**: `381492085847`, **region**: `ap-southeast-1`, **asl_version**: `2_0`
- **unmapped**: `{sublocation_id=-, sublocation_type=-}`

**Key field note:** VPC Flow uses `-` for null/unknown values. Filter `status_code != 'NODATA'` for actual traffic.

---

## 8. WAF Logs (`waf_2_0`)

```sql
SELECT * FROM "amazon_security_lake_glue_db_ap_southeast_1"."amazon_security_lake_table_ap_southeast_1_waf_2_0" LIMIT 1;
```

**Sample row (HTTP POST to API Gateway, allowed by default action):**

- **metadata**: `{product={feature={uid=arn:aws:wafv2:..., version=1, vendor_name=AWS, name=AWS WAF}, labels=null, profiles=[cloud, security_control, datetime], version=1.1.0}`
- **src_endpoint**: `{svc_name=APIGW, uid=...:cfop82fd9k:dev, ip=13.213.84.227, location={country=SG}}`
- **http_request**: `{url={path=/v1/search, hostname=api.dev.caaspfm.platform...}, version=HTTP/1.1, http_method=POST, uid=..., args=, http_headers=[...], user_agent=axios/1.13.2, x_forwarded_for=[13.213.84.227], referrer=null}`
- **firewall_rule**: `{uid=Default_Action, type=REGULAR, condition=null, match_location=null, match_details=null, rate_limit=null}`
- **time**: `1771631600983`, **time_dt**: `2026-02-20 23:53:20.983000`
- **class_name**: `HTTP Activity`, **class_uid**: `4002`, **category_name**: `Network Activity`, **category_uid**: `4`
- **activity_name**: `Post`, **activity_id**: `6`, **type_uid**: `400206`, **type_name**: `HTTP Activity: Post`
- **severity_id**: `1`, **severity**: `Informational`
- **cloud**: `{provider=AWS}`
- **action**: `Allowed`, **action_id**: `1`, **disposition**: `Allowed`, **disposition_id**: `1`
- **unmapped**: `{httpRequest.scheme=, ruleGroupList[].ruleGroupId=..., requestBodySizeInspectedByWAF=103, httpRequest.host=, httpRequest.fragment=, requestBodySize=103}`
- **accountid**: `922951689982`, **region**: `ap-southeast-1`, **asl_version**: `2_0`
- **observables**: `[{name=src_endpoint.uid, value=..., type=Resource UID, type_id=10}, {name=firewall_rule.uid, value=Default_Action, type=Resource UID, type_id=10}, {name=http_request.url.hostname, value=..., type=Hostname, type_id=1}, {name=src_endpoint.ip, value=..., type=IP Address, type_id=2}]`
