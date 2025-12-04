# This is a WIP

# 👑 Sovereign TUI

A robust, immersive Terminal User Interface (TUI) for a **Kingdom Management Simulation**.

Built with [Textual](https://textual.textualize.io/) for a rich, responsive terminal experience.

---

## ✨ Features

- 🏰 **Kingdom Management** - Rule your realm through strategic decisions
- 📊 **Real-time Statistics** - Monitor your kingdom's economy, population, and resources
- 🗺️ **Interactive Map** - Explore and manage your territories
- 📜 **Dynamic Events** - React to random events that shape your kingdom's fate
- 🎨 **Beautiful TUI** - Fully responsive terminal interface with themes

---

## 🚀 Installation

### Prerequisites

- Python 3.11 or higher
- A terminal with Unicode support (recommended: iTerm2, Windows Terminal, Kitty)

### Install from source

```bash
# Clone the repository
git clone https://github.com/florianjs/sovereign-tui.git
cd sovereign-tui

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -e .
```

### Development installation

```bash
pip install -e ".[dev]"
```

---

## 🎮 Usage

```bash
# Run the game
sovereign

# Or directly with Python
python -m app.main
```

---

## 🛠️ Development

### Code Quality

```bash
# Linting
ruff check .

# Type checking
mypy app/

# Run tests
pytest
```

### Project Structure

```text
sovereign-tui/
├── app/                    # Source Code
│   ├── widgets/            # Reusable UI Components
│   ├── screens/            # Full screen views
│   ├── engine/             # Game Logic
│   ├── tcss/               # Textual CSS Styles
│   ├── utils/              # Shared utilities
│   ├── assets/             # Static Data
│   └── main.py             # Entry Point
├── tests/                  # Test suite
├── pyproject.toml          # Project configuration
└── README.md
```

---

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request
