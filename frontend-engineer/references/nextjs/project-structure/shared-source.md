# Shared Source Code in `src/`

Keep business-specific code in its [module](./modules.md). Use these directories for app-wide code.

| Directory | Contents |
| --- | --- |
| `hooks/` | Reusable React hooks, such as input debouncing. |
| `lib/` | HTTP clients and SDK adapters. |
| `config/` | App configuration, such as the default locale. |
| `providers/` | React providers, such as the theme provider. |
| `stores/` | Shared UI state, such as display preferences. |
| `types/` | Shared data contracts, such as pagination. |
| `utils/` | General helpers, such as date formatting. |

## HTTP client

Use the project SDK when it covers the endpoint. Otherwise reuse its Axios client or configure one in `lib/`. Install Axios only if needed. [Axios instances](https://axios.rest/pages/advanced/create-an-instance)

`src/lib/api-client.ts`

```ts
import axios from 'axios'

export const apiClient = axios.create({
  baseURL: '/api',
})
```

This browser client resolves `/orders` to the same-origin `/api/orders`. Server calls need a server-configured SDK or client with the appropriate URL and per-request credentials. [Axios request configuration](https://axios.rest/pages/advanced/request-config) · [Orders service](./module-service.md)

## React Query

Reuse the app's React Query version, `QueryClient`, and provider. Adapt the examples to the installed API. If React Query is needed and absent, install a compatible version. The examples use v5 (`npm install @tanstack/react-query@5` with npm).

`src/providers/query-provider.tsx`

```tsx
'use client'

import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { useState, type ReactNode } from 'react'

export function QueryProvider({ children }: { children: ReactNode }) {
  const [queryClient] = useState(() => new QueryClient())

  return (
    <QueryClientProvider client={queryClient}>
      {children}
    </QueryClientProvider>
  )
}
```

If the app needs a provider, mount it in the existing `src/app/layout.tsx` while preserving metadata, styles, and wrappers. [Client-side hook](./module-hooks.md)

```tsx
import type { ReactNode } from 'react'

import { QueryProvider } from '../providers/query-provider'
import './globals.css'

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body>
        <QueryProvider>{children}</QueryProvider>
      </body>
    </html>
  )
}
```

Scope private data by the verified user, tenant, and non-secret login identifier. Keep access tokens and secrets out of keys. On session changes, unmount the old screen, cancel reads, and clear `orderKeys.scope(cacheScope)` before rendering the new session. Late callbacks retain their original scope, and `401` updates only the marker captured at dispatch. [Route scope](./module-index.md) · [QueryClient](https://tanstack.com/query/latest/docs/framework/react/reference/classes/QueryClient)

## Mock API

Keep the mode check in `src/utils/` and sample data in the module's `services/mocks/`. [Orders service](./module-service.md)

`src/utils/is-mock-api-enabled.ts`

```ts
export function isMockApiEnabled(): boolean {
  return (
    process.env.NODE_ENV !== 'production' &&
    process.env.NEXT_PUBLIC_USE_MOCK_API === 'true'
  )
}
```

Set `NEXT_PUBLIC_USE_MOCK_API=true` in the root `.env.development.local` or the test environment, then restart the process. Next.js bundles public flags at build time. The helper always returns `false` in production. [Next.js environment variables](https://nextjs.org/docs/app/guides/environment-variables#bundling-environment-variables-for-the-browser)

For `next dev` E2E, set the flag in the Next.js process. For production-build E2E, use a test API or intercept HTTP. [Choosing a test environment](../4-codebase-implementation.md#verify-before-handoff)

[Back to the project structure](../1-project-structure.md)
