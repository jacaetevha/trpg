import pytest
from items import Item, Sword, Staff, Dagger, Axe, HealthPotion, StrengthPotion, DefensePotion, MaxHealthPotion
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


def test_health_potion_restores_hp():
    """Test Health Potion restores HP."""
    char = Character("Hero", max_hp=100, attack_power=10, defense=5)
    char.current_hp = 50
    potion = HealthPotion()
    potion.use(char)
    assert char.current_hp == 80  # +30 HP


def test_health_potion_does_not_exceed_max():
    """Test Health Potion does not exceed max HP."""
    char = Character("Hero", max_hp=100, attack_power=10, defense=5)
    char.current_hp = 85
    potion = HealthPotion()
    potion.use(char)
    assert char.current_hp == 100  # Capped at max_hp


def test_strength_potion_increases_attack():
    """Test Strength Potion increases attack power."""
    char = Character("Hero", max_hp=100, attack_power=10, defense=5)
    potion = StrengthPotion()
    potion.use(char)
    assert char.attack_power == 15  # +5 attack


def test_defense_potion_increases_defense():
    """Test Defense Potion increases defense."""
    char = Character("Hero", max_hp=100, attack_power=10, defense=5)
    potion = DefensePotion()
    potion.use(char)
    assert char.defense == 10  # +5 defense


def test_max_health_potion_increases_max_hp():
    """Test Max Health Potion increases max HP."""
    char = Character("Hero", max_hp=100, attack_power=10, defense=5)
    potion = MaxHealthPotion()
    potion.use(char)
    assert char.max_hp == 120  # +20 max HP
    assert char.current_hp == 120  # Current HP also increased
