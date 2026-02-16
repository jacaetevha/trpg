import pytest
from combat import Combat
from characters import Warrior, Goblin, Orc
from items import HealthPotion, Sword, Staff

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

def test_consumable_removed_after_use():
    """Test that consumables are removed from inventory after use."""
    player = Warrior()
    player.inventory = [HealthPotion()]
    player.current_hp = 50
    monster = Goblin()
    combat = Combat(player, monster)

    assert len(player.inventory) == 1
    combat.use_item(0)
    assert len(player.inventory) == 0  # Consumable removed

def test_weapon_kept_after_use():
    """Test that weapons remain in inventory after use."""
    player = Warrior()
    initial_attack = player.attack_power
    player.inventory = [Sword()]
    player.equipped_weapon = None
    monster = Goblin()
    combat = Combat(player, monster)

    assert len(player.inventory) == 1
    combat.use_item(0)
    assert len(player.inventory) == 1  # Weapon kept
    assert player.attack_power == initial_attack + 10  # Sword effect applied

def test_weapon_replaces_previous_weapon():
    """Test that equipping a new weapon replaces the previous weapon's bonus."""
    player = Warrior()
    initial_attack = player.attack_power
    player.inventory = [Sword(), Staff()]
    player.equipped_weapon = None
    monster = Goblin()
    combat = Combat(player, monster)

    # Equip sword (+10 attack)
    combat.use_item(0)
    assert player.attack_power == initial_attack + 10
    assert player.equipped_weapon.name == "Sword"

    # Equip staff (+12 attack) - should replace sword, not stack
    combat.use_item(1)
    assert player.attack_power == initial_attack + 12  # Not +22!
    assert player.equipped_weapon.name == "Staff"
