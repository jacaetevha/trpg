"""Tests for the map display system."""
import pytest
from map_display import MapDisplay, display_map
from rooms import EmptyRoom, MonsterRoom, TreasureRoom, BossRoom
from characters import Goblin, Dragon
from items import Sword, HealthPotion


def test_map_display_initialization():
    """Test that MapDisplay initializes correctly."""
    room = EmptyRoom("test room")
    map_display = MapDisplay(room)
    assert map_display.current_room == room
    assert map_display.grid is not None


def test_map_display_single_room():
    """Test map display with just the current room."""
    room = EmptyRoom("entrance")
    map_display = MapDisplay(room)
    map_display.build_map()

    # Current room should be at center
    assert map_display.grid[map_display.CENTER][map_display.CENTER] == room


def test_map_display_connected_rooms():
    """Test map display with connected rooms."""
    room1 = EmptyRoom("room 1")
    room2 = EmptyRoom("room 2")
    room3 = EmptyRoom("room 3")

    room1.add_exit("north", room2)
    room1.add_exit("east", room3)

    map_display = MapDisplay(room1)
    map_display.build_map()

    # Room1 should be at center
    assert map_display.grid[map_display.CENTER][map_display.CENTER] == room1
    # Room2 should be north (y-1) of center
    assert map_display.grid[map_display.CENTER - 1][map_display.CENTER] == room2
    # Room3 should be east (x+1) of center
    assert map_display.grid[map_display.CENTER][map_display.CENTER + 1] == room3


def test_map_display_two_levels_deep():
    """Test map display explores 2 levels deep."""
    room1 = EmptyRoom("room 1")
    room2 = EmptyRoom("room 2")
    room3 = EmptyRoom("room 3")

    room1.add_exit("north", room2)
    room2.add_exit("north", room3)

    map_display = MapDisplay(room1)
    map_display.build_map()

    # All three rooms should be in the grid
    assert map_display.grid[map_display.CENTER][map_display.CENTER] == room1
    assert map_display.grid[map_display.CENTER - 1][map_display.CENTER] == room2
    assert map_display.grid[map_display.CENTER - 2][map_display.CENTER] == room3


def test_map_display_render():
    """Test that map renders without errors."""
    room1 = EmptyRoom("room 1")
    room2 = EmptyRoom("room 2")
    room1.add_exit("north", room2)

    map_display = MapDisplay(room1)
    map_display.build_map()
    output = map_display.render()

    assert isinstance(output, str)
    assert "DUNGEON MAP" in output
    assert "YOU" in output


def test_map_display_room_types():
    """Test that different room types display correctly."""
    current = EmptyRoom("current")
    monster_room = MonsterRoom("monster", Goblin())
    treasure_room = TreasureRoom("treasure", Sword())
    boss_room = BossRoom("boss", Dragon())

    current.add_exit("north", monster_room)
    current.add_exit("east", treasure_room)
    current.add_exit("south", boss_room)

    map_display = MapDisplay(current)
    map_display.build_map()
    output = map_display.render()

    # Check that different room types appear in output (with Unicode symbols)
    assert "⚔" in output   # Monster/boss room symbol
    assert "◆" in output   # Treasure room symbol
    assert "☠" in output   # Boss room symbol


def test_display_map_function():
    """Test the display_map convenience function."""
    room = EmptyRoom("test room")
    output = display_map(room)

    assert isinstance(output, str)
    assert "DUNGEON MAP" in output
    assert "YOU" in output


def test_map_display_cleared_monster_room():
    """Test that cleared monster rooms display correctly."""
    current = EmptyRoom("current")
    monster_room = MonsterRoom("monster", Goblin())
    monster_room.cleared = True

    current.add_exit("north", monster_room)

    map_display = MapDisplay(current)
    map_display.build_map()
    output = map_display.render()

    assert "✓" in output  # Cleared room has checkmark symbol


def test_map_display_looted_treasure_room():
    """Test that looted treasure rooms display correctly."""
    current = EmptyRoom("current")
    treasure_room = TreasureRoom("treasure", HealthPotion())
    treasure_room.looted = True

    current.add_exit("north", treasure_room)

    map_display = MapDisplay(current)
    map_display.build_map()
    output = map_display.render()

    assert "○" in output  # Looted room has empty circle symbol
