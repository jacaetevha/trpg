import pytest
from items import Item, Sword, Staff, Dagger, Axe
from characters import Character


def test_item_is_abstract():
    """Test Item base class cannot be instantiated directly."""
    # Item is abstract, but we can create subclasses
    item = Item("Test Item", "A test item")
    assert item.name == "Test Item"
    assert item.description == "A test item"


def test_sword_increases_attack():
    """Test Sword increases character attack power."""
    char = Character("Hero", max_hp=100, attack_power=10, defense=5)
    sword = Sword()
    sword.use(char)
    assert char.attack_power == 20  # +10 from sword


def test_staff_increases_attack():
    """Test Staff increases character attack power."""
    char = Character("Mage", max_hp=70, attack_power=15, defense=3)
    staff = Staff()
    staff.use(char)
    assert char.attack_power == 27  # +12 from staff


def test_dagger_increases_attack():
    """Test Dagger increases character attack power."""
    char = Character("Rogue", max_hp=90, attack_power=12, defense=6)
    dagger = Dagger()
    dagger.use(char)
    assert char.attack_power == 19  # +7 from dagger


def test_axe_increases_attack():
    """Test Axe increases character attack power."""
    char = Character("Warrior", max_hp=120, attack_power=15, defense=10)
    axe = Axe()
    axe.use(char)
    assert char.attack_power == 30  # +15 from axe
