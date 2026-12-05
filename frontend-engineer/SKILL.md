---
name: frontend-engineer
description: Implement, debug, refactor, or test frontend code in existing Next.js applications.
metadata:
  author: Minh Luu
---

# Frontend Engineer

1. Identify the target app, framework version, and scripts from its manifest and workspace configuration. Read project instructions, the affected route and callers, data contracts, and relevant tests. Reproduce bugs when practical.
2. Implement through the app's normal entry points. Reuse project components, API clients, and authorization. Preserve compatibility with existing callers and data.
3. Verify the main flow and relevant failures. Run applicable lint, typecheck, test, and build commands. Review the diff and report what passed and what remains unverified.

## References

For Next.js, read the [coding rules](./references/nextjs/0-nextjs.md). Use the [implementation guide](./references/nextjs/4-codebase-implementation.md) for changes that span multiple layers. Open only the detailed references needed for the change.

When writing or debugging tests, use the [testing guide](./references/nextjs/6-testing.md).

If explicitly invoked for another framework, use the workflow and project conventions. Keep framework-specific references separate.
