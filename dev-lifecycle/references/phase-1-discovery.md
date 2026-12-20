# Phase 1 — Discovery & Clarification (detail)

The plan file is created in Phase 2, after the Phase 1 approval. Exception: when the caller already merged Phase 1 into its kickoff with a single approval stop, write the Draft plan file BEFORE that stop (status stays Draft; no source is touched until approved). First decide the mode by inspecting the repo:

- **Greenfield** (empty directory, or only a raw idea such as "I want an English-learning app").
- **Brownfield** (repo already has code).

## Greenfield
Ask ONE batched message of 4–5 questions covering: platform (web/mobile/desktop/CLI), MVP scope (3–5 must-have features), tech stack, data & storage, and auth/deployment. Fold the **project level** (`fresh | junior | mid | senior`, table in `references/architecture-guide.md`) into the MVP or stack question so the batch stays at 4–5 questions. Give every question lettered options with a recommended default (A/B/C) so the user can answer with e.g. "1A 2B 3A". Use the template in `references/phase-templates.md`. If the request already answers a question (for example "a Python CLI" answers platform and stack), do not ask it: list the pre-filled answers in one line for confirmation and ask only what is missing (as in brownfield).

**Architecture choice:** when the stack is known, read `references/architecture-guide.md`. Briefly explain Feature-based vs Clean Architecture (what each is), recommend one for the user's stack with the reason, and let them choose (A/B/C). Skip the lecture if they already named a style. Record it as `Architecture: <style> — <reason>` and `Level: <level>` in the Spec Summary. For brownfield, infer the level from evidence and state it.

**Code-format suggestion:** once the stack is known (or proposed), read `references/formatter-setup.md` and recommend the extensions/config for that stack. Ask in the same batch whether the user wants you to generate `.editorconfig`, `.vscode/extensions.json` and the formatter config (Prettier/Ruff/etc.) during scaffolding; skip the question when the stack has no formatter package to add. Do not create them without a yes.

## Brownfield
Before asking anything:
1. Inspect the repo layout, manifests (package.json, pyproject.toml, pom.xml, *.csproj, pubspec.yaml, go.mod, Cargo.toml, build.gradle.kts, Package.swift...), and code related to the request.
2. Read existing files in `plan/` (if any) to learn established architecture, naming, data model and decisions.
3. Only then ask about what is genuinely ambiguous. Do not ask what the code already answers; state what you found with `file:line`.

**New module inside an existing repo** (greenfield module, brownfield repo): the module gets its own folder (`<module>/` or the repo's existing layout for modules). Existing sibling modules are not touched, audited or refactored. Plans stay in the repo's `plan/`, numbered; when several plans exist, write requirement ids as `<plan number>:Rn` (for example `002:R3`). Put QA and docs output in `qa-artifacts/<module>/` and `docs/<module>/` (the `ai-workflow-suite` convention, stated here because it may not be installed).

## Proactive Advisor (always include)
End the clarification with a short section **Cố vấn chủ động / Proactive Advisor**:
- a cleaner or simpler solution than what the user described, if one exists;
- risks (security, scaling, data loss, scope creep, licensing);
- existing code/utilities that should be reused (cite `file:line`).

The Phase 1 HARD STOP (wait for the spec confirmation, then Spec Summary) is in SKILL.md.
