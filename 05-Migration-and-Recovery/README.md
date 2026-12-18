# Guided domain controller migration and recovery

Architecture Gallery · [03 — Infrastructure & Network](../architecture/pages/infrastructure-network.md) · [05 — Endpoint & Device Management](../architecture/pages/endpoints-devices.md) · [07 — Authentication & Federation](../architecture/pages/authentication-federation.md)

[Back to the lab directory](../README.md#lab-directory)

The guided exercise brought the `novex.local` lab forward from the original `IAM-DC01` environment to `IAM-DC02` and checked whether a copied DC02 VM could boot and return the expected Active Directory employee count.

## Current environment

| Component | Result |
| --- | --- |
| Active domain controller | `IAM-DC02` |
| Lab IPv4 address | `192.168.185.11` |
| VMware network | `Novex-Recovery-LAN` |
| Domain | `novex.local` |
| Client | Domain connectivity verified from `IAM-CLIENT01` |

## Recovery validation

| Check | Result |
| --- | --- |
| Boot `IAM-DC02-BACKUP`, the copied VM | Verified |
| Check the Active Directory employee count | Verified at 52 fictional employee accounts |
| Restore Windows Server system state | Deferred |
| Retest current employee access to NTFS folders and SMB shares | Deferred |

The copied VM boot and directory count were the scope of the basic recovery check. The earlier [Lab 7 allow and deny results](../04-Access-Control/README.md#access-validation-results) record the original access-control exercise. Authorization retesting in the current DC02 environment remains pending.
