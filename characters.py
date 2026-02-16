"""Character classes for the dungeon crawler game.

This module contains the Character base class and all player and monster classes.
"""

import random


class Character:
    """Base class for all characters (players and monsters).

    Attributes:
        name (str): The character's name
        max_hp (int): Maximum hit points
        current_hp (int): Current hit points
        attack_power (int): Base attack damage
        defense (int): Damage reduction amount
    """

    def __init__(self, name, max_hp, attack_power, defense):
        """Initialize a character with stats.

        Args:
            name (str): Character name
            max_hp (int): Maximum hit points
            attack_power (int): Base attack damage
            defense (int): Damage reduction
        """
        self.name = name
        self.max_hp = max_hp
        self.current_hp = max_hp
        self.attack_power = attack_power
        self.defense = defense

    def is_alive(self):
        """Check if character is still alive.

        Returns:
            bool: True if current_hp > 0, False otherwise
        """
        return self.current_hp > 0

    def take_damage(self, damage):
        """Reduce HP based on incoming damage and defense.

        Args:
            damage (int): Raw damage amount

        Returns:
            int: Actual damage dealt after defense reduction
        """
        actual_damage = max(0, damage - self.defense)
        self.current_hp = max(0, self.current_hp - actual_damage)
        return actual_damage

    def attack(self, target):
        """Attack another character.

        Args:
            target (Character): The character to attack

        Returns:
            int: Actual damage dealt
        """
        return target.take_damage(self.attack_power)

    def equip_weapon(self, weapon):
        """Equip a weapon, replacing any currently equipped weapon.

        Args:
            weapon: The weapon to equip (must have attack_bonus attribute)
        """
        # Unequip current weapon if one is equipped
        if hasattr(self, 'equipped_weapon') and self.equipped_weapon is not None:
            self.attack_power -= self.equipped_weapon.attack_bonus

        # Equip new weapon
        self.attack_power += weapon.attack_bonus
        self.equipped_weapon = weapon


class Warrior(Character):
    """Warrior class - high HP and defense, power strike ability.

    Special: Power Strike - Every attack deals bonus damage
    """

    def __init__(self):
        """Initialize a Warrior with high HP and defense."""
        super().__init__(
            name="Warrior",
            max_hp=120,
            attack_power=15,
            defense=10
        )

    def attack(self, target):
        """Power Strike - deals bonus damage.

        Args:
            target (Character): The character to attack

        Returns:
            int: Actual damage dealt
        """
        # Power strike adds 5 bonus damage
        power_attack = self.attack_power + 5
        return target.take_damage(power_attack)


class Mage(Character):
    """Mage class - high attack, low HP and defense, magical attacks.

    Special: Fireball - Bypasses 50% of enemy defense
    """

    def __init__(self):
        """Initialize a Mage with high attack power."""
        super().__init__(
            name="Mage",
            max_hp=70,
            attack_power=25,
            defense=3
        )
        self.attack_count = 0

    def attack(self, target):
        """Fireball - bypasses half of target's defense.

        Args:
            target (Character): The character to attack

        Returns:
            int: Actual damage dealt
        """
        self.attack_count += 1
        # Every second attack bypasses defense
        if self.attack_count % 2 == 0:
            damage = self.attack_power
            target.current_hp = max(0, target.current_hp - damage)
        else:
            effective_defense = target.defense // 2
            damage = max(0, self.attack_power - effective_defense)
            target.current_hp = max(0, target.current_hp - damage)
        return damage


class Rogue(Character):
    """Rogue class - balanced stats, critical strike ability.

    Special: Backstab - 30% chance to deal double damage
    """

    def __init__(self):
        """Initialize a Rogue with balanced stats."""
        super().__init__(
            name="Rogue",
            max_hp=90,
            attack_power=18,
            defense=6
        )

    def attack(self, target):
        """Backstab - chance for critical damage.

        Args:
            target (Character): The character to attack

        Returns:
            int: Actual damage dealt
        """
        # 30% chance for critical hit (double damage)
        attack_power = self.attack_power
        if random.random() < 0.3:
            attack_power *= 2

        return target.take_damage(attack_power)


class Goblin(Character):
    """Goblin - weak enemy found in early rooms.

    Low HP, low attack, minimal defense.
    """

    def __init__(self):
        """Initialize a Goblin with low stats."""
        super().__init__(
            name="Goblin",
            max_hp=30,
            attack_power=8,
            defense=2
        )


class Orc(Character):
    """Orc - medium strength enemy.

    Moderate HP, decent attack, some defense.
    """

    def __init__(self):
        """Initialize an Orc with medium stats."""
        super().__init__(
            name="Orc",
            max_hp=60,
            attack_power=12,
            defense=5
        )


class Dragon(Character):
    """Dragon - powerful boss enemy.

    Very high HP, high attack, strong defense.
    """

    def __init__(self):
        """Initialize a Dragon with high stats."""
        super().__init__(
            name="Dragon",
            max_hp=150,
            attack_power=25,
            defense=15
        )
