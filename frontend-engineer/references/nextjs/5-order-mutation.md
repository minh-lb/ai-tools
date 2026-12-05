# Updating an Order Status

**Mark as paid** sends `PATCH /api/orders/:id` with `{ "status": "paid" }` and expects the updated `Order`. The API owns authorization and validates the current status and transition. The UI offers the action on `pending` rows.

## Write through a service

Use the existing SDK method or [shared Axios client](./project-structure/shared-source.md#http-client).

`services/update-order-status.ts`

```ts
import { apiClient } from '../../../lib/api-client'
import { isMockApiEnabled } from '../../../utils/is-mock-api-enabled'
import type { Order, UpdateOrderStatusPayload } from '../types/order'
import { parseOrder } from './parse-order-response'

export async function updateOrderStatus(payload: UpdateOrderStatusPayload): Promise<Order> {
  if (isMockApiEnabled()) {
    const { updateMockOrderStatus } = await import('./mocks/orders')
    return updateMockOrderStatus(payload)
  }

  const { data } = await apiClient.patch<unknown>(`/orders/${encodeURIComponent(payload.id)}`, {
    status: payload.status,
  })
  return parseOrder(data)
}
```

## Refresh the cache after a write

`hooks/use-update-order-status.ts`

```ts
'use client'

import { useIsMutating, useMutation, useQueryClient } from '@tanstack/react-query'
import { useRef } from 'react'

import { getOrderAccessStatus } from '../services/orders'
import { updateOrderStatus } from '../services/update-order-status'
import type { UpdateOrderStatusPayload } from '../types/order'
import { orderKeys } from './order-query-keys'
import { expireOrderSession, getOrderSessionMarker } from './order-session-cache'

export function useUpdateOrderStatus(cacheScope: string) {
  const queryClient = useQueryClient()
  const mutationKey = orderKeys.update(cacheScope)
  const mutationFilters = { mutationKey, exact: true }
  const sessionKey = orderKeys.sessionExpired(cacheScope)
  const markerAtDispatch = useRef<ReturnType<typeof getOrderSessionMarker>>(undefined)
  const isWriting = useIsMutating(mutationFilters) > 0

  const mutation = useMutation({
    mutationKey,
    mutationFn: updateOrderStatus,
    networkMode: 'always',
    retry: false,
    onSuccess: async () => {
      const filters = { queryKey: orderKeys.lists(cacheScope) }
      await queryClient.cancelQueries(filters)

      if (queryClient.getQueryState(sessionKey) && !queryClient.getQueryData<boolean>(sessionKey)) {
        void queryClient.invalidateQueries(filters)
      }
    },
    onError: (error) => {
      if (getOrderAccessStatus(error) === 401) {
        expireOrderSession(queryClient, cacheScope, markerAtDispatch.current)
      }
    },
  })

  function updateStatus(payload: UpdateOrderStatusPayload) {
    const sessionMarker = getOrderSessionMarker(queryClient, cacheScope)
    if (!sessionMarker || queryClient.getQueryData<boolean>(sessionKey) || queryClient.isMutating(mutationFilters) > 0) {
      return
    }
    markerAtDispatch.current = sessionMarker
    mutation.mutate(payload)
  }

  return { updateStatus, isWriting, hasWriteError: mutation.isError }
}
```

The mutation attempts the request even when offline, so a local mock works and a real connection error reaches the UI. After PATCH succeeds, cancel in-flight list reads in the scope and schedule a fresh GET. The mutation can finish while the list waits for connectivity. A `401` applies only to the session marker captured at dispatch. [Network mode](https://tanstack.com/query/latest/docs/framework/react/guides/network-mode) · [QueryClient](https://tanstack.com/query/latest/docs/framework/react/reference/classes/QueryClient)

## Call the mutation from a user action

`OrdersList` owns write feedback across filter changes. `useIsMutating` retains the scoped button lock across route changes, and the handler checks the mutation cache synchronously to reject rapid duplicate clicks. The button receives a callback within the Client Component tree. [List example](./project-structure/module-components.md)

`components/mark-order-paid-button.tsx`

```tsx
export function MarkOrderPaidButton({
  disabled,
  onMarkPaid,
}: { disabled: boolean; onMarkPaid: () => void }) {
  return (
    <button type="button" disabled={disabled} onClick={onMarkPaid}>
      Mark as paid
    </button>
  )
}
```

## Test through `/orders`

| Scenario | Expected result |
| --- | --- |
| Mark an order paid after caching both status filters. | It leaves `pending` and appears in `paid`. |
| Open uncached `paid` during PATCH and delay the first GET after it reads pre-write state. | PATCH success cancels the old GET. The next GET includes the order. |
| Double-click, or change filters and return while PATCH is pending. | Only one PATCH is issued. If it fails, the list still reports the error and the order stays unchanged. |
| Delay a `401` from PATCH across same-user reauthentication or a tenant A → B → A switch with cache cleanup. | The new session or recreated tenant cache remains usable. |
| Make GET fail or pause after a successful PATCH. | Transient errors keep prior results with a retry. Offline refresh shows a connection message, ends the saving state, and blocks further writes until GET completes. |
| Reload after a successful update. | Verify persistence against a test API with a real data store. In-app sample data resets on full reload. [Test environments](./4-codebase-implementation.md#verify-before-handoff) |

[Back to the feature implementation guide](./4-codebase-implementation.md)
