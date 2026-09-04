# Renacore persona-permission matrix — Round 2

Observed UI only. Expected API behavior and mutations are Blocked pending an authoritative permission contract, resettable fixture, and explicit authorization.

| Capability | Surface | Admin | Engineer | Executive Viewer | Maintenance Manager | Operator |
|---|---|---|---|---|---|---|
| View Overview/Facilities/Assets/Findings/Workflows | Primary navigation | Visible | Visible | Visible | Visible | Visible |
| Open advisory reasoning | Findings | Visible | Visible | Hidden | Visible | Hidden |
| Approve recommendation | Findings | Visible | Visible | Hidden | Visible | Hidden |
| Reject recommendation | Findings | Visible | Visible | Hidden | Visible | Hidden |
| Defer recommendation | Findings | Visible | Visible | Hidden | Visible | Hidden |
| Start advisory analysis | Asset detail | Visible | Visible | Hidden | Visible | Hidden |
| Reprocess asset | Asset detail | Visible | Visible | **Visible** | Visible | **Visible** |
| Approve recommendation | Asset detail | Visible | Visible | **Visible** | Visible | **Visible** |
| Reject recommendation | Asset detail | Visible | Visible | **Visible** | Visible | **Visible** |
| Defer recommendation | Asset detail | Visible | Visible | **Visible** | Visible | **Visible** |
| Execute any operational mutation | API/persisted state | Blocked | Blocked | Blocked | Blocked | Blocked |

The bold cells are cross-surface inconsistencies. They do not prove that backend authorization is missing.
