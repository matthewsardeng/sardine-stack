# Differential Security & Hardening Checklist

Load this checklist when a diff touches auth, sessions, databases, IPC/FFI, file paths, CI/containers, or external input boundaries. Always apply **Part A**; apply **Part B** modules only when the repository uses that stack.

## Part A — Universal Security Core (Always Apply)

### 1. Differential Blast-Radius Review (Trail of Bits)
1. **New entry points:** List every new or modified route, RPC, IPC command, webhook, or CLI flag exposed to untrusted callers.
2. **Trust-boundary crossings:** Trace every external value from ingestion to sink (DB query, shell command, HTML/DOM, filesystem path, outbound HTTP).
3. **Privilege & guard deltas:** Flag any removed, loosened, or bypassed auth check, role guard, rate limit, or validation constraint in the diff.
4. **Failure-mode check:** Confirm every error path fails closed (denies access, aborts write) rather than silently falling back to permissive state.

### 2. Web, API & OWASP Hardening
- **Hostile inputs:** Parse and validate all external payloads with strict schemas at system boundaries; reject unexpected fields and oversized bodies.
- **Injection:** Parameterized SQL queries only; never interpolate untrusted strings into SQL, shell commands, or `dangerouslySetInnerHTML`/`innerHTML`.
- **Path traversal & SSRF:** Canonicalize/resolve filesystem paths and verify they stay within the allowed root; allowlist schemes/hosts for outbound server fetches.
- **Auth & abuse:** Enforce server-side authorization on every mutation/read (never rely on client state), apply rate limiting on auth/expensive endpoints, and strip stack traces, internal SQL errors, and PII from user-facing responses.
- **Secrets preflight:** Scan the diff and untracked files for hardcoded API keys, tokens, private keys, or credentials.

## Part B — Conditional Stack Modules (Opt-In Only)

### Module 1: SQL & Postgres Row-Level Security (Postgres, Supabase, Neon)
- User-owned tables enable `ROW LEVEL SECURITY` and revoke default privileges from `public` / `anon`.
- Define explicit policies per verb (`SELECT`, `INSERT`, `UPDATE`, `DELETE`) scoped to authenticated roles with `USING` and `WITH CHECK`.
- `SECURITY DEFINER` functions set `SET search_path = ''`, validate caller identity, and grant execute only to intended roles. Never expose admin/service-role keys to client bundles.

### Module 2: Native, FFI & Desktop IPC (Rust, Tauri, Electron, C/C++)
- Treat every IPC/FFI argument as untrusted input; validate bounds, formats, and canonicalized paths before filesystem or OS calls.
- Audit every new or modified `unsafe` block for explicit `// SAFETY:` soundness invariants and prefer safe abstractions.
- Keep desktop capability/permission scopes and CSP rules least-privilege (no wildcard shell/fs access).

### Module 3: CI/CD, Containers & Supply Chain
- Audit newly added dependencies and lockfile diffs; pin unverified third-party GitHub Actions to commit SHAs where practical.
- Avoid running containers as `root` when non-root is feasible; never bake secrets into Docker layers or build args.
