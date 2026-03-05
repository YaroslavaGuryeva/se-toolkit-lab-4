"""Edge case and boundary value tests for the learning management service."""

import pytest
from app.models.interaction import InteractionLog
from app.routers.interactions import _filter_by_item_id


def _make_log(id: int, learner_id: int, item_id: int, kind: str = "attempt") -> InteractionLog:
    """Helper to create an InteractionLog for testing."""
    return InteractionLog(id=id, learner_id=learner_id, item_id=item_id, kind=kind)


# ===
# Test 1: Filter with non-existent item_id (boundary: returns empty list)
# ===


def test_filter_by_non_existent_item_id_returns_empty_list() -> None:
    """Test filtering by an item_id that doesn't exist in the list.

    This is a boundary case where the filter value is valid but doesn't match
    any interaction. Should return an empty list, not raise an error.
    """
    interactions = [_make_log(1, 1, 1), _make_log(2, 2, 2), _make_log(3, 3, 3)]

    # Filter by item_id=999 which doesn't exist
    result = _filter_by_item_id(interactions, item_id=999)

    assert result == []
    assert len(result) == 0


# ===
# Test 2: Filter with negative item_id (boundary: negative values)
# ===


def test_filter_by_negative_item_id_returns_empty_list() -> None:
    """Test filtering by a negative item_id.

    Negative IDs are boundary values that should not match any valid
    interaction since database IDs are positive integers.
    """
    interactions = [_make_log(1, 1, 1), _make_log(2, 2, 2)]

    result = _filter_by_item_id(interactions, item_id=-1)

    assert result == []


# ===
# Test 3: Filter with zero item_id (boundary: zero value)
# ===


def test_filter_by_zero_item_id_returns_empty_list() -> None:
    """Test filtering by item_id=0.

    Zero is a boundary value between negative and positive integers.
    Since valid IDs start at 1, this should return an empty list.
    """
    interactions = [_make_log(1, 1, 1), _make_log(2, 2, 2)]

    result = _filter_by_item_id(interactions, item_id=0)

    assert result == []
