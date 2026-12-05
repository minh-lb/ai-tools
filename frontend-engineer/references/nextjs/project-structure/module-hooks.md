# Module Hooks (`hooks/`)

`useOrders(cacheScope, status)` connects the [orders service](./module-service.md) to the view through the [app's React Query provider](./shared-source.md#react-query).

`hooks/order-query-keys.ts`

```ts
import type { OrderStatus } from '../types/order'

const orderScope = (cacheScope: string) => ['orders', cacheScope] as const
const orderLists = (cacheScope: string) => [...orderScope(cacheScope), 'list'] as const

export const orderKeys = {
  scope: orderScope,
  sessionExpired: (cacheScope: string) => [...orderScope(cacheScope), 'session-expired'] as const,
  update: (cacheScope: string) => [...orderScope(cacheScope), 'update'] as const,
  lists: orderLists,
  list: (cacheScope: string, { status }: { status: OrderStatus }) =>
    [...orderLists(cacheScope), { status }] as const,
}
```

`hooks/order-session-cache.ts`

```ts
import type { QueryClient } from '@tanstack/react-query'

import { orderKeys } from './order-query-keys'

export function getOrderSessionMarker(queryClient: QueryClient, cacheScope: string) {
  return queryClient.getQueryCache().find({
    queryKey: orderKeys.sessionExpired(cacheScope),
    exact: true,
  })
}

export function expireOrderSession(
  queryClient: QueryClient,
  cacheScope: string,
  startedWith: ReturnType<typeof getOrderSessionMarker>,
) {
  if (!startedWith || startedWith !== getOrderSessionMarker(queryClient, cacheScope)) return

  queryClient.setQueriesData<boolean>({ queryKey: startedWith.queryKey, exact: true }, true)
}
```

`hooks/use-orders.ts`

```ts
'use client'

import { skipToken, useQuery, useQueryClient } from '@tanstack/react-query'

import { getOrderAccessStatus, getOrders } from '../services/orders'
import type { Order, OrderStatus } from '../types/order'
import { orderKeys } from './order-query-keys'
import { expireOrderSession, getOrderSessionMarker } from './order-session-cache'

type OrderListResult = { state: 'ready'; orders: Order[] } | { state: 'forbidden' }

export function useOrders(cacheScope: string, status: OrderStatus) {
  const queryClient = useQueryClient()
  const sessionKey = orderKeys.sessionExpired(cacheScope)
  const { data: sessionExpired = false } = useQuery<boolean>({
    queryKey: sessionKey,
    queryFn: skipToken,
    placeholderData: () => undefined,
    gcTime: Infinity,
  })

  const query = useQuery<OrderListResult>({
    queryKey: orderKeys.list(cacheScope, { status }),
    enabled: !sessionExpired,
    placeholderData: () => undefined,
    queryFn: async ({ signal }) => {
      const sessionMarker = getOrderSessionMarker(queryClient, cacheScope)
      try {
        return { state: 'ready', orders: await getOrders({ status, signal }) }
      } catch (error) {
        const accessStatus = getOrderAccessStatus(error)
        if (accessStatus === 401) {
          expireOrderSession(queryClient, cacheScope, sessionMarker)
        }
        if (accessStatus !== undefined) return { state: 'forbidden' }
        throw error
      }
    },
    networkMode: 'offlineFirst',
    retry: (failureCount) => failureCount < 3,
  })

  return { query, sessionExpired }
}
```

- **Cache scope.** Keys include access scope and status. [Order updates](../5-order-mutation.md) invalidate scoped lists. Active queries refetch by default, while inactive ones become stale. [Query keys](https://tanstack.com/query/latest/docs/framework/react/guides/query-keys) · [Query invalidation](https://tanstack.com/query/latest/docs/framework/react/guides/query-invalidation)
- **Fetch behavior.** Forward `signal`, disable inherited placeholder data across filters, and use `offlineFirst` to allow one attempt offline and pause retries. [Query cancellation](https://tanstack.com/query/latest/docs/framework/react/guides/query-cancellation) · [Network mode](https://tanstack.com/query/latest/docs/framework/react/guides/network-mode)
- **Denied access.** A `403` replaces old rows with `forbidden`, which survives transient errors until an authorized read succeeds. A `401` locks all lists in the scope through a cache-only marker read with `skipToken`. Use the project's central auth state or SDK error type where applicable. [Session cache cleanup](./shared-source.md#react-query)
- **Late responses.** Each request captures its marker. When cache cleanup recreates the same key, `expireOrderSession()` ignores a `401` tied to the previous marker.

[Back to business modules](./modules.md)
