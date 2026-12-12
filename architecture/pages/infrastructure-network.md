# Infrastructure & Network Architecture

[01 Enterprise IAM](enterprise-iam.md) · [02 Employee Lifecycle](employee-lifecycle.md) · [03 Infrastructure & Network](infrastructure-network.md) · [04 Identity & Access](identity-access.md) · [05 Endpoint & Devices](endpoints-devices.md) · [06 Service Desk Operations](service-desk.md) · [07 Authentication & Federation](authentication-federation.md)

Physical host, isolated VMware guests, and private management paths with no public ingress.

![Infrastructure & Network Architecture](../diagrams/infrastructure-network.svg)

## Current state

Approved application access is restricted to the lab environment. No public application ingress was added.

## Target state

Keep new workload connectivity explicit and isolated. Additional endpoint and cloud connectivity remain outside the deployed topology.

Guest cards show placement. The preserved directory, client and simulator stay out of the app ingress path.

## Systems and status

| System or capability | Scope | Status |
| --- | --- | --- |
| Windows 11 Pro host | VMware Workstation | Deployed and verified |
| Novex Launcher | Private browser entry | Deployed and verified |
| Private management | Authenticated private access | Deployed and verified |
| Identity services VM | midPoint · Authentik · OpenLDAP | Deployed and verified |
| Application services VM | Horilla · GLPI · Nextcloud · Grafana | Deployed and verified |
| On-demand PAM VM | JumpServer · start on demand | Deployed and verified |
| Directory services VM | Active Directory and DNS roles | Deployed and verified |
| Existing Windows client | Windows 10 Pro endpoint | Deployed and verified |
| PowerShell training VM | PowerShell simulator preserved | Partially verified |

## Directional relationships

- **Windows 11 Pro host → Novex Launcher** — Diagram sequence · Deployed and verified
- **Novex Launcher → Private management** — Diagram sequence · Deployed and verified
- **Private management → On-demand PAM VM** — Private access · Deployed and verified
- **Novex Launcher → Application services VM** — Private access · Deployed and verified
- **Windows 11 Pro host → Identity services VM** — VM hosting · Deployed and verified

[Editable Draw.io](../diagrams/infrastructure-network.drawio) · [High-resolution PNG](../diagrams/infrastructure-network.png) · [Evidence and status](../Evidence.md)
