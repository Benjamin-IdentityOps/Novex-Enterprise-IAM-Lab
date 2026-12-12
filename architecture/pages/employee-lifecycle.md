# Employee Lifecycle Architecture

[01 Enterprise IAM](enterprise-iam.md) · [02 Employee Lifecycle](employee-lifecycle.md) · [03 Infrastructure & Network](infrastructure-network.md) · [04 Identity & Access](identity-access.md) · [05 Endpoint & Devices](endpoints-devices.md) · [06 Service Desk Operations](service-desk.md) · [07 Authentication & Federation](authentication-federation.md)

A proposed Joiner, Mover and Leaver blueprint for a fictional Finance Analyst.

![Employee Lifecycle Architecture](../diagrams/employee-lifecycle.svg)

## Current state

Finance Analyst is a fictional Finance Analyst case. The persona, assignments and workflow are prepared exercises.

## Target state

Provision scoped access only after approvals, prepare device security and Authentik sign-in, handle daily incidents and transfers, then verify target-side revocation and equipment return.

Fictional Finance Analyst. Follow the numbered milestones. All stages are proposed.

## Systems and status

| System or capability | Scope | Status |
| --- | --- | --- |
| 01  Pre-board & register | GLPI intake · Horilla hire record | Approved, pending implementation |
| 02  Create identity | midPoint · AD or OpenLDAP | Approved, pending implementation |
| 03  Equip & grant access | GLPI · Authentik · app owners | Approved, pending implementation |
| 06  Review access | Mid-cycle and transfer review | Approved, pending implementation |
| 05  Transfer department | Horilla event · role deltas | Approved, pending implementation |
| 04  Daily support | GLPI · practice incidents | Approved, pending implementation |
| 07  Confirm exit | HR effective date · owner handoff | Approved, pending implementation |
| 08  Revoke & verify | Directory · apps · factors · sessions | Approved, pending implementation |
| 09  Recover equipment | GLPI return and audit evidence | Approved, pending implementation |

## Directional relationships

- **01  Pre-board & register → 02  Create identity** — Diagram sequence · Approved, pending implementation
- **02  Create identity → 03  Equip & grant access** — Diagram sequence · Approved, pending implementation
- **03  Equip & grant access → 04  Daily support** — Access in use · Approved, pending implementation
- **04  Daily support → 05  Transfer department** — Diagram sequence · Approved, pending implementation
- **05  Transfer department → 06  Review access** — Diagram sequence · Approved, pending implementation
- **06  Review access → 07  Confirm exit** — HR exit decision · Approved, pending implementation
- **07  Confirm exit → 08  Revoke & verify** — Diagram sequence · Approved, pending implementation
- **08  Revoke & verify → 09  Recover equipment** — Diagram sequence · Approved, pending implementation

[Editable Draw.io](../diagrams/employee-lifecycle.drawio) · [High-resolution PNG](../diagrams/employee-lifecycle.png) · [Evidence and status](../Evidence.md)
