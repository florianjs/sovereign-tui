"""Economy engine for the kingdom simulation."""

from dataclasses import dataclass, field
from typing import Final


# Economy constants
class EconomyConstants:
    """Constants for economic calculations."""

    WEALTH_THRESHOLD: Final[int] = 1000
    BASE_TAX_RATE: Final[float] = 0.1
    MAX_TAX_RATE: Final[float] = 0.5
    MIN_TAX_RATE: Final[float] = 0.01
    INFLATION_RATE: Final[float] = 0.02


ECONOMY_CONSTANTS = EconomyConstants()


@dataclass
class Treasury:
    """Represents the kingdom's treasury."""

    gold: int = 100
    income_history: list[int] = field(default_factory=list)
    expense_history: list[int] = field(default_factory=list)

    def add_gold(self, amount: int) -> None:
        """Add gold to the treasury."""
        if amount > 0:
            self.gold += amount
            self.income_history.append(amount)

    def spend_gold(self, amount: int) -> bool:
        """
        Spend gold from the treasury.

        Returns True if the transaction was successful, False otherwise.
        """
        if amount > 0 and self.gold >= amount:
            self.gold -= amount
            self.expense_history.append(amount)
            return True
        return False

    @property
    def is_wealthy(self) -> bool:
        """Check if the kingdom is considered wealthy."""
        return self.gold > ECONOMY_CONSTANTS.WEALTH_THRESHOLD


def calculate_tax(population: int, tax_rate: float) -> int:
    """
    Calculate total tax revenue based on current population.

    Args:
        population: The current population count.
        tax_rate: The tax rate (between MIN_TAX_RATE and MAX_TAX_RATE).

    Returns:
        The calculated tax revenue as an integer.
    """
    clamped_rate = max(
        ECONOMY_CONSTANTS.MIN_TAX_RATE,
        min(tax_rate, ECONOMY_CONSTANTS.MAX_TAX_RATE),
    )
    return int(population * clamped_rate)
