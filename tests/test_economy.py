"""Tests for the economy engine."""

import pytest

from app.engine.economy import (
    ECONOMY_CONSTANTS,
    Treasury,
    calculate_tax,
)


class TestTreasury:
    """Tests for the Treasury class."""

    def test_initial_gold(self) -> None:
        """Test that treasury starts with default gold."""
        treasury = Treasury()
        assert treasury.gold == 100

    def test_add_gold(self) -> None:
        """Test adding gold to treasury."""
        treasury = Treasury(gold=100)
        treasury.add_gold(50)
        assert treasury.gold == 150
        assert len(treasury.income_history) == 1

    def test_add_negative_gold_ignored(self) -> None:
        """Test that negative amounts are ignored."""
        treasury = Treasury(gold=100)
        treasury.add_gold(-50)
        assert treasury.gold == 100
        assert len(treasury.income_history) == 0

    def test_spend_gold_success(self) -> None:
        """Test successful gold spending."""
        treasury = Treasury(gold=100)
        result = treasury.spend_gold(50)
        assert result is True
        assert treasury.gold == 50
        assert len(treasury.expense_history) == 1

    def test_spend_gold_insufficient_funds(self) -> None:
        """Test spending more than available."""
        treasury = Treasury(gold=50)
        result = treasury.spend_gold(100)
        assert result is False
        assert treasury.gold == 50

    def test_is_wealthy(self) -> None:
        """Test wealth threshold check."""
        poor_treasury = Treasury(gold=500)
        rich_treasury = Treasury(gold=2000)

        assert poor_treasury.is_wealthy is False
        assert rich_treasury.is_wealthy is True


class TestCalculateTax:
    """Tests for the calculate_tax function."""

    def test_basic_calculation(self) -> None:
        """Test basic tax calculation."""
        result = calculate_tax(1000, 0.1)
        assert result == 100

    def test_rate_clamped_to_max(self) -> None:
        """Test that rate is clamped to maximum."""
        result = calculate_tax(1000, 1.0)  # 100% rate
        expected = int(1000 * ECONOMY_CONSTANTS.MAX_TAX_RATE)
        assert result == expected

    def test_rate_clamped_to_min(self) -> None:
        """Test that rate is clamped to minimum."""
        result = calculate_tax(1000, 0.0)  # 0% rate
        expected = int(1000 * ECONOMY_CONSTANTS.MIN_TAX_RATE)
        assert result == expected
