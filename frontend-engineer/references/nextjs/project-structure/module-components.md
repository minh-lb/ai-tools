# Module Components (`components/`)

Keep business-specific UI here and reusable UI in [`src/components/`](./components.md). [Component structure](../3-component-structure.md)

## Status badge

`components/order-status-badge.tsx`

```tsx
import type { OrderStatus } from '../types/order'
import { formatOrderStatus } from '../utils/format-order-status'

export function OrderStatusBadge({ status }: { status: OrderStatus }) {
  return <span>{formatOrderStatus(status)}</span>
}
```

## Status filter

`components/order-status-filter.tsx`

```tsx
'use client'

import { useOrderFilters } from '../stores/order-filters'
import { ORDER_STATUSES } from '../types/order'
import { formatOrderStatus } from '../utils/format-order-status'

export function OrderStatusFilter() {
  const { status, setStatus } = useOrderFilters()

  return (
    <label>
      Order status
      <select
        value={status}
        onChange={(event) => {
          const value = event.currentTarget.value
          const selected = ORDER_STATUSES.find((option) => option === value)
          if (selected) setStatus(selected)
        }}
      >
        {ORDER_STATUSES.map((option) => (
          <option key={option} value={option}>
            {formatOrderStatus(option)}
          </option>
        ))}
      </select>
    </label>
  )
}
```

## Orders list

`components/orders-list.tsx`

```tsx
'use client'

import { useOrders } from '../hooks/use-orders'
import { useUpdateOrderStatus } from '../hooks/use-update-order-status'
import { useOrderFilters } from '../stores/order-filters'
import { MarkOrderPaidButton } from './mark-order-paid-button'
import { OrderStatusBadge } from './order-status-badge'

export function OrdersList({ cacheScope }: { cacheScope: string }) {
  const { status } = useOrderFilters()
  const { query, sessionExpired } = useOrders(cacheScope, status)
  const { updateStatus, isWriting, hasWriteError } = useUpdateOrderStatus(cacheScope)
  const { data, isPaused, isError, isFetching, refetch } = query
  const orders = data?.state === 'ready' ? data.orders : undefined
  const forbidden = data?.state === 'forbidden'

  if (sessionExpired) {
    return <p role="alert">Your session has expired. Please sign in again.</p>
  }

  const loadError = orders === undefined
    ? 'Unable to load orders.'
    : 'Unable to refresh orders. Showing the last results.'

  return (
    <>
      {isWriting && <p role="status">Updating the order…</p>}
      {hasWriteError && <p role="alert">Unable to update the order. Please try again.</p>}
      {orders === undefined && !isError && !forbidden && (
        <p role="status">{isPaused ? 'Waiting for a connection…' : 'Loading orders…'}</p>
      )}
      {(forbidden || isError) && (
        <div>
          <p role="alert">{forbidden ? 'You do not have access to the order list.' : loadError}</p>
          <button type="button" disabled={isFetching || isPaused} onClick={() => void refetch()}>
            Retry
          </button>
        </div>
      )}
      {orders !== undefined && isPaused && (
        <p role="status">Waiting for a connection to refresh orders…</p>
      )}
      {orders?.length === 0 && <p>No orders found.</p>}
      {orders && orders.length > 0 && (
        <ul>
          {orders.map((order) => (
            <li key={order.id}>
              {order.id} <OrderStatusBadge status={order.status} />
              {!isError && order.status === 'pending' && (
                <MarkOrderPaidButton
                  disabled={isWriting || isFetching || isPaused}
                  onMarkPaid={() => updateStatus({ id: order.id, status: 'paid' })}
                />
              )}
            </li>
          ))}
        </ul>
      )}
    </>
  )
}
```

Retain previously loaded rows on transient failures and offer a retry. Hide denied results on `403` and all lists in the expired scope on `401`. Keep write feedback in the list across filter changes, and block further writes while a write or refresh is pending. [Order update example](../5-order-mutation.md)

[Back to business modules](./modules.md)
