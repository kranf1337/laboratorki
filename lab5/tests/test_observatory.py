from observatory import add_part, has_all, move, get_long_parts, DOME, LIBRARY

def test_add_part():
    parts = set()
    add_part(parts, "lens")
    assert parts == {"lens"}

def test_has_all():
    parts = {"lens", "gear"}
    needed = {"lens", "gear"}
    assert has_all(parts, needed) is True
    
    parts_incomplete = {"lens"}
    assert has_all(parts_incomplete, needed) is False

def test_move():
    assert move(DOME, LIBRARY, silent=True) == LIBRARY
    assert move(DOME, "mechanic", silent=True) == DOME

def test_parts_long():
    parts = {"lens", "gear", "ab", "cde"}
    result = get_long_parts(parts)
    assert len(result) == 2
    assert sorted(result) == ["gear", "lens"]
