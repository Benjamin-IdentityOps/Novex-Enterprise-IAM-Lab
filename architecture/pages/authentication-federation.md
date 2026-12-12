# Authentication & Federation

[01 Enterprise IAM](enterprise-iam.md) · [02 Employee Lifecycle](employee-lifecycle.md) · [03 Infrastructure & Network](infrastructure-network.md) · [04 Identity & Access](identity-access.md) · [05 Endpoint & Devices](endpoints-devices.md) · [06 Service Desk Operations](service-desk.md) · [07 Authentication & Federation](authentication-federation.md)

The IdP is available for instruction. Protocol and factor flows are target-state exercises.

![Authentication & Federation](../diagrams/authentication-federation.svg)

## Current state

Authentik is privately accessible. Acceptance does not demonstrate live SSO, MFA exercises or federation links for the staged training apps.

## Target state

Practice OAuth 2.0 scope, OIDC identity validation and SAML issuer, audience and signing checks. Enforce negative tests without relaxing validation.

Keep REST APIs, JSON, JWT, SCIM and advanced API automation in the separate future-learning backlog.

## Systems and status

| System or capability | Scope | Status |
| --- | --- | --- |
| Browser on host | Existing launcher access | Deployed and verified |
| Private entry | Private access validation | Deployed and verified |
| Authentik | Deployed Community IdP | Deployed and verified |
| Authentication policy | MFA enrollment and recovery | Approved, pending implementation |
| Federation trust | Issuer · keys · metadata | Approved, pending implementation |
| Isolated test apps | Validation and denial evidence | Approved, pending implementation |
| OAuth 2.0 | Delegated authorization | Approved, pending implementation |
| OpenID Connect | Authentication layer | Approved, pending implementation |
| SAML 2.0 | Assertion-based federation | Approved, pending implementation |

## Directional relationships

- **Browser on host → Private entry** — Diagram sequence · Deployed and verified
- **Private entry → Authentik** — Diagram sequence · Deployed and verified
- **Authentik → Isolated test apps** — Proposed relying party · Approved, pending implementation
- **Authentication policy → OAuth 2.0** — Scope exercise · Approved, pending implementation
- **Federation trust → OpenID Connect** — Issuer exercise · Approved, pending implementation
- **Isolated test apps → SAML 2.0** — Audience exercise · Approved, pending implementation

[Editable Draw.io](../diagrams/authentication-federation.drawio) · [High-resolution PNG](../diagrams/authentication-federation.png) · [Evidence and status](../Evidence.md)
