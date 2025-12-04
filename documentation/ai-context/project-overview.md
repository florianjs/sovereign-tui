# Project Overview for AI Assistants

## What is Sovereign TUI?

A Terminal User Interface (TUI) game for kingdom management simulation, built with Python and Textual framework.

## Key Technologies

- **Python 3.11+** - Primary language
- **Textual** - TUI framework (async, CSS-like styling)
- **Rich** - Terminal formatting library

## Architecture

```
app/
├── main.py          # Entry point, App class
├── widgets/         # Reusable UI components
├── screens/         # Full screen views
├── engine/          # Game logic (NO UI code here)
│   ├── economy.py   # Treasury, taxes, trade
│   └── events.py    # Random event system
├── tcss/            # Textual CSS stylesheets
├── utils/           # Helper functions
└── assets/          # Static data (JSON, text)
```

## Important Patterns

1. **Separation of Concerns:** Engine logic must never import from widgets/screens
2. **Type Hints:** All functions must have full type annotations
3. **Reactive Properties:** Use Textual's `reactive` for state that updates UI
4. **English Only:** All code, comments, and docs in English

## Current State

- Basic app skeleton is complete
- Economy engine has Treasury and tax calculations
- Event system framework is ready
- UI design system is documented

## Next Steps

1. Implement the main game screen layout
2. Create StatsPanel widget
3. Add turn-based game loop
4. Implement save/load system
