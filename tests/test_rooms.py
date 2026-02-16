import pytest
from rooms import Room, EmptyRoom, MonsterRoom, TreasureRoom, BossRoom
from characters import Warrior, Goblin, Dragon
from items import HealthPotion

# Room base class tests
def test_room_initialization():
    room = Room("A dark room")
    assert room.description == "A dark room"
    assert room.exits == {}

def test_add_exit():
    room1 = Room("Room 1")
    room2 = Room("Room 2")
    room1.add_exit("north", room2)
    assert "north" in room1.exits
    assert room1.exits["north"] == room2

def test_add_multiple_exits():
    room1, room2, room3 = Room("R1"), Room("R2"), Room("R3")
    room1.add_exit("north", room2)
    room1.add_exit("east", room3)
    assert len(room1.exits) == 2

def test_enter_method_is_abstract():
    room = Room("Test")
    player = Warrior()
    with pytest.raises(NotImplementedError):
        room.enter(player)

# Room type tests
def test_empty_room_enter():
    room = EmptyRoom("A quiet hallway")
    player = Warrior()
    result = room.enter(player)
    assert "safe" in result.lower() or "empty" in result.lower()

def test_monster_room_has_monster():
    goblin = Goblin()
    room = MonsterRoom("A monster den", goblin)
    assert room.monster == goblin
    assert room.cleared is False

def test_monster_room_enter_starts_combat():
    goblin = Goblin()
    room = MonsterRoom("A monster den", goblin)
    player = Warrior()
    result = room.enter(player)
    assert goblin.name in result

def test_monster_room_cleared():
    goblin = Goblin()
    room = MonsterRoom("A monster den", goblin)
    goblin.current_hp = 0
    room.cleared = True
    player = Warrior()
    result = room.enter(player)
    assert "safe" in result.lower() or "cleared" in result.lower()

def test_treasure_room_gives_item():
    potion = HealthPotion()
    room = TreasureRoom("A treasure chamber", potion)
    player = Warrior()
    player.inventory = []
    result = room.enter(player)
    assert potion in player.inventory
    assert room.looted is True

def test_treasure_room_already_looted():
    potion = HealthPotion()
    room = TreasureRoom("A treasure chamber", potion)
    room.looted = True
    player = Warrior()
    player.inventory = []
    result = room.enter(player)
    assert potion not in player.inventory

def test_boss_room_has_dragon():
    dragon = Dragon()
    room = BossRoom("The dragon's lair", dragon)
    assert room.boss == dragon
    assert room.cleared is False
