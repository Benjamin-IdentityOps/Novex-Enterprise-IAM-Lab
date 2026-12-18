# Novex architecture implementation status

| Scope | Status and evidence |
| --- | --- |
| Directory and client | Active Directory and domain sign-in were verified. See the [directory labs](../02-Active-Directory/README.md) and [guided migration and recovery write-up](../05-Migration-and-Recovery/README.md). |
| Departmental access | Departmental group membership was verified. The Finance share configuration was guided. The historical HR share tests document allowed and denied access. See the [group evidence](../03-Security-Groups/README.md#lab-evidence) and [access-control lab](../04-Access-Control/README.md). |
| Application infrastructure | Horilla, GLPI, midPoint, Authentik, OpenLDAP, Nextcloud, Grafana and JumpServer were verified at service scope in the lab baseline. The [architecture overview](README.md) shows placement and planned connections. |
| Customer identity | The Auth0 mini-lab was verified in isolation. Workforce federation is a separate planned implementation. |
| Lifecycle, service desk and endpoint workflows | Planned. GLPI availability and verified directory records establish the starting point for these exercises. Windows LAPS is at readiness stage. |
| Commercial technology exposure | Okta and SailPoint are planned. |

A verified status applies to the specific service, configuration or outcome observed. Guided work records how the configuration was completed. Integration and independent competency require their own evidence. See the [portfolio evidence guide](Portfolio-Evidence.md).
