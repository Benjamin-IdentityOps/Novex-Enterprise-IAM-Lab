# Identity & Access Architecture

[01 Enterprise IAM](enterprise-iam.md) · [02 Employee Lifecycle](employee-lifecycle.md) · [03 Infrastructure & Network](infrastructure-network.md) · [04 Identity & Access](identity-access.md) · [05 Endpoint & Devices](endpoints-devices.md) · [06 Service Desk Operations](service-desk.md) · [07 Authentication & Federation](authentication-federation.md)

Separate the verified presence of identity systems from planned approvals, provisioning and role enforcement.

![Identity & Access Architecture](../diagrams/identity-access.svg)

## Current state

Horilla, GLPI, midPoint, Authentik, AD and OpenLDAP are present. Verified AD records do not establish end-to-end identity synchronization.

## Target state

Correlate authoritative records, implement least-privilege roles and exercise join, transfer, review and target-side leaver verification.

Data quality · Employee ID and manager values unavailable. Directory placement and departmental attributes require reconciliation.

## Systems and status

| System or capability | Scope | Status |
| --- | --- | --- |
| Horilla | HR employee system | Deployed and verified |
| GLPI | Requests and asset system | Deployed and verified |
| Target ownership | Approver and entitlement design | Approved, pending implementation |
| midPoint | Governance service | Deployed and verified |
| Access decision | Scope · RBAC · review | Approved, pending implementation |
| Authentik | IdP service | Deployed and verified |
| Active Directory | Six cases read from live AD | Deployed and verified |
| OpenLDAP | Existing isolated directory | Deployed and verified |
| Application targets | Proposed scoped assignment | Approved, pending implementation |

## Directional relationships

- **Horilla → midPoint** — Lifecycle feed · Approved, pending implementation
- **GLPI → Access decision** — Approved request · Approved, pending implementation
- **Target ownership → Authentik** — Provider trust · Approved, pending implementation
- **midPoint → Active Directory** — Provisioning exercise · Approved, pending implementation
- **Access decision → OpenLDAP** — Directory role exercise · Approved, pending implementation
- **Authentik → Application targets** — App access exercise · Approved, pending implementation

[Editable Draw.io](../diagrams/identity-access.drawio) · [High-resolution PNG](../diagrams/identity-access.png) · [Evidence and status](../Evidence.md)
