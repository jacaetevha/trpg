import pytest
from game import Game
from characters import Warrior, Mage, Rogue
from rooms import BossRoom

def test_game_initialization():
    game = Game()
    assert game.player is None
    assert game.dungeon is not None
    assert game.running is False

def test_select_warrior():
    game = Game()
    game.select_character(1)
    assert isinstance(game.player, Warrior)

def test_select_mage():
    game = Game()
    game.select_character(2)
    assert isinstance(game.player, Mage)

def test_select_rogue():
    game = Game()
    game.select_character(3)
    assert isinstance(game.player, Rogue)

def test_player_has_inventory():
    game = Game()
    game.select_character(1)
    assert hasattr(game.player, 'inventory')
    assert game.player.inventory == []

def test_check_win_condition_boss_defeated():
    game = Game()
    game.select_character(1)
    # Find boss room
    visited = set()
    to_visit = [game.dungeon.entrance]
    boss_room = None
    while to_visit:
        room = to_visit.pop()
        if room in visited:
            continue
        visited.add(room)
        if isinstance(room, BossRoom):
            boss_room = room
            break
        for exit_room in room.exits.values():
            if exit_room not in visited:
                to_visit.append(exit_room)
    if boss_room:
        boss_room.boss.current_hp = 0
        boss_room.cleared = True
        game.dungeon.current_room = boss_room
        assert game.check_win_condition() is True
