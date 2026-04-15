---
name: stack-typescript-vue
description: TypeScript/Vue 3 stack conventions -- Vitest + happy-dom runner, bun tooling, composition API, composables/stores, plus Vue/TS-specific audit hot-spots
user-invocable: false
---

## What I do

Provide TypeScript + Vue 3 conventions and tooling for any command that detects TS/Vue files in scope. Pairs with `core-*` skills:
- `core-test-methodology` -> methodology; I supply Vitest idioms and the runner.
- `core-code-audit` -> methodology; I supply Vue/TS-specific *hot-spots* to watch.
- `core-commit-standards` -> format; I supply frontend-typical *scopes*.

Load me when the scope includes `*.ts`, `*.vue`, or `*.tsx` files.

## Stack detection signals

- `package.json` (with `vue` in deps) at repo root or ancestor of scope
- `*.ts`, `*.vue`, `*.tsx` files in the diff / scope
- `frontend/`, `src/components/`, `src/composables/`, `src/stores/` layout
- `bun.lockb` or `bun.lock` (project uses bun)

## Tooling

### Runner and environment

- Package manager: **bun**. Use `bun run <script>`, `bunx <tool>`.
- Do NOT use `npm`, `npx`, `yarn`, `pnpm`.
- Running one-off TS: `bunx tsx <file>` or `bun run <file>`.

### Tests

- Runner: `bun run test` (vitest under the hood). Project scripts typically expose `test`, `test:watch`, `test:run`.
- File layout: tests typically under `tests/` next to the Vue app (or `frontend/tests/` in a monorepo where frontend is a subpackage). Files named `*.test.ts` / `*.spec.ts`.
- DOM tests: add `// @vitest-environment happy-dom` at the top of the file.
- Assertion API: `expect(x).toBe(y)`, `expect(fn).toThrow()`, `expect.objectContaining(...)`.
- Mocks / spies: `vi.mock('module', ...)`, `vi.fn()`, `vi.spyOn(obj, 'method')`. Call `vi.resetAllMocks()` / `vi.clearAllMocks()` in `beforeEach`.
- Vue 3 composables that use lifecycle hooks need a component harness:

```ts
import { defineComponent, createApp, h } from 'vue'

function withComponent<T>(setup: () => T): { result: T; unmount: () => void } {
  let captured: T | undefined
  const Comp = defineComponent({
    setup() { captured = setup(); return () => h('div') },
  })
  const root = document.createElement('div')
  const app = createApp(Comp); app.mount(root)
  return { result: captured as T, unmount: () => app.unmount() }
}
```

- For `ResizeObserver`, `IntersectionObserver`, `matchMedia` -- install a stub in `beforeEach` and tear down in `afterEach`. happy-dom does not implement these.

### Lint / format / type check

- Lint: `bun run lint` (eslint; config in `eslint.config.*`).
- Format: usually prettier via `bun run format` or covered by eslint-prettier.
- Type check: `bun run typecheck` (uses `vue-tsc --noEmit` for .vue SFCs, plain `tsc --noEmit` for .ts-only projects).
- Run targeted: `bunx eslint <file>`, `bunx vue-tsc --noEmit` (project-wide; partial is awkward for Vue).

### Dependency management (agent may NOT run)

User-only operations. Do NOT run:
- `bun add`, `bun remove`, `bun install`, `bun update`
- Direct edits to `package.json` `dependencies` / `devDependencies`

If a code change requires a new package: implement the code, then at the end of your reply add:
```
ACAO NECESSARIA: Instalar dependencia
Execute: bun add <package>    (ou bun add -d <package> se for devDependency)
```

## Naming conventions

| Element | Convention | Example |
|---|---|---|
| Components | `PascalCase.vue` | `UserProfile.vue`, `NavBar.vue` |
| Composables | `camelCase` with `use` prefix | `useAuth.ts`, `useDebounce.ts` |
| Stores (Pinia) | `camelCase` with `use` prefix + `Store` | `useUserStore`, `useCartStore` |
| Types / interfaces | `PascalCase` | `type User`, `interface Product` |
| Constants | `UPPER_SNAKE_CASE` or `camelCase` for config objects | `MAX_RETRIES`, `defaultConfig` |
| Files (utils / features) | `camelCase` or `kebab-case` | `date-utils.ts`, `api-client.ts` |
| Props / events | `camelCase` in script, `kebab-case` in template | `modelValue`, `@update:model-value` |

## Vue 3 component style

Always use **Composition API** with `<script setup lang="ts">`. Options API is legacy.

```vue
<script setup lang="ts">
import { ref, computed } from 'vue'

interface Props {
  title: string
  count?: number
}

const props = withDefaults(defineProps<Props>(), { count: 0 })
const emit = defineEmits<{ update: [value: string] }>()

const isActive = ref(false)
const displayTitle = computed(() => `${props.title} (${props.count})`)
</script>

<template>
  <div :class="{ active: isActive }">
    <h1>{{ displayTitle }}</h1>
  </div>
</template>

<style scoped>
.active { color: var(--color-primary); }
</style>
```

### Reactivity rules

- `ref()` for primitives and reassignable values.
- `reactive()` for objects you mutate in place (prefer `ref({...})` in new code -- easier to reason about).
- `computed()` for derived values (lazy + cached).
- `watch()` / `watchEffect()` for side effects. Always return a cleanup in `watchEffect` if the side effect registers listeners / timers.
- `shallowRef` / `shallowReactive` when deep reactivity is wasted (large immutable data, external SDK objects).

### Rules

- Always `<style scoped>` to prevent CSS leaking.
- Props are readonly -- never mutate `props.x`.
- Emit events to communicate upward; do not reach into parent state.
- Use TypeScript for everything. No `any` unless third-party types force it (and cast narrowly with a comment).

## TypeScript conventions

- `strict: true` in tsconfig. If a project disables it, flag that.
- Prefer `type` for unions / primitives, `interface` for object shapes that may be extended.
- Discriminated unions for state machines:

```ts
type StreamState =
  | { status: 'idle' }
  | { status: 'streaming'; abort: AbortController }
  | { status: 'error'; error: Error }
  | { status: 'done'; result: string }
```

- Avoid `any` (`unknown` is the safer unknown; narrow with type guards).
- Use `satisfies` to validate a literal without widening: `const config = { ... } satisfies Config`.
- Import types with `import type { X } from '...'` when the import is type-only -- helps bundlers tree-shake.

## Composables pattern

A composable is a function that:
1. Has a `use<Name>` name.
2. Accepts refs / reactive args if it depends on state.
3. Returns a plain object of refs / functions.
4. MUST NOT call Vue lifecycle hooks unless invoked from a component `setup()`.

```ts
import { ref, onBeforeUnmount } from 'vue'

export function useInterval(fn: () => void, ms: number) {
  const active = ref(true)
  const id = setInterval(fn, ms)
  onBeforeUnmount(() => { active.value = false; clearInterval(id) })
  return { active }
}
```

- Export multiple composables per file only if they share a tight internal utility.
- Tests: wrap in a component harness (see Testing section above) so lifecycle hooks run.

## Pinia stores

```ts
import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useCartStore = defineStore('cart', () => {
  const items = ref<CartItem[]>([])
  const isCheckingOut = ref(false)
  const itemCount = computed(() => items.value.length)

  function addItem(item: CartItem) { items.value.push(item) }

  return { items, isCheckingOut, itemCount, addItem }
})
```

- Prefer the *setup store* (function) form over the *options store* form -- it composes with other composables naturally.
- Do not mutate store state from outside the store (except via returned actions / refs).
- For derived cross-store state, use `computed` inside the consuming component, not in the store.

## Vue/TS audit hot-spots

When auditing Vue / TypeScript, actively check these (via `core-code-audit`'s validation loop):

### Reactivity loss

- Destructuring a ref or reactive: `const { count } = useCounter()` -> `count` is not reactive. Use `toRefs(...)` or access via `.value`.
- Passing `props.x` into a composable without `toRef(props, 'x')` -> composable sees a stale primitive.
- `reactive({})` replaced wholesale: `state = {...newState}` breaks reactivity; must mutate fields or wrap in `ref`.

### Lifecycle / cleanup leaks

- `watch` / `watchEffect` that registers a listener / interval / observer without returning a cleanup.
- `addEventListener` without matching `removeEventListener` in `onBeforeUnmount`.
- `setInterval` / `setTimeout` without `clearInterval` / `clearTimeout` on unmount.
- `AbortController` created but never `.abort()`-ed on unmount for in-flight requests.
- `ResizeObserver` / `IntersectionObserver` without `.disconnect()` on unmount.

### Type safety holes

- `any` without a comment justifying it.
- `as unknown as T` double-cast -> likely hiding a real type mismatch.
- `@ts-ignore` / `@ts-expect-error` without an explanatory comment.
- Return type inference on async functions that should be explicitly `Promise<T>`.
- `JSON.parse(...)` without a runtime validator (zod / valibot / manual type guard) -> typed but unverified.

### SSE / streaming / async

- Awaiting the stream iterator without a `try/finally` or `abort` hookup -> connection dangling on unmount.
- Parsing SSE `data:` lines by splitting on `\n\n` without handling CRLF (`\r\n\r\n`) -> breaks on certain servers.
- `onUnmounted` handlers that reach into `fetch` controllers created in `setup` without null-guarding race conditions.

### Props / events

- Mutating `props.x` (triggers Vue warnings, breaks parent contract).
- `defineProps<T>()` with a generic type that references an outer generic -> Volar may widen to `any`. Use explicit `interface` defined in the same file.
- Event names not in kebab-case in template (`@clickItem` vs `@click-item`).

### Pinia / state

- Computed inside a store that depends on other stores -> tight coupling; consider moving to component.
- Mutating store state from a template directly (`@click="store.messages.push(...)"`).
- State shared across setups without resetting in tests (Pinia stores survive -- must `setActivePinia(createPinia())` in `beforeEach`).

### Build / bundling

- Importing a `.vue` file in a `.ts` file that is not part of the Vue compiler's include path.
- Dynamic `import()` without chunk name hints when route-level code splitting is intended.
- Re-exporting from barrel files (`index.ts`) that defeat tree-shaking.

### Security

- `v-html` with un-sanitized user content -> XSS.
- `innerHTML =` in a template ref.
- URL query params rendered without escaping (Vue escapes `{{ }}`, but not `v-html` or attribute injection patterns).

## Commit scope suggestions

Typical Vue frontend scopes (pick what fits the project layout -- do not invent):
- Layer: `components`, `composables`, `stores`, `views`, `router`, `api`
- Feature-level: use the feature names the project already uses (e.g. `auth`, `settings`, `dashboard`)
- Infra: `styles`, `build`, `types`, `tests`, `deps`

## Project structure typical

Two common shapes. Standalone Vue app:

```
my-app/
├── src/
│   ├── components/         # shared UI components
│   ├── composables/        # useX composables
│   ├── stores/             # Pinia stores
│   ├── views/              # route components
│   ├── router/
│   └── types/
├── tests/                  # vitest, *.test.ts
├── public/
├── package.json
├── tsconfig.json
├── vite.config.ts
└── vitest.config.ts
```

Feature-sliced variant (larger apps) -- adds vertical slices:

```
src/
├── features/
│   └── <feature>/
│       ├── components/
│       ├── composables/
│       └── stores/
├── components/             # shared across features
└── ...
```

Monorepo variant -- Vue app lives under `frontend/` and shares a repo with other stacks (e.g. a Python backend under `src/`). Mirror the same internal structure; adjust tests/ path accordingly.

## Sources

- Vue 3 docs: https://vuejs.org/
- Pinia: https://pinia.vuejs.org/
- Vitest: https://vitest.dev/
- happy-dom: https://github.com/capricorn86/happy-dom
- TypeScript handbook: https://www.typescriptlang.org/docs/
- Bun: https://bun.sh/docs
