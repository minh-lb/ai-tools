# Next.js Coding Rules

Use the [project structure](./1-project-structure.md) to place code and the [implementation guide](./4-codebase-implementation.md) for changes across route, UI, and data.

## Import groups

Put installed packages first, then project imports, with a blank line between groups. Apply this to type imports, aliases, relative imports, and project CSS. Put directives before imports.

```ts
'use client'

import { useQuery } from '@tanstack/react-query'

import { getOrders } from '../services/orders'
import type { OrderStatus } from '../types/order'
```

## React

- Declare one component per file. Export additional components from their own files and import them where used. [Component structure](./3-component-structure.md)
- Reserve `useEffect` for external synchronization. Derive values during render and handle user actions in event handlers. [Using `useEffect`](./2-use-effect.md)

## Boundaries and data

- Keep routes and layouts focused on composition. Use a client boundary where state, event handlers, or browser APIs are needed. Keep secrets and server-only data access on the server. [Server and Client Components](https://nextjs.org/docs/app/getting-started/server-and-client-components)
- Keep UI state in its owner and API state in React Query for client fetching. Share module query keys that include the access scope and parameters that affect results. [Module state](./project-structure/module-stores.md) · [Query keys](./project-structure/module-hooks.md)
- Put API calls in services. Pass a typed payload object, use the project SDK or shared Axios client, and keep mock data in its module. [Module services](./project-structure/module-service.md)
- Handle loading, empty, and error states. Use semantic controls and accessible labels. [Orders example](./project-structure/module-components.md)
