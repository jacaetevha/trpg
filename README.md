# Dungeon Crawler

A text-based dungeon exploration game built with Python using object-oriented programming and inheritance.

## Author

[Your Name Here]

## How to Run

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the game:
```bash
python game.py
```

## Game Description

Explore a dangerous dungeon, fight monsters, collect items, and defeat the dragon boss to escape alive! Choose from three character classes, each with unique abilities, and navigate through interconnected rooms filled with enemies and treasure.

## Creative Features Implemented

This implementation includes the following creative features (15 points total):

1. **Player Inventory System (3 pts)** - Collect and use items from your inventory during exploration and combat

2. **Multiple Weapon Types (2 pts)** - Four different weapons available:
   - Sword (balanced)
   - Staff (magical)
   - Dagger (quick)
   - Axe (heavy damage)

3. **More Consumables (2 pts)** - Four types of potions:
   - Health Potion (restore HP)
   - Strength Potion (increase attack)
   - Defense Potion (increase defense)
   - Max Health Potion (increase max HP)

4. **Color-Coded Text (2 pts)** - Uses colorama for improved readability:
   - Cyan for rooms and headers
   - Green for player stats and success
   - Red for enemies and danger
   - Yellow for warnings and choices
   - Magenta for inventory

5. **Boss Battle (4 pts)** - Final boss room with powerful Dragon enemy that must be defeated to win

6. **Player Name Customization (2 pts)** - Choose a custom name for your character during creation

**Total: 15 points**

## Character Classes

### Warrior
- HP: 120
- Attack: 15
- Defense: 10
- Special: Power Strike - Deals bonus damage on every attack

### Mage
- HP: 70
- Attack: 25
- Defense: 3
- Special: Fireball - Bypasses enemy defense periodically

### Rogue
- HP: 90
- Attack: 18
- Defense: 6
- Special: Backstab - 30% chance for critical damage

## Monsters

- **Goblin** - Weak early-game enemy
- **Orc** - Medium-strength enemy
- **Dragon** - Powerful boss that guards the exit

## Game Commands

- `move <direction>` - Move north, south, east, or west
- `inventory` - View collected items
- `stats` - View character statistics
- `look` - Look around current room
- `help` - Show available commands
- `quit` - Exit the game

## Combat System

- Turn-based combat
- Player attacks first, then monster
- Damage calculation: `attacker.attack_power - defender.defense` (minimum 0)
- During combat, choose to attack or use an item
- Combat continues until player or monster reaches 0 HP

## Win/Lose Conditions

- **Win**: Defeat the Dragon boss in the final room
- **Lose**: Player HP reaches 0

## Known Issues

None at this time.

## Project Structure

```
├── characters.py         # Character base class and all character types
├── items.py             # Item base class and all item types
├── rooms.py             # Room base class and all room types
├── dungeon.py           # Dungeon class for room layout
├── combat.py            # Combat system
├── game.py              # Main game loop
├── tests/               # Unit tests
│   ├── test_characters.py
│   ├── test_items.py
│   ├── test_rooms.py
│   ├── test_dungeon.py
│   ├── test_combat.py
│   └── test_game.py
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Running Tests

```bash
pytest tests/ -v
```
