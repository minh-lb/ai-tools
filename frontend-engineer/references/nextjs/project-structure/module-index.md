# Module Entry Point (`index.ts`)

Export the module's public API from `index.ts` so callers have a stable import path.

`src/modules/orders/index.ts`

```ts
export { OrderListView } from './views/order-list-view'
```

Use the project's server-side `requireSession()` and adapt its import and fields as needed. `cacheEpoch` is a non-secret login identifier that stays stable until the next sign-in. The API authorizes each request.

`src/app/(private)/orders/page.tsx`

```tsx
import { requireSession } from '../../../lib/auth/require-session'
import { OrderListView } from '../../../modules/orders'

export default async function OrdersPage() {
  const session = await requireSession()
  const cacheScope = JSON.stringify([session.cacheEpoch, session.userId, session.tenantId ?? null])

  return <OrderListView key={cacheScope} cacheScope={cacheScope} />
}
```

[Back to business modules](./modules.md)
