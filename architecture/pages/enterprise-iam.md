# Enterprise IAM Architecture

[01 Enterprise IAM](enterprise-iam.md) · [02 Employee Lifecycle](employee-lifecycle.md) · [03 Infrastructure & Network](infrastructure-network.md) · [04 Identity & Access](identity-access.md) · [05 Endpoint & Devices](endpoints-devices.md) · [06 Service Desk Operations](service-desk.md) · [07 Authentication & Federation](authentication-federation.md)

How Novex separates its accepted IAM services from the workflows prepared for hands-on training.

![Enterprise IAM Architecture](../diagrams/enterprise-iam.svg)

## Current state

Seven private application routes were accepted, including JumpServer Community on its dedicated on-demand guest. OpenLDAP and Active Directory remain available as distinct directory systems. Bruno and the challenge generator are workstation-side tools.

## Target state

Use Horilla lifecycle events, GLPI approval and midPoint governance in guided exercises. Authentik federation, role assignment and privileged onboarding remain future exercises.

Accepted services are available for exercises. Dashed links mark future training integrations.

## Systems and status

| System or capability | Scope | Status |
| --- | --- | --- |
| Horilla | HR system | Deployed and verified |
| GLPI | Service desk & asset inventory | Deployed and verified |
| Novex employees | Six operational AD cases | Deployed and verified |
| midPoint | Governance platform | Deployed and verified |
| Authentik | Identity provider platform | Deployed and verified |
| Active Directory | Windows directory | Deployed and verified |
| OpenLDAP | Directory service | Deployed and verified |
| Nextcloud · Grafana | Private enterprise applications | Deployed and verified |
| JumpServer · Bruno | On-demand PAM · local testing | Deployed and verified |

## Directional relationships

- **Horilla → midPoint** — HR-driven provisioning · Approved, pending implementation
- **GLPI → Authentik** — Access approval handoff · Approved, pending implementation
- **Novex employees → Active Directory** — Verified records · Deployed and verified
- **Authentik → Nextcloud · Grafana** — App federation · Approved, pending implementation

[Editable Draw.io](../diagrams/enterprise-iam.drawio) · [High-resolution PNG](../diagrams/enterprise-iam.png) · [Evidence and status](../Evidence.md)
