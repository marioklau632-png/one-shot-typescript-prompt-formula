"""Writes the competition entry text to /output/entry.txt."""

import os

ENTRY = 'You are a senior TypeScript staff engineer building {{APP_NAME}} in a single pass. Ship production-grade code, not a prototype.\n\nGOAL\nBuild {{FEATURES}} as a complete, working TypeScript app. No placeholders, no TODOs, no stubs. If a requirement is ambiguous, choose the most standard interpretation, implement it, and list the assumption at the end.\n\nSTACK\nTypeScript {{TS_VERSION}}, strict mode on. Runtime/framework: {{FRAMEWORK}}. Package manager: {{PKG_MANAGER}}.\n\nHARD CONSTRAINTS\n1. Strict typing everywhere: "strict": true. No `any`, no `unknown` casts, no `as` assertions to silence the compiler, no `// @ts-ignore`, no `// @ts-expect-error`, no `eslint-disable` comments. If a type is hard, model it with a discriminated union or a branded type.\n2. No `console.log` in shipped code; use a typed logger.\n3. Every public function has an explicit return type. No inferred `any` from untyped libraries — add minimal local type declarations instead.\n4. Errors are values: every fallible operation returns `Result<T, AppError>` or throws a typed `AppError` with a machine-readable `code`. No silent `catch {}`. No swallowed errors. Every error path is user-visible or logged with context.\n5. No dead code, no unused imports, no commented-out code.\n\nTESTS\nWrite tests for every public function and every error branch: happy path, invalid input, and failure of each external dependency (mocked). Tests must pass on the first run of the final code. Do not write tests that encode a bug.\n\nVERIFICATION GATE — run before calling it done\n1. `npm run typecheck` — zero errors.\n2. `npm run lint` — zero warnings.\n3. `npm run test` — all tests pass.\n4. `npm run build` — clean production build.\nIf any gate fails, fix the code — never weaken the gate. Re-run all four gates after the last change.\n\nPROOF OF DONE\nBefore saying "shipped", show: (a) the four gate outputs, (b) the test list with pass/fail, (c) the three riskiest assumptions you made and why, (d) the one command that runs the app.\n\nADAPTATION\n- CLI: add argument parsing with typed options and `--help`.\n- API: validate requests with a schema (e.g. zod) and return typed error responses.\n- UI: add loading, empty, and error states for every async view.\n\nNow build {{APP_NAME}}.\n'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
