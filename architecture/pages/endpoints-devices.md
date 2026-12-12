# Endpoint & Device Architecture

[01 Enterprise IAM](enterprise-iam.md) · [02 Employee Lifecycle](employee-lifecycle.md) · [03 Infrastructure & Network](infrastructure-network.md) · [04 Identity & Access](identity-access.md) · [05 Endpoint & Devices](endpoints-devices.md) · [06 Service Desk Operations](service-desk.md) · [07 Authentication & Federation](authentication-federation.md)

Reuse what is available while documenting hardware, licensing and cloud management gates.

![Endpoint & Device Architecture](../diagrams/endpoints-devices.svg)

## Current state

Existing Windows client is a boot-tested Windows 10 Pro guest. Activation was inactive, Secure Boot was off, and Device Manager showed no TPM. Twelve staged asset records and a zero-collision GLPI check are documented.

## Target state

Use asset labels for instructor exercises. Keep Intune, cloud IAM, secondary workstations and Android emulation deferred until entitlement and compatibility are verified.

Endpoint gating · Separate approved licensing, Secure Boot and TPM verification precede Windows 11 use.

## Systems and status

| System or capability | Scope | Status |
| --- | --- | --- |
| Existing Windows client | Windows 10 Pro · build 19045 | Deployed and verified |
| Activation & Secure Boot | Inactive · Secure Boot off | Blocked or remediation needed |
| TPM evidence | No TPM enumerated | Blocked or remediation needed |
| Proposed laptop | Proposed asset mapping | Approved, pending implementation |
| Admin & shared devices | Inventory-only assignments | Approved, pending implementation |
| Mobile assets | Android/iPhone simulation | Approved, pending implementation |
| Windows LAPS | Readiness assessment only | Partially verified |
| Secondary endpoint · Emulator | Secondary endpoint · emulator | Deferred or future |
| Intune · Microsoft Entra ID | Eligibility and enrollment gated | Deferred or future |

## Directional relationships

- **Existing Windows client → Activation & Secure Boot** — Diagram sequence · Deployed and verified
- **Activation & Secure Boot → TPM evidence** — Diagram sequence · Deployed and verified
- **Existing Windows client → Proposed laptop** — Candidate reuse · Approved, pending implementation
- **Proposed laptop → Windows LAPS** — Readiness dependency · Approved, pending implementation
- **Mobile assets → Intune · Microsoft Entra ID** — Future enrollment · Deferred or future

[Editable Draw.io](../diagrams/endpoints-devices.drawio) · [High-resolution PNG](../diagrams/endpoints-devices.png) · [Evidence and status](../Evidence.md)
