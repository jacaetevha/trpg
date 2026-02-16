class Combat:
    """Manages turn-based combat between player and monster."""

    def __init__(self, player, monster):
        """Initialize combat with player and monster.

        Args:
            player: The player character
            monster: The monster character
        """
        self.player = player
        self.monster = monster
        self.is_active = True

    def player_attack(self):
        """Player attacks the monster.

        Returns:
            int: Damage dealt to the monster
        """
        damage = self.player.attack(self.monster)
        self._check_combat_status()
        return damage

    def monster_attack(self):
        """Monster attacks the player.

        Returns:
            int: Damage dealt to the player
        """
        damage = self.monster.attack(self.player)
        self._check_combat_status()
        return damage

    def use_item(self, item_index):
        """Use an item from the player's inventory.

        Consumables are removed after use, weapons are kept.

        Args:
            item_index (int): Index of the item in the inventory

        Returns:
            bool: True if item was used successfully, False otherwise
        """
        if item_index < 0 or item_index >= len(self.player.inventory):
            return False

        item = self.player.inventory[item_index]
        item.use(self.player)

        # Only remove consumables, keep weapons
        from items import Consumable
        if isinstance(item, Consumable):
            self.player.inventory.pop(item_index)

        return True

    def _check_combat_status(self):
        """Check if combat should end based on participant health."""
        if not self.player.is_alive() or not self.monster.is_alive():
            self.is_active = False
