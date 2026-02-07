---
name: other-languages
description: Brief coding conventions for Go and Vue 3 when working outside Python
user-invocable: false
---

## What I do

Provide essential coding conventions for Go and Vue 3.
These are brief references, not exhaustive guides.

## When to use me

- Writing or reviewing Go code
- Writing or reviewing Vue 3 components
- Switching context from Python to another language

## Go Conventions

### Naming

- `camelCase` for unexported (package-private)
- `PascalCase` for exported (public)
- Acronyms fully capitalized: `HTTPServer`, `JSONParser`
- Packages: short, lowercase, single-word (`http`, `fmt`, `models`)
- Interfaces: small and focused (1-3 methods). Name by behavior (`Reader`, `Stringer`)

### Error Handling

Always handle errors explicitly. Never ignore with `_`.

```go
// Good: wrap errors with context
result, err := doSomething()
if err != nil {
    return fmt.Errorf("doing something: %w", err)
}

// Good: sentinel errors for callers to check
var ErrNotFound = errors.New("not found")

if errors.Is(err, ErrNotFound) {
    // handle not found
}
```

- Use `fmt.Errorf("context: %w", err)` to wrap errors
- Use `errors.Is` and `errors.As` to check error types
- Reserve `panic` for truly unrecoverable situations (programmer errors)
- Return errors, don't panic for operational failures

### Documentation

- Exported functions MUST have doc comments starting with the function name
- Comments are full sentences ending with a period

```go
// ProcessData validates and transforms raw input records.
// It returns an error if any record fails schema validation.
func ProcessData(records []Record) ([]Result, error) {
    ...
}
```

### Formatting

- `gofmt` is non-negotiable (or `goimports` which also organizes imports)
- Tabs for indentation, not spaces
- No line length limit enforced, but keep it reasonable

### Interfaces

- Define interfaces where they are USED, not where they are implemented
- Prefer small interfaces (1-3 methods)
- Accept interfaces, return structs

```go
// Defined by the consumer, not the implementor
type Storage interface {
    Get(key string) ([]byte, error)
    Put(key string, value []byte) error
}
```

### Project Structure

```
cmd/myapp/         # Entry points (main.go)
internal/          # Private packages (not importable externally)
pkg/               # Public packages (if needed)
```

## Vue 3 Conventions

### Component Style

Always use Composition API with `<script setup>`. Options API is legacy.

```vue
<script setup lang="ts">
import { ref, computed } from "vue"

interface Props {
  title: string
  count?: number
}

const props = withDefaults(defineProps<Props>(), {
  count: 0,
})

const emit = defineEmits<{
  update: [value: string]
}>()

const isActive = ref(false)
const displayTitle = computed(() => `${props.title} (${props.count})`)
</script>

<template>
  <div :class="{ active: isActive }">
    <h1>{{ displayTitle }}</h1>
  </div>
</template>

<style scoped>
.active {
  color: var(--color-primary);
}
</style>
```

### Naming

- Components: `PascalCase` files (`UserProfile.vue`)
- Composables: `camelCase` with `use` prefix (`useAuth.ts`, `useLocalStorage.ts`)
- Props/emits: always typed with generics (`defineProps<T>()`)

### Reactivity

- `ref()` for primitives and values you reassign
- `reactive()` for objects you mutate in place
- `computed()` for derived values
- `watch()` / `watchEffect()` for side effects

### Key Rules

- Always use `<style scoped>` to prevent CSS leaking
- Props are readonly, never mutate them directly
- Emit events to communicate with parent components
- Use TypeScript for all components
