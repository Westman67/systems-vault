# Systems Vault location

The medical content and Git repository are in the child directory `Systems Vault/`.

For Systems Vault work, read `Systems Vault/AGENTS.md` (Codex) or `Systems Vault/CLAUDE.md` (Claude) and use its project-local skills. Resolve absolute filesystem paths against that content root, not this enclosing directory. Do not create a second set of system folders here.

This enclosing directory may still be the registered open Obsidian vault. Verify live app state before CLI/API operations and use the actual registered vault name and exact app-relative paths. If this outer vault is active, those paths begin `Systems Vault/`. Do not move the repository or rewrite its internal links merely to compensate; opening the nested directory as its own Obsidian vault is a separate user action.
