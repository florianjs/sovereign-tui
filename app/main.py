"""Entry point for Sovereign TUI application."""

from textual.app import App, ComposeResult
from textual.widgets import Footer, Header, Static


class WelcomeWidget(Static):
    """Welcome screen widget."""

    def compose(self) -> ComposeResult:
        """Create child widgets."""
        yield Static(
            """
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║                    👑 SOVEREIGN TUI 👑                    ║
║                                                           ║
║            A Kingdom Management Simulation                ║
║                                                           ║
║                   Press [Q] to quit                       ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
            """,
            id="welcome-banner",
        )


class SovereignApp(App[None]):
    """The main Sovereign TUI application."""

    TITLE = "Sovereign TUI"
    SUB_TITLE = "Kingdom Management Simulation"
    CSS_PATH = "tcss/main.tcss"

    BINDINGS = [
        ("q", "quit", "Quit"),
        ("d", "toggle_dark", "Toggle Dark Mode"),
    ]

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()
        yield WelcomeWidget()
        yield Footer()

    def action_toggle_dark(self) -> None:
        """Toggle dark mode."""
        self.dark = not self.dark


def main() -> None:
    """Run the Sovereign TUI application."""
    app = SovereignApp()
    app.run()


if __name__ == "__main__":
    main()
