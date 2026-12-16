<!-- Guidance for AI coding agents. Patterns adopted (written fresh, not copied):
     - authority/boundaries + progressive disclosure: agentskills/agentskills (Apache-2.0) AGENTS.md, commit 83021e2be457a9b6679148719c1f6074f0ad975e
     - nested AGENTS.md, closest file wins: code-yeongyu/pi-nested-agents-md (MIT), commit 2b2652f0123b36450150e9a653f4f23ed9223228
     See CREDITS.md. -->
# AGENTS.md — residual-reflection

Small stdlib Python scripts that reflect values against a measured scope, plus a Lean 4 sketch (`GeometricReflection.lean`).

## Authority
- The scripts and the Lean file are authoritative. `README.md` is a one-line summary.
- `GeometricReflection.lean` is a sketch. It compiles, but two declarations use `sorry`. Don't call it proved or kernel-checked until those are gone.
- If a subfolder ever gets its own `AGENTS.md`, read it as well (closest file wins).

## Commands
All of these were run on 2026-12-15 CT, and every one exited 0.

| Purpose | Command | Exit |
|---|---|---|
| Run the scope reflector | `python3 reflect.py` | 0 |
| Run the certainty reflector | `python3 certainty_reflect.py` | 0 |
| Syntax check | `python3 -m py_compile reflect.py certainty_reflect.py` | 0 |
| Elaborate the Lean sketch (Lean 4.24.0) | `lean GeometricReflection.lean` | 0 (2 `sorry` warnings) |

## Before you commit
1. Run every command above. Each one should exit 0.
2. If you change the Lean file, report the `sorry` count. A rise is a regression. Dropping to 0 is the only thing that justifies the word "proved".
3. Don't commit `__pycache__/`.

## Rules
- Never open, read, or commit `.env` files or any file named `SECRETS.md`. No secrets.
- Values in `SCOPE` are historical measurements. Don't edit them to make an output look better.
- Keep claims measured, and label figures EXACT, CLOSE, WRONG, or NOT CHECKABLE.
