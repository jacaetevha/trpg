"""Character classes for the dungeon crawler game.

This module contains the Character base class and all player and monster classes.
"""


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
