# Agent Registry Form

## Agent name

UX&QA Agent

## What does it do?

Evidence-driven UX/UI quality assurance for teams validating authenticated web products across user journeys, personas, responsive breakpoints, data states, and role permissions.

## Platform

Codex, packaged for Studio OS.

## Category

Design & Quality Assurance

## Status

Experimental — still testing.

Choose **Active** after the workflow has been reused across multiple projects with stable results.

## Agent type

Standalone deployable agent.

The current implementation runs in Codex, but its instructions, workflows, metadata, and templates are packaged for reuse.

## Who built it/owns it

Aiden Kim / Utopia Studio

## Who uses it?

Aiden Kim; Utopia Studio Product Design and UX-QA.

## How often do you use it?

Weekly.

Choose **Daily** only if it is genuinely used every working day.

## When should someone use this agent?

Use it when a team needs evidence-based UX/UI testing of a web product before release or after remediation, especially when testing authenticated journeys, multiple roles, responsive layouts, data states, and workflow persistence.

## How do you use it?

1. Open the agent in Codex or the approved Studio OS runtime.
2. Provide the non-production product URL.
3. Provide the test scope, personas, role expectations, and acceptance criteria.
4. Provide dedicated test accounts through an approved secret-sharing method or open an authenticated browser session.
5. Identify test fixtures, reset instructions, and actions the agent must not complete.
6. Review and approve the proposed scenario matrix.
7. Let the agent execute the journeys and capture evidence.
8. Review the issue register and send the remediation handoff to the product owner.
9. When the product owner returns a Ready for QA build, ask the agent to run an independent regression retest.
10. Publish the final Verified, Reopened, and Blocked results.

## What does it need as an input?

A testing-environment URL, test scope, personas, expected permissions, dedicated test accounts or an authenticated browser session, test fixtures, acceptance criteria, and prohibited actions.

## What does it produce?

An executable UX-QA plan, scenario matrix, screenshot evidence, severity-ranked issue register, engineering remediation handoff, and independent regression verification report. It can optionally produce Linear/8090 updates and a shareable report dashboard.

## How well is it working?

4 / 5.

It is already producing actionable evidence and reports, but connector availability and deterministic test data still vary by project.

## Known issues/limitations

- Test quality depends on stable non-production data and dedicated test accounts.
- Visual validation alone cannot prove backend persistence; API or subsequent-state evidence is required.
- Linear MCP may require organization approval.
- Slack, Figma, Google Drive, and other connectors depend on separate authentication.
- Destructive and external-submission flows require explicit authorization and may stop before completion.
- Customer internal verification still requires an independent regression retest.
- The agent should not be described as a parallel multi-agent system unless multiple agents were actually used for that run.

## What does it connect to?

Select:

- 8090
- GitHub
- Other: authenticated browser/web application under test
- Other: Vercel report dashboard

Select these only after they are connected and verified for the intended deployment:

- Linear
- Slack
- Figma
- Google Drive
- Google apps

## Access link

Use the GitHub repository URL after publication.

