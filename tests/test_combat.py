import pytest
from combat import Combat
from characters import Warrior, Goblin, Orc
from items import HealthPotion

def test_combat_initialization():
    player = Warrior()
    monster = Goblin()
    combat = Combat(player, monster)
    assert combat.player == player
    assert combat.monster == monster
    assert combat.is_active is True

def test_combat_ends_when_monster_dies():
    player = Warrior()
    monster = Goblin()
    monster.current_hp = 1
    combat = Combat(player, monster)
    combat.player_attack()
    assert combat.is_active is False

def test_combat_ends_when_player_dies():
    player = Warrior()
    player.current_hp = 1
    monster = Goblin()
    combat = Combat(player, monster)
    monster.attack_power = 50
    combat.player_attack()
    if player.is_alive():
        combat.monster_attack()
    assert not player.is_alive()
    assert combat.is_active is False

def test_player_attack_reduces_monster_hp():
    player = Warrior()
    monster = Goblin()
    initial_hp = monster.current_hp
    combat = Combat(player, monster)
    damage = combat.player_attack()
    assert monster.current_hp < initial_hp
    assert damage > 0

def test_monster_attack_reduces_player_hp():
    player = Warrior()
    monster = Orc()
    initial_hp = player.current_hp
    combat = Combat(player, monster)
    damage = combat.monster_attack()
    assert player.current_hp < initial_hp

def test_use_item_in_combat():
    player = Warrior()
    player.inventory = [HealthPotion()]
    player.current_hp = 50
    monster = Goblin()
    combat = Combat(player, monster)
    combat.use_item(0)
    assert player.current_hp == 80

def test_use_item_invalid_index():
    player = Warrior()
    player.inventory = []
    monster = Goblin()
    combat = Combat(player, monster)
    result = combat.use_item(0)
    assert result is False
