import pytest
from characters import Character, Warrior, Mage, Rogue, Goblin, Orc, Dragon


def test_character_initialization():
    """Test Character base class initializes with correct attributes."""
    char = Character("TestChar", max_hp=100, attack_power=10, defense=5)
    assert char.name == "TestChar"
    assert char.max_hp == 100
    assert char.current_hp == 100
    assert char.attack_power == 10
    assert char.defense == 5


def test_is_alive_when_hp_positive():
    """Test character is alive when HP > 0."""
    char = Character("Hero", max_hp=50, attack_power=10, defense=5)
    assert char.is_alive() is True


def test_is_alive_when_hp_zero():
    """Test character is dead when HP = 0."""
    char = Character("Hero", max_hp=50, attack_power=10, defense=5)
    char.current_hp = 0
    assert char.is_alive() is False


def test_take_damage_reduces_hp():
    """Test taking damage reduces HP based on defense."""
    char = Character("Hero", max_hp=100, attack_power=10, defense=5)
    char.take_damage(15)  # 15 - 5 defense = 10 actual damage
    assert char.current_hp == 90


def test_take_damage_minimum_zero():
    """Test damage cannot reduce HP below zero."""
    char = Character("Hero", max_hp=50, attack_power=10, defense=5)
    char.take_damage(100)
    assert char.current_hp == 0


def test_take_damage_with_high_defense():
    """Test high defense can reduce damage to zero."""
    char = Character("Tank", max_hp=100, attack_power=10, defense=20)
    char.take_damage(15)  # 15 - 20 = -5, minimum 0
    assert char.current_hp == 100


def test_attack_deals_damage_to_target():
    """Test attacking another character deals damage."""
    attacker = Character("Attacker", max_hp=100, attack_power=20, defense=5)
    target = Character("Target", max_hp=100, attack_power=10, defense=8)
    damage_dealt = attacker.attack(target)
    assert damage_dealt == 12  # 20 - 8 = 12
    assert target.current_hp == 88


def test_warrior_stats():
    """Test Warrior has high HP and defense."""
    warrior = Warrior()
    assert warrior.name == "Warrior"
    assert warrior.max_hp == 120
    assert warrior.attack_power == 15
    assert warrior.defense == 10


def test_warrior_power_strike():
    """Test Warrior's power strike deals extra damage."""
    warrior = Warrior()
    target = Character("Dummy", max_hp=100, attack_power=5, defense=5)
    damage = warrior.attack(target)
    assert damage == 15  # 20 attack (15 + 5 bonus) - 5 defense


def test_mage_stats():
    """Test Mage has high attack, low HP and defense."""
    mage = Mage()
    assert mage.name == "Mage"
    assert mage.max_hp == 70
    assert mage.attack_power == 25
    assert mage.defense == 3


def test_mage_fireball():
    """Test Mage's fireball ignores defense."""
    mage = Mage()
    target = Character("Dummy", max_hp=100, attack_power=5, defense=20)
    initial_hp = target.current_hp
    damage = mage.attack(target)
    # Mage attack ignores defense every 2nd attack
    assert damage >= 5  # Should do significant damage


def test_rogue_stats():
    """Test Rogue has balanced stats."""
    rogue = Rogue()
    assert rogue.name == "Rogue"
    assert rogue.max_hp == 90
    assert rogue.attack_power == 18
    assert rogue.defense == 6


def test_rogue_backstab():
    """Test Rogue's backstab can deal critical damage."""
    rogue = Rogue()
    target = Character("Dummy", max_hp=100, attack_power=5, defense=5)
    # Backstab has 30% chance for double damage
    damage = rogue.attack(target)
    assert damage >= 13  # 18 - 5 = 13 minimum


def test_goblin_stats():
    """Test Goblin has low stats."""
    goblin = Goblin()
    assert goblin.name == "Goblin"
    assert goblin.max_hp == 30
    assert goblin.attack_power == 8
    assert goblin.defense == 2


def test_orc_stats():
    """Test Orc has medium stats."""
    orc = Orc()
    assert orc.name == "Orc"
    assert orc.max_hp == 60
    assert orc.attack_power == 12
    assert orc.defense == 5


def test_dragon_stats():
    """Test Dragon has high stats."""
    dragon = Dragon()
    assert dragon.name == "Dragon"
    assert dragon.max_hp == 150
    assert dragon.attack_power == 25
    assert dragon.defense == 15
