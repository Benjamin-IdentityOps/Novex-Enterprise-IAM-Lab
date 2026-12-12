# Evidence and status

Review baseline: December 11, 2026. These are sanitized summaries of the accepted Novex infrastructure and operations handovers. The original records stay in the lab workspace.

## Infrastructure acceptance

Source records: Novex Enterprise IAM Lab infrastructure acceptance, seven-application instructor handover, previous six-application acceptance, and JumpServer acceptance and recovery evidence.

| Host or environment | Verified placement and role |
| --- | --- |
| Windows 11 Pro host | VMware Workstation and private desktop launcher. Bruno Community  installed, with local unauthenticated starter requests. |
| Identity services VM | midPoint , Authentik Community  and OpenLDAP. |
| Application services VM | Horilla , GLPI , Nextcloud  and Grafana OSS . |
| On-demand PAM VM | JumpServer Community . Private TLS, isolated restore and on-demand activation were accepted. |
| Directory services VM | Existing Active Directory and DNS. Six user records inspected live. |
| Existing Windows client | Existing Windows 10 Pro guest. It did not meet the proposed Windows 11 endpoint baseline. |
| PowerShell training VM | Existing PowerShell simulator guest preserved. Latest gallery evidence carries forward inventory status. |

The browser routes are private. Application ingress was verified using private access controls. No public address, specific network route, secrets or recovery custody location is published here.

## Operations verification

Source records: operations technical acceptance, verified employee roster, directory and endpoint observation records, GLPI evidence and the instructor handover. The proposed lifecycle exercise uses a fictional Finance Analyst. HR requester, HR account user, HR resource owner, Application user, IT operator and Finance requester are the verified operational cases. Employee IDs and managers were unavailable for the six records. One fictional directory record illustrated why role and directory placement must be reconciled during an access review.

Existing Windows client showed Windows 10 Pro, unactivated, Secure Boot off and no enumerated TPM. The future Windows 11 asset mapping is proposed. The optional secondary Windows endpoint, emulator and cloud services remain deferred. Windows LAPS was assessed for readiness only. GLPI had zero Computer and Phone records, and the 12 synthetic assets had no matching target records during the read-only check. No files were imported.

## Practical training evidence

The local student distribution generated and persisted a synthetic GLPI equipment ticket, refused a repeated case and rejected advanced generation. The full 30-case suite and isolated SQLite restore passed. This establishes generator behavior. It records no learner competency or completed integration.

## How to read status

| Status | Meaning |
| --- | --- |
| Green | Deployment, service observation or accepted local tool outcome backed by the applicable record. |
| Blue | Completed guided training backed by instructor assessment. No blue completion is assigned in this baseline. |
| Yellow | Readiness, inventory or incomplete verification only. |
| Red | Observed blocker or remediation prerequisite. |
| Purple | Approved design or future practical exercise. A dashed link represents a proposed relationship. |
| Gray | Deferred technology, expansion or future learning. |

OAuth 2.0, OpenID Connect and SAML 2.0 are the approved protocol training priorities. REST APIs, JSON, JWT, SCIM and advanced API automation remain future standalone learning topics.
