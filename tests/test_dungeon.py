import pytest
from dungeon import Dungeon
from rooms import BossRoom

def test_dungeon_initialization():
    dungeon = Dungeon()
    assert dungeon.entrance is not None
    assert dungeon.current_room is not None
    assert dungeon.current_room == dungeon.entrance

def test_dungeon_has_minimum_rooms():
    dungeon = Dungeon()
    # Count reachable rooms via BFS
    visited = set()
    to_visit = [dungeon.entrance]
    while to_visit:
        room = to_visit.pop()
        if room in visited:
            continue
        visited.add(room)
        for exit_room in room.exits.values():
            if exit_room not in visited:
                to_visit.append(exit_room)
    assert len(visited) >= 8

def test_dungeon_move_valid_direction():
    dungeon = Dungeon()
    initial_room = dungeon.current_room
    if dungeon.current_room.exits:
        direction = list(dungeon.current_room.exits.keys())[0]
        result = dungeon.move(direction)
        assert result is True
        assert dungeon.current_room != initial_room

def test_dungeon_move_invalid_direction():
    dungeon = Dungeon()
    result = dungeon.move("invalid")
    assert result is False

def test_dungeon_has_boss_room():
    dungeon = Dungeon()
    # Find all rooms
    visited = set()
    to_visit = [dungeon.entrance]
    while to_visit:
        room = to_visit.pop()
        if room in visited:
            continue
        visited.add(room)
        for exit_room in room.exits.values():
            if exit_room not in visited:
                to_visit.append(exit_room)
    has_boss = any(isinstance(room, BossRoom) for room in visited)
    assert has_boss is True
