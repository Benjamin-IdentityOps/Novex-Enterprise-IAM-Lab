# IAM Service Desk Operations

[01 Enterprise IAM](enterprise-iam.md) · [02 Employee Lifecycle](employee-lifecycle.md) · [03 Infrastructure & Network](infrastructure-network.md) · [04 Identity & Access](identity-access.md) · [05 Endpoint & Devices](endpoints-devices.md) · [06 Service Desk Operations](service-desk.md) · [07 Authentication & Federation](authentication-federation.md)

An offline challenge library, verified fictional employees and a proposed GLPI operational workflow.

![IAM Service Desk Operations](../diagrams/service-desk.svg)

## Current state

GLPI is deployed. Live inspection found zero Computer and Phone records and zero staging collisions. The offline generator persisted its demo and rejected advanced and repeated requests. Advanced cases require instructor release.

## Target state

Train identity proofing, minimal approved changes, evidence and closure. Keep assessments and answer keys instructor-only.

Fictional scenarios · Password reset, account lockout, permissions, MFA, privileged access and application requests.

## Systems and status

| System or capability | Scope | Status |
| --- | --- | --- |
| Operational employees | Six verified AD case identities | Deployed and verified |
| Service Desk Challenge | 30 scenarios · offline SQLite | Deployed and verified |
| GLPI | Private platform · staged asset CSVs | Deployed and verified |
| Triage & classify | Incident vs request · impact | Approved, pending implementation |
| Investigate & approve | Proof of identity · owner consent | Approved, pending implementation |
| Verify & close | Evidence · redaction · control test | Approved, pending implementation |
| AD & Windows LAPS | Password and support exercises | Approved, pending implementation |
| Authentik & application access | MFA, SSO and access exercises | Approved, pending implementation |
| JumpServer | Privileged session exercise | Approved, pending implementation |

## Directional relationships

- **Operational employees → Triage & classify** — Fictional intake · Approved, pending implementation
- **Service Desk Challenge → Investigate & approve** — Synthetic practice · Approved, pending implementation
- **GLPI → Verify & close** — Future ticket workflow · Approved, pending implementation
- **Triage & classify → Investigate & approve** — Diagram sequence · Approved, pending implementation
- **Investigate & approve → Verify & close** — Diagram sequence · Approved, pending implementation
- **Investigate & approve → Authentik & application access** — Troubleshoot access · Approved, pending implementation

## Fictional operational scenarios

| Training role | Business function | Scenario |
| --- | --- | --- |
| HR requester | Human Resources | Password reset |
| HR account user | Human Resources | Account lockout |
| HR resource owner | HR | Permission incident |
| Application user | Operations | MFA / SSO incident |
| IT operator | IT | Privileged access |
| Finance requester | Finance | Application request |

[Editable Draw.io](../diagrams/service-desk.drawio) · [High-resolution PNG](../diagrams/service-desk.png) · [Evidence and status](../Evidence.md)
