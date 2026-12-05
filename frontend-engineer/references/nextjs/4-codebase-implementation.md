# Implementing Next.js Features

Use this guide for changes spanning multiple layers. For localized changes, use the [skill workflow](../../SKILL.md) and [coding rules](./0-nextjs.md).

## Implement the flow

1. **Locate the change.** Read the app's manifest, lockfile, Node.js configuration, and scripts. Follow its router and a comparable screen. Identify permitted roles, inputs, outputs, and error cases from the existing API contract. Clarify gaps that block implementation.
2. **Wire the route.** Compose the view at the route entry point. Put business UI in the module and shared UI in the shared component directory. [Component structure](./3-component-structure.md)
3. **Wire the data.** Use the existing server path for server data. For client data, connect [services](./project-structure/module-service.md) and [React Query hooks](./project-structure/module-hooks.md). Reuse the app's SDK or Axios client. Map payloads to the API contract, use a shared query key, and refresh the affected cache after writes. Use mocks through the same contract when needed for development.
4. **Wire interactions.** Keep state with its owner, handle actions in event handlers, and show loading, empty, and error states. Enforce authorization in the server or API that owns the operation.

The [orders example](./project-structure/modules.md) connects a protected route to the view, filter, query hook, and service. See [order updates](./5-order-mutation.md) for guarded writes and refresh behavior.

## Verify before handoff

Map every reachable case in the affected flows to a test layer before writing tests. Follow the [coverage rules and examples](./6-testing.md#cover-every-reachable-case).

- Exercise the normal route, empty results, and API failures. For permission changes, test allowed and denied roles. For writes, verify the result after requerying or reloading.
- For private caches, switch scope in the same tab and verify old data disappears. Check that a `401` locks previously cached filters and that `403` followed by a transient error keeps denied data hidden until an authorized read succeeds.
- Match the data source to the test. Use app mocks with `next dev`, or test APIs and HTTP interception for production-build E2E. Verify persistence across reloads against a test API and data store. [Mock configuration](./project-structure/shared-source.md#mock-api)
- Run applicable lint, typecheck, test, and build commands. Report mock and real API results separately.

[Back to Next.js coding rules](./0-nextjs.md)
