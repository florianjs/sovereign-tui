# 🎨 Design System: Sovereign_TUI

> **Philosophy:** "Data Density with Breathing Room."
> The interface should feel like a sophisticated dashboard for a ruler. It prioritizes keyboard navigation, clear data hierarchy, and a dark, high-contrast aesthetic.

---

## 1. Color Palette (Theme: "Nordic Command")

We use a cool, dark palette to reduce eye strain during long sessions. Colors are defined as CSS variables for use in `.tcss` files.

### Base Colors

| Role             | Variable      | Hex       | Usage                                    |
| :--------------- | :------------ | :-------- | :--------------------------------------- |
| **Background**   | `$bg-main`    | `#1e1e2e` | Main application background (Deep Slate) |
| **Surface**      | `$bg-surface` | `#313244` | Panels, Modals, Cards                    |
| **Text Primary** | `$text-main`  | `#cdd6f4` | Main content                             |
| **Text Muted**   | `$text-muted` | `#a6adc8` | Labels, secondary info                   |

### Functional Colors (Semantic)

| Role                  | Variable   | Hex       | Usage                                   |
| :-------------------- | :--------- | :-------- | :-------------------------------------- |
| **Success / Growth**  | `$success` | `#a6e3a1` | Positive cash flow, high health (Green) |
| **Warning / Risk**    | `$warning` | `#f9e2af` | Low food, unrest rising (Yellow)        |
| **Danger / Critical** | `$error`   | `#f38ba8` | War, famine, errors (Red)               |
| **Info / Magic**      | `$accent`  | `#89b4fa` | Focus states, cursor, magic (Blue)      |
| **Gold / Wealth**     | `$gold`    | `#fab387` | Treasury, valuable resources (Orange)   |

---

## 2. Typography & Iconography

Since we cannot control the user's terminal font, we rely on **Unicode Symbols** to convey meaning visually.

### Icons (Nerd Fonts Recommended)

Use these symbols consistently to save horizontal space.

- **Resources:**
  - Gold: `🪙` or `💰`
  - Food: `🌾` or `🍞`
  - Wood/Stone: `🪵` / `🪨`
  - Population: `👥`
- **System:**
  - Settings: `⚙️`
  - Save: `💾`
  - Locked: `🔒`
  - Warning: `⚠️`

### Text Hierarchy

- **Headers:** Uppercase, Bold, Accent Color.
- **Labels:** Title Case, Muted Color.
- **Values:** Monospace numerals for alignment.

---

## 3. Borders & Spacing

To achieve the "clean" r/CLI look, spacing is key. Never let text touch the border.

### Border Styles (Textual)

- **Main Panels:** `border: heavy $accent;` (Thick lines for major sections)
- **Inner Widgets:** `border: round $text-muted;` (Softer corners for content)
- **Modals/Popups:** `border: double $error;` (Demands attention)

### Spacing Guidelines

- **Padding:** Minimum `1 2` (1 line vertical, 2 chars horizontal) inside containers.
- **Margins:** `1` between major panels.

---

## 4. UI Components (TCSS Reference)

Standardized Textual CSS classes to use in `main.tcss`.

### Buttons (`.btn`)

Buttons should feel tactile.

```css
Button {
  background: $bg-surface;
  color: $text-main;
  border: tall $bg-surface;
  height: 3;
  min-width: 15;
}

Button:hover {
  background: $accent;
  color: $bg-main;
  border: tall $accent;
}
```
