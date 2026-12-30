---
name: auth0-authentication
description: "Use when integrating Auth0 login, API token validation, sessions, Actions, refresh rotation, or MFA."
---

# Auth0 Authentication

## When to invoke

Use when integrating Auth0 login, API token validation, sessions, Actions, refresh rotation, or MFA.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect application type and SDK version, tenant settings, callback allowlist, API audience/scopes, and session policy. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Choose the application-appropriate OIDC/OAuth flow and keep public and confidential client configuration separate.
2. Implement SDK-managed login/session/token handling and server-side resource authorization with approved tenant changes.
3. Check redirect rejection, token issuer/audience/signature/expiry, denied scopes, logout, refresh reuse, and MFA failures.

Load [implementation guidance](references/implementation.md) only for the selected
feature, API, or verification concern; follow its primary links for version details.

## Outputs and handoff

Return behavior, paths, setup or migration, results, and gaps to the requester or lead.

## Completion evidence

Check the public boundary and a failure case. Distinguish review, tests, and runtime acceptance.

## Must not

Preserve the stack, dependencies, and architecture unless required. Protect secrets and private data. Require user authority
for external writes, deployments, costs, or destructive changes.

---

Adapted from Mindrally/skills and modified by Andrew Cox (2026), under Apache-2.0. See [package notices](../../NOTICE.md).
