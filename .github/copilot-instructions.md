# Sovereign_TUI Project Structure (Python/Textual)

> Goal: Create a robust, immersive Terminal User Interface (TUI) for a Kingdom Management Simulation.
>
> Workflow: We work on a Private Repository (allowing "dirty" commits, internal docs, and AI prompts). We release to a Public Repository (clean code only) via a specific script.

> **🎨 Design Architect:** The Single Source of Truth for UI/UX (TUI Layouts, Borders, Colors) is located at `.documentation/ui/design-system.md`.

---

## 🚨 CRITICAL RULES

1. **Language:** All code comments, documentation, and commit messages must be in **English**.

2. **Dual-Repo Awareness:**

   - **Private Repo:** Contains `documentation/`, `scripts/`, `prototypes/` and AI-related files.
   - **Public Repo:** Clean production code only. Never reference private files in the public build process.

3. **TUI Compatibility:**
   - Use `textual` as the main framework.
   - Ensure all layouts are responsive (terminal resize events).
   - No `print()` calls in production; use the `logging` module or the in-app log widget.

---

## 📂 PROJECT STRUCTURE

```text
sovereign-root/
├── app/                          # ✅ Source Code (Public)
│   ├── widgets/                  # Reusable UI Components (StatsPanel, MapViewer)
│   ├── screens/                  # Full screen views (GameScreen, MenuScreen)
│   ├── engine/                   # Game Logic (Economy, Events, Simulation)
│   │   ├── economy.py
│   │   └── events.py
│   ├── tcss/                     # Textual CSS (Styles)
│   │   └── main.tcss
│   ├── utils/                    # Shared utilities (Random generators, Formatters)
│   ├── assets/                   # Static Data (Narrative text, JSON configs)
│   └── main.py                   # Entry Point
├── documentation/                # 🔒 PRIVATE ONLY (Docs, AI Prompts, Lore)
│   ├── ui/
│   │   └── design-system.md      # 🎨 TUI DESIGN REFERENCE (Colors, Borders)
│   ├── mechanics.md              # Game Rules & Math
│   └── ai-context/               # Context files for LLMs
├── scripts/                      # 🔒 PRIVATE ONLY (Release scripts)
│   └── release-public.sh         # The bridge between Private & Public
├── pyproject.toml                # Dependencies (Poetry/Pip)
├── README.md
└── .gitignore
```

---

## 🚫 FORBIDDEN PATTERNS

### 1\) No Private Info in `app/`

Never put sensitive documentation, passwords, or "dirty" notes inside the `app/` folder. Everything in `app/` will eventually be public.

### 2\) Logic/UI Separation

Do not mix Game Engine logic inside UI Widgets.

- ❌ Calculating inflation inside `StatsPanel.py`
- ✅ `StatsPanel.py` only displays data fetched from `engine/economy.py`

### 3\) Hardcoded Values

Avoid magic numbers. Use constants or configuration files.

- ❌ `if gold > 1000:`
- ✅ `if gold > ECONOMY_CONSTANTS.WEALTH_THRESHOLD:`

---

## 🛠 WORKFLOW & RELEASE STRATEGY

### The Concept

We work in the **Private Repo**. When ready to ship, we use the `release-public.sh` script. This script acts as a filter:

1.  It creates a temporary clean branch.
2.  It **deletes** excluded folders (`documentation/`, `scripts/`, `prototypes/`).
3.  It flattens the history into a single "Release" commit.
4.  It force-pushes to the **Public Repo**.

### Key Files to Ignore (in Public)

The release script must verify these files are **removed** before pushing:

- `documentation/` (contains AI instructions and Lore bibles)
- `scripts/` (contains the release mechanism itself)
- `.env` (if used for local dev)

---

## 🧭 CODING CONVENTIONS

### 1\) Comments & Language

- **English ONLY.**
- Be concise. Explain _why_, not _how_.

### 2\) Python & Type Hinting

- Use **Type Hints** for all function arguments and return types.
- Use Python 3.11+ features (match/case is allowed).

<!-- end list -->

```python
# ✅ Good Example
def calculate_tax(population: int, tax_rate: float) -> int:
    """Calculates total tax revenue based on current population."""
    return int(population * tax_rate)
```

### 3\) Textual (TUI) Implementation

- Always refer to `documentation/ui/design-system.md` for border styles (heavy, round, ascii) and color palettes.
- Keep CSS in `.tcss` files, avoid inline styles in Python unless dynamic.

<!-- end list -->

```python
# ✅ Good Widget Structure
class GoldDisplay(Static):
    """A widget to display current gold treasury."""

    gold_amount = reactive(0) # Textual reactive property

    def watch_gold_amount(self, old_val: int, new_val: int) -> None:
        self.update(f"💰 Gold: {new_val}")
```

---

## 🧪 TESTING & QUALITY

1.  **Linting:** Run `ruff check .` or `pylint` before committing.
2.  **Type Check:** `mypy app/` must pass.
3.  **Sanity Check:** Ensure no debug `print()` statements remain.

---

## 📝 DOCS MANAGEMENT

- **Game Mechanics:** `documentation/mechanics.md`
- **UI/UX:** `documentation/ui/design-system.md`
- **Lore/Story:** `documentation/lore.md`

> **Remember:** The public repo sees only the _game_, not the _design process_.
