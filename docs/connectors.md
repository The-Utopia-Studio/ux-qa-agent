# Connector Matrix

## Active in the current implementation

| Connector | Purpose |
|---|---|
| Browser | Authenticated journey execution, responsive validation, and screenshot evidence |
| 8090 | Work orders, requirements, blueprints, artifacts, and project context |
| GitHub | Agent packaging and source publication |

## Optional or environment-dependent

| Connector | Purpose | Requirement |
|---|---|---|
| Linear | Read plans and update UX-QA issues | Organization must approve the MCP connection |
| Slack | Share summaries and report links | Slack plugin connection and channel authorization |
| Figma | Compare implementation with approved designs | Accessible Figma file and connector |
| Google Drive | Publish Docs, Sheets, Slides, and evidence | Connected Drive account |
| Vercel | Publish an optional report dashboard | Authenticated Vercel project |

Do not mark an optional connector as active in an agent registry until its authentication and minimum workflow have been verified.

