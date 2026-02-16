"""Item system for the RPG game.

This module provides the base Item class and various weapon types
that can be used by characters to enhance their combat abilities.
"""


class Item:
    """Base class for all items in the game.

    Attributes:
        name (str): The name of the item.
        description (str): A description of the item.
    """

    def __init__(self, name: str, description: str):
        """Initialize an item.

        Args:
            name: The name of the item.
            description: A description of the item.
        """
        self.name = name
        self.description = description

    def use(self, character):
        """Use the item on a character.

        This method should be overridden by subclasses to implement
        specific item effects.

        Args:
            character: The character to use the item on.
        """
        pass


class Weapon(Item):
    """Base class for weapons.

    Attributes:
        name (str): The name of the weapon.
        description (str): A description of the weapon.
        attack_bonus (int): The attack power bonus provided by the weapon.
    """

    def __init__(self, name: str, description: str, attack_bonus: int):
        """Initialize a weapon.

        Args:
            name: The name of the weapon.
            description: A description of the weapon.
            attack_bonus: The attack power bonus this weapon provides.
        """
        super().__init__(name, description)
        self.attack_bonus = attack_bonus

    def use(self, character):
        """Equip the weapon to a character, increasing their attack power.

        Args:
            character: The character to equip the weapon to.
        """
        character.attack_power += self.attack_bonus


class Sword(Weapon):
    """A sword weapon that provides +10 attack power.

    Swords are balanced weapons suitable for most combat situations.
    """

    def __init__(self):
        """Initialize a sword."""
        super().__init__(
            name="Sword",
            description="A sharp blade for close combat",
            attack_bonus=10
        )


class Staff(Weapon):
    """A staff weapon that provides +12 attack power.

    Staves are magical weapons that channel arcane energy.
    """

    def __init__(self):
        """Initialize a staff."""
        super().__init__(
            name="Staff",
            description="A magical staff that channels arcane energy",
            attack_bonus=12
        )


class Dagger(Weapon):
    """A dagger weapon that provides +7 attack power.

    Daggers are light, quick weapons favored by rogues.
    """

    def __init__(self):
        """Initialize a dagger."""
        super().__init__(
            name="Dagger",
            description="A light, quick blade for swift strikes",
            attack_bonus=7
        )


class Axe(Weapon):
    """An axe weapon that provides +15 attack power.

    Axes are heavy weapons that deal massive damage.
    """

    def __init__(self):
        """Initialize an axe."""
        super().__init__(
            name="Axe",
            description="A heavy weapon that deals massive damage",
            attack_bonus=15
        )
