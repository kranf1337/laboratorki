# -*- coding: utf-8 -*-
import pytest
from observatory import (
    get_collected,
    get_missing,
    available_objects,
    final_readiness,
    ALL_DETAILS,
    REQUIRED_DETAILS,
    DOME,
    LIBRARY,
    BASEMENT,
    MECHANIC,
)


@pytest.mark.parametrize("inventory, expected", [
    (set(), []),
    ({"lens"}, ["lens"]),
    ({"lens", "gear"}, ["lens", "gear"]),
])
def test_collected(inventory, expected):
    assert get_collected(ALL_DETAILS, inventory) == expected


@pytest.mark.parametrize("inventory, expected", [
    (set(), ["lens", "gear"]),
    ({"lens"}, ["gear"]),
    ({"lens", "gear"}, []),
])
def test_missing(inventory, expected):
    missing = get_missing(REQUIRED_DETAILS, inventory)
    assert missing == expected
    assert not set(missing) & inventory


@pytest.mark.parametrize("room, expected", [
    (DOME, ["telescope", "broken_mechanism"]),
    (LIBRARY, ["books", "lens"]),
    (BASEMENT, ["boxes", "gear"]),
    (MECHANIC, ["workbench", "mechanism"]),
    ("unknown", []),
])
def test_available_objects(room, expected):
    assert list(available_objects(room)) == expected


@pytest.mark.parametrize("inventory, dome_status, room, expected", [
    (set(), "closed", LIBRARY, []),
    ({"lens"}, "closed", LIBRARY, []),
    ({"lens", "gear"}, "closed", LIBRARY, ["all_details_collected"]),
    ({"lens", "gear"}, "closed", MECHANIC, ["all_details_collected", "in_mechanic"]),
    ({"lens", "gear"}, "fixed", MECHANIC, ["all_details_collected", "dome_fixed", "in_mechanic"]),
])
def test_final_readiness(inventory, dome_status, room, expected):
    assert list(final_readiness(inventory, dome_status, room)) == expected
