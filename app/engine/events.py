"""Event system for the kingdom simulation."""

import random
from dataclasses import dataclass
from enum import Enum, auto
from typing import Callable


class EventType(Enum):
    """Types of events that can occur in the kingdom."""

    ECONOMIC = auto()
    MILITARY = auto()
    SOCIAL = auto()
    NATURAL = auto()
    DIPLOMATIC = auto()


class EventSeverity(Enum):
    """Severity levels for events."""

    MINOR = auto()
    MODERATE = auto()
    MAJOR = auto()
    CATASTROPHIC = auto()


@dataclass
class GameEvent:
    """Represents an event in the game."""

    name: str
    description: str
    event_type: EventType
    severity: EventSeverity
    effect: Callable[[], None] | None = None

    def trigger(self) -> str:
        """
        Trigger the event and apply its effects.

        Returns:
            A message describing what happened.
        """
        if self.effect:
            self.effect()
        return f"[{self.severity.name}] {self.name}: {self.description}"


class EventManager:
    """Manages game events and their occurrence."""

    def __init__(self) -> None:
        """Initialize the event manager."""
        self._events: list[GameEvent] = []
        self._event_history: list[GameEvent] = []

    def register_event(self, event: GameEvent) -> None:
        """Register a new event that can occur."""
        self._events.append(event)

    def trigger_random_event(self) -> GameEvent | None:
        """
        Trigger a random event from the registered events.

        Returns:
            The triggered event, or None if no events are registered.
        """
        if not self._events:
            return None

        event = random.choice(self._events)
        self._event_history.append(event)
        return event

    @property
    def history(self) -> list[GameEvent]:
        """Get the history of triggered events."""
        return self._event_history.copy()
