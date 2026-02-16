import pytest
from characters import Character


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
