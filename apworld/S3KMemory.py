# This file contains an abstraction of Sonic 3 & Knuckles RAM/ROM layout
from dataclasses import dataclass
from enum import Enum
import typing

from . import consts
from . import locations

MEM_RAM: str = "68K RAM"
MEM_ROM: str = "ROM"

import logging
logger = logging.getLogger("Client")


class MemObject(tuple):
    @property
    def address(self) -> int:
        return self[0]

    @property
    def size(self) -> int:
        """Size in bytes"""
        return self[1]

    @property
    def location(self) -> str:
        return self[2]

    def __new__(cls, *T):
        assert len(T) == 3
        return super(MemObject, cls).__new__(cls, T)


# ROM addresses
sk_game_name = MemObject(0x120, 16, MEM_ROM)
s3_game_name = MemObject(0x200120, 32, MEM_ROM)

# RAM addresses
lvl_bitmask_integrity = MemObject(0xE6A8, 2, MEM_RAM)
sonic_lvl_bitmask = MemObject(0xE69C, 4, MEM_RAM)
tails_lvl_bitmask = MemObject(0xE6A0, 4, MEM_RAM)
knuckles_lvl_bitmask = MemObject(0xE6A4, 4, MEM_RAM)
sonic_save_file = MemObject(0xE6AC, 10, MEM_RAM)
tails_save_file = MemObject(0xE6B6, 10, MEM_RAM)
knuckles_save_file = MemObject(0xE6C0, 10, MEM_RAM)
game_mode = MemObject(0xF600, 1, MEM_RAM)
invincibility_music_disabled = MemObject(0xF601, 1, MEM_RAM)
current_zone = MemObject(0xFE10, 1, MEM_RAM)
act_number = MemObject(0xFE11, 1, MEM_RAM)

# Location check buffer. See Archipelago_Location_Buffer in the disassembly's
# sonic3k.constants.asm for the full description. The layout is:
# - 2 bytes: integrity value, set once the game has initialized the buffer
# - 2 bytes: pointer (low word of the RAM address) to the slot the game will
#   write the next location check to
# - LOCATION_BUFFER_SLOTS slots of LOCATION_BUFFER_SLOT_SIZE bytes each
LOCATION_BUFFER_INTEGRITY_VALUE: int = 0x4150  # 'AP'
LOCATION_BUFFER_SLOTS: int = 15
LOCATION_BUFFER_SLOT_SIZE: int = 3
LOCATION_BUFFER_HEADER_SIZE: int = 4
location_buffer = MemObject(
    0xE668,
    LOCATION_BUFFER_HEADER_SIZE + LOCATION_BUFFER_SLOTS * LOCATION_BUFFER_SLOT_SIZE,
    MEM_RAM,
)
location_buffer_slots_address: int = location_buffer.address + LOCATION_BUFFER_HEADER_SIZE

# The object respawn table: one byte for every object in the current act's
# object layout, indexed by the object's position in the layout. The game
# clears it every time a level is loaded. Bit 7 means the object is loaded,
# and monitors use bit 0 to remember that they're broken. The client uses two
# more bits to tell item boxes and big rings about their location state; see
# Archipelago_Respawn_Unchecked_bit in the disassembly's sonic3k.constants.asm.
object_respawn_table = MemObject(0xEB00, 0x300, MEM_RAM)
# The item box or big ring is a location that still has to be checked: it
# gives no vanilla reward, and item boxes show static
RESPAWN_UNCHECKED_BIT: int = 1 << 6
# The big ring is a location that has already been checked, so it doesn't
# spawn
RESPAWN_CHECKED_BIT: int = 1 << 5
RESPAWN_ARCHIPELAGO_MASK: int = RESPAWN_UNCHECKED_BIT | RESPAWN_CHECKED_BIT


def respawn_table_writes(data: bytes, start_index: int,
                         marks: dict[int, int]) -> dict[int, tuple[int, int]]:
    """
    Works out the respawn table bytes that need to change so that each
    respawn index in marks has exactly the Archipelago bits given for it.
    data is the respawn table read from the game, starting at start_index.
    The other bits are left alone, since the game uses them. The return value
    maps the respawn index to (current byte, new byte), for the bytes that
    need to change.
    """
    writes = {}
    for index, bits in marks.items():
        current = data[index - start_index]
        new = (current & ~RESPAWN_ARCHIPELAGO_MASK & 0xFF) | bits
        if new != current:
            writes[index] = (current, new)
    return writes


# Location ids written to the location buffer for things that aren't item
# boxes or big rings. These match the Archipelago_Loc_* constants in the
# disassembly. Item boxes and big rings use their index in the object respawn
# table, which never has the highest bit set.
LOC_ACT_COMPLETE: int = 0x8000
LOC_BOSS: int = 0x8010
LOC_SSZ_MECHA_SONIC_1: int = 0x8011
LOC_SSZ_MECHA_SONIC_2: int = 0x8012
LOC_SS_EMERALD: int = 0x8100  # + special stage number (0-13)
LOC_SS_PERFECT: int = 0x8200  # + special stage number (0-13)
NUM_SPECIAL_STAGES: int = 14

# Item mailbox. See Archipelago_Item_Integrity in the disassembly's
# sonic3k.constants.asm. The client writes an item type and a new request id;
# once the game has applied the item, it copies the request id into
# item_last_processed_id.
ITEM_MAILBOX_INTEGRITY_VALUE: int = 0x4149  # 'AI'
item_mailbox = MemObject(0xE654, 12, MEM_RAM)  # The whole mailbox, for reading
item_mailbox_integrity = MemObject(0xE654, 2, MEM_RAM)
item_last_processed_id = MemObject(0xE656, 4, MEM_RAM)  # Written by the game
item_request_id = MemObject(0xE65A, 4, MEM_RAM)  # Written by the client
item_request_type = MemObject(0xE65E, 2, MEM_RAM)  # Written by the client

# Item types for the mailbox, matching the Archipelago_Item_* constants in the
# disassembly
ITEM_TYPE_SUPER_RING: int = 1
ITEM_TYPE_LIGHTNING_SHIELD: int = 2
ITEM_TYPE_FLAME_SHIELD: int = 3
ITEM_TYPE_WATER_SHIELD: int = 4
ITEM_TYPE_INVINCIBILITY: int = 5
ITEM_TYPE_POWER_SNEAKERS: int = 6
ITEM_TYPE_1_UP: int = 7
ITEM_TYPE_ROBOTNIK_TRAP: int = 8
ITEM_TYPE_POISON_TRAP: int = 9
ITEM_TYPE_DEATH_LINK: int = 99  # Kills the player, regardless of rings, shields, or invincibility

JUNK_ITEM_TYPES: dict[str, int] = {
    'Super Ring': ITEM_TYPE_SUPER_RING,
    'Lightning Shield': ITEM_TYPE_LIGHTNING_SHIELD,
    'Flame Shield': ITEM_TYPE_FLAME_SHIELD,
    'Water Shield': ITEM_TYPE_WATER_SHIELD,
    'Invincibility': ITEM_TYPE_INVINCIBILITY,
    'Power Sneakers': ITEM_TYPE_POWER_SNEAKERS,
    '1 Up': ITEM_TYPE_1_UP,
    'Robotnik Trap': ITEM_TYPE_ROBOTNIK_TRAP,
    'Poison Trap': ITEM_TYPE_POISON_TRAP,
}

# The routine of the player 1 object (Player_1+routine), used to detect deaths.
# Sonic, Tails, and Knuckles all use the same routine numbers.
player_1_routine = MemObject(0xB005, 1, MEM_RAM)
PLAYER_ROUTINE_DEATH: int = 6  # Set by Kill_Character
PLAYER_ROUTINE_DROWNED: int = 0xC  # Set by the air countdown when the player drowns

# Setting the first byte of this to a non-zero value makes the game write the
# level unlock bitmasks and the save files to SRAM. The game clears it
# afterwards. It's only checked on the save select screen and while in a level.
save_flag = MemObject(0xE69A, 2, MEM_RAM)

# Which goal zones play the ending when completed, instead of warping back to
# the save select screen. See Archipelago_Ending_Zones in the disassembly's
# sonic3k.constants.asm. Each goal zone has a bit, matching the
# Archipelago_Ending_*_bit constants.
ending_zones = MemObject(0xE664, 1, MEM_RAM)
ENDING_ZONE_BITS: dict[int, int] = {
    consts.GOAL_DEATH_EGG: 0,
    consts.GOAL_DOOMSDAY: 1,
    consts.GOAL_KNUCKLES_SKY_SANCTUARY: 2,
}
ENDING_ZONE_ENABLED_OFFSET = 5

# The level unlock bitmasks for Sonic, Tails, and Knuckles, 4 bytes each. Each
# bit is a level in the save select screen's level list, corresponding to the
# mapping ZONE_NAME_TO_LEVEL_BIT below.
level_unlocks = MemObject(0xE69C, 12, MEM_RAM)

# The three save files, one per character, in the same order as the level
# unlock bitmasks
save_files = MemObject(0xE6AC, 30, MEM_RAM)
SAVE_FILE_SIZE: int = 10
SAVE_FILE_GAME_STATE_OFFSET: int = 0
SAVE_FILE_EMERALDS_OFFSET: int = 6


class GameMode(Enum):
    """
    Represents the current game mode, as specified at the address in
    game_mode. There are other valid values but these are the ones relevant to
    Archipelago.
    """
    UNKNOWN = 0xFF  # Placeholder to use for all other values
    LEVEL_LOADED = 0x0C
    SAVE_SELECT = 0x4C


class Zone(Enum):
    """
    Represents the id values used internall in the game at the current_zone RAM
    address.
    """
    ANGEL_ISLAND = 0
    HYDROCITY = 1
    MARBLE_GARDEN = 2
    CARNIVAL_NIGHT = 3
    ICE_CAP = 5  # Not a typo - Flying Battery really is 4
    LAUNCH_BASE = 6
    MUSHROOM_HILL = 7
    FLYING_BATTERY = 4
    SANDOPOLIS = 8
    LAVA_REEF = 9
    # Act 1 is the Lava Reef boss (Lava Reef act 3), act 2 is Hidden Palace
    HIDDEN_PALACE = 22
    # Act 1 is the final Death Egg boss, act 2 is the Hidden Palace special stage area
    DEATH_EGG_BOSS = 23
    SKY_SANCTUARY = 10
    DEATH_EGG = 11
    DOOMSDAY = 12


ZONE_TO_NAME: dict[Zone, str] = {
    Zone.ANGEL_ISLAND: consts.ZONE_ANGEL_ISLAND,
    Zone.HYDROCITY: consts.ZONE_HYDROCITY,
    Zone.MARBLE_GARDEN: consts.ZONE_MARBLE_GARDEN,
    Zone.CARNIVAL_NIGHT: consts.ZONE_CARNIVAL_NIGHT,
    Zone.ICE_CAP: consts.ZONE_ICE_CAP,
    Zone.LAUNCH_BASE: consts.ZONE_LAUNCH_BASE,
    Zone.MUSHROOM_HILL: consts.ZONE_MUSHROOM_HILL,
    Zone.FLYING_BATTERY: consts.ZONE_FLYING_BATTERY,
    Zone.SANDOPOLIS: consts.ZONE_SANDOPOLIS,
    Zone.LAVA_REEF: consts.ZONE_LAVA_REEF,
    Zone.HIDDEN_PALACE: consts.ZONE_HIDDEN_PALACE,
    Zone.SKY_SANCTUARY: consts.ZONE_SKY_SANCTUARY,
    Zone.DEATH_EGG: consts.ZONE_DEATH_EGG,
    Zone.DOOMSDAY: consts.ZONE_DOOMSDAY,
}

ZONE_NAME_TO_LEVEL_BIT: dict[str, int] = {
    consts.ZONE_ANGEL_ISLAND: 0,
    consts.ZONE_HYDROCITY: 1,
    consts.ZONE_MARBLE_GARDEN: 2,
    consts.ZONE_CARNIVAL_NIGHT: 3,
    consts.ZONE_ICE_CAP: 4,
    consts.ZONE_LAUNCH_BASE: 5,
    consts.ZONE_MUSHROOM_HILL: 6,
    consts.ZONE_FLYING_BATTERY: 7,
    consts.ZONE_SANDOPOLIS: 8,
    consts.ZONE_LAVA_REEF: 9,
    consts.ZONE_HIDDEN_PALACE: 10,
    consts.ZONE_SKY_SANCTUARY: 11,
    consts.ZONE_KNUCKLES_SKY_SANCTUARY: 11,
    consts.ZONE_DEATH_EGG: 12,
    consts.ZONE_DOOMSDAY: 13,
    consts.ZONE_SPECIAL_STAGE_1: 14,
    consts.ZONE_SPECIAL_STAGE_2: 15,
    consts.ZONE_SPECIAL_STAGE_3: 16,
    consts.ZONE_SPECIAL_STAGE_4: 17,
    consts.ZONE_SPECIAL_STAGE_5: 18,
    consts.ZONE_SPECIAL_STAGE_6: 19,
    consts.ZONE_SPECIAL_STAGE_7: 20,
    consts.ZONE_SPECIAL_STAGE_8: 21,
    consts.ZONE_SPECIAL_STAGE_9: 22,
    consts.ZONE_SPECIAL_STAGE_10: 23,
    consts.ZONE_SPECIAL_STAGE_11: 24,
    consts.ZONE_SPECIAL_STAGE_12: 25,
    consts.ZONE_SPECIAL_STAGE_13: 26,
    consts.ZONE_SPECIAL_STAGE_14: 27,
}


def level_bitmasks(zones: dict[str, set[str]]) -> tuple[int, ...]:
    """
    Given the zones unlocked for each character, convert that into the level
    unlock bitmask that will be written to the game's memory.
    """
    return tuple(
        sum(1 << ZONE_NAME_TO_LEVEL_BIT[zone] for zone in zones[char])
        for char in consts.CHARACTERS
    )


class SaveFileCharacter(Enum):
    """
    These values correspond to the values used in the save slot in the game's
    SRAM
    """
    SONIC_AND_TAILS = 0x0
    SONIC = 0x10
    TAILS = 0x20
    KNUCKLES = 0x30


SAVE_FILE_CHAR_TO_NAME = {
    SaveFileCharacter.SONIC: consts.CHARACTER_SONIC,
    SaveFileCharacter.TAILS: consts.CHARACTER_TAILS,
    SaveFileCharacter.KNUCKLES: consts.CHARACTER_KNUCKLES,
}


class EmeraldState(Enum):
    NOT_FOUND = 1
    CHAOS = 2
    SUPER = 3


@dataclass
class SaveFile:
    character: SaveFileCharacter
    emeralds: int
    lives: int
    continues: int

    @property
    def data(self) -> list[int]:
        """
        Transform this instance into the byte format stored in Sonic 3 &
        Knuckles' SRAM. See
        https://info.sonicretro.org/SCHG:Sonic_the_Hedgehog_3_%26_Knuckles/RAM_Editing,
        "Variables for each save slot", for an explanation of the layout. Each
        save slot is 10 bytes total. The return value is a list of bytes.
        """
        # Archipelago is going to read which levels are unlocked for each save
        # slot from a different location in SRAM, so the current level byte
        # isn't really needed. Set it to the "last level" value for each
        # character as the base game expects it. This may need to be changed
        # later since the 14 special stages will be selectable by each
        # character.
        curr_level = 0xE  # Last level for Sonic will at least one emerald set
        if self.character == SaveFileCharacter.TAILS:
            curr_level = 0xD
        elif self.character == SaveFileCharacter.KNUCKLES:
            curr_level = 0xC
        curr_level = 28

        # Construct the final payload
        emerald_bitmask = save_emerald_bitmask(self.emeralds)
        return [
            save_game_state(self.emeralds), 0x0,
            self.character.value,
            curr_level,
            0x0, 0x0,  # Special stage rings entered in current zone, always keep clear
            emerald_bitmask >> 8, emerald_bitmask & 0xFF,  # Split into upper and lower bytes
            self.lives,
            self.continues,
        ]


def save_game_state(emeralds: int) -> int:
    """
    The game state byte (the first byte of a save file) for the given number
    of emeralds.
    """
    # In order to allow selection of any unlocked zone, each save slot will at
    # least be considered complete (0x100). Start with this and determine if it
    # should be changed based on the unlocked emeralds. Note that these values
    # are the upper byte of the 16 bit word for this value, the lower byte is
    # always zero.
    if emeralds >= consts.EMERALDS_FOR_SUPER_HUNT:
        return 0x3  # Game Complete with all Super Emeralds
    elif emeralds >= consts.EMERALDS_FOR_CHAOS_HUNT:
        return 0x2  # Game Complete with all Chaos Emeralds
    return 0x1


def save_emerald_bitmask(emeralds: int) -> int:
    """The 16-bit emerald state of a save file for the given number of emeralds."""
    # In this Archipelago, instead of finding specific chaos or super
    # emeralds (e.g. "blue super emerald"), there are generic chaos emerald
    # pickups. So, instead of filling in state specific to each emerald
    # slot, we keep track of how many total emeralds have been
    # collected. For the purpose of the save slot data, go through and fill
    # in the emerald state in order:
    # 0 = not collected
    # 1 = chaos emerald collected
    # 3 = super emerald collected
    # 2, which is "chaos emerald traded for an (inactive) super emerald",
    # is skipped. This is because the Archipelago works differently from
    # the base game, in that each character will have access to the super
    # transformation of the highest completed emerald set.
    emerald_state = [0, 0, 0, 0, 0, 0, 0]
    idx = 0
    for emerald in range(min(emeralds, consts.EMERALDS_FOR_SUPER_HUNT)):
        if emerald_state[idx] == 0:
            emerald_state[idx] = 1
        else:
            emerald_state[idx] = 3
        idx = (idx + 1) % 7
    # The emerald state is represented as a bitmask in the save data, with
    # each emerald using 2 bits
    emerald_bitmask = 0
    for idx, emerald_state in enumerate(emerald_state):
        emerald_bitmask |= emerald_state << (14 - idx * 2)
    return emerald_bitmask


class LocationBufferEntry:
    zone: int
    act: int
    obj_id: int

    def __init__(self, zone: int, act: int, obj_id: int):
        self.zone = zone
        self.act = act
        self.obj_id = obj_id

    def _loc_filter(
            self,
            loc: locations.Location,
            ts: locations.LocationTypeSet,
            slot_data: dict[str, typing.Any],
    ) -> bool:
        # We have to handle a few special cases:
        obj_id = self.obj_id

        if obj_id >= 0x8100 and obj_id < 0x8200:
            special_stage_num = obj_id - 0x8100 + 1
            return (
                loc.zone == f'Special Stage {special_stage_num}' and
                obj_id == loc.obj_id
            )
        elif obj_id >= 0x8200 and obj_id < 0x8300:
            special_stage_num = obj_id - 0x8200 + 1
            return (
                loc.zone == f'Special Stage {special_stage_num}' and
                obj_id == loc.obj_id
            )

        try:
            zone = Zone(self.zone)
        except ValueError:
            return False

        if obj_id >= 0x8000 and obj_id < 0x8010:
            # This is an act completion. The game will always send the object
            # id specific to the character who completed the act, so the client
            # needs to translate it to the generic act complete if
            # per-character act completions are not enabled, or this is a goal
            # zone, which always uses the generic act completion location.
            if not slot_data.get("enable_act_completions_per_character"):
                obj_id = 0x8000
            else:
                for goal in ("big_rings_goal", "chaos_emeralds_goal", "super_emeralds_goal"):
                    if slot_data[goal] == consts.GOAL_DEATH_EGG and zone == Zone.DEATH_EGG_BOSS and self.act == 0:
                        obj_id = 0x8000
                    elif slot_data[goal] == consts.GOAL_DOOMSDAY and zone == Zone.DOOMSDAY:
                        obj_id = 0x8000
                    elif slot_data[goal] == consts.GOAL_KNUCKLES_SKY_SANCTUARY and zone == Zone.SKY_SANCTUARY and self.act == 1:
                        obj_id = 0x8000

        if zone == Zone.SKY_SANCTUARY and self.act == 1:
            return (
                loc.zone == consts.ZONE_KNUCKLES_SKY_SANCTUARY and
                loc.obj_id == obj_id
            )
        elif zone == Zone.SKY_SANCTUARY:
            return (
                loc.zone == consts.ZONE_SKY_SANCTUARY and
                loc.obj_id == obj_id
            )
        elif zone == Zone.HIDDEN_PALACE and self.act == 0:
            # It's odd but the game uses Hidden Palace act 1 for the Lava Reef
            # act 2 boss
            return (
                loc.zone == consts.ZONE_LAVA_REEF and
                loc.act == 3 and
                loc.obj_id == obj_id
            )
        elif zone == Zone.HIDDEN_PALACE and self.act == 1:
            # ...meaning act 2 is the actual Hidden Palace zone
            return (
                loc.zone == consts.ZONE_HIDDEN_PALACE and
                loc.obj_id == obj_id
            )
        elif zone == Zone.DEATH_EGG_BOSS and self.act == 0:
            return (
                loc.zone == consts.ZONE_DEATH_EGG and
                loc.act == 2 and
                loc.obj_id == obj_id
            )
        elif zone == Zone.DOOMSDAY:
            return (
                loc.zone == consts.ZONE_DOOMSDAY and
                loc.obj_id == obj_id
            )

        return (
            loc.zone == ZONE_TO_NAME.get(zone) and
            loc.act == self.act + 1 and
            loc.obj_id == obj_id
        )

    def to_location(self, loc_set: locations.LocationSet, slot_data: dict[str, typing.Any]) -> typing.Optional[locations.Location]:
        matches = loc_set.filter_locations(
            lambda loc, ts, slot_data=slot_data: self._loc_filter(loc, ts, slot_data))
        if len(matches) != 1:
            return None
        return matches[0]

    @property
    def key(self) -> tuple:
        if self.obj_id >= 0x8100 and self.obj_id < 0x8300:
            return (self.obj_id,)
        return (self.zone, self.act, self.obj_id)

    def __str__(self) -> str:
        return (f"zone=0x{self.zone:02X} act={self.act} "
                f"id=0x{self.obj_id:04X} ({self.obj_id})")


@dataclass
class LocationBuffer:
    integrity: int
    next_slot: int
    # One entry per slot, in slot order. None means the slot is empty.
    slots: list[LocationBufferEntry | None]

    @property
    def is_valid(self) -> bool:
        return (self.integrity == LOCATION_BUFFER_INTEGRITY_VALUE and
                0 <= self.next_slot < LOCATION_BUFFER_SLOTS)

    @property
    def entries(self) -> list[LocationBufferEntry]:
        """All filled slots, from oldest to newest."""
        return [entry for _, entry in self.slots_oldest_first() if entry is not None]

    def slots_oldest_first(self) -> list[tuple[int, LocationBufferEntry | None]]:
        """
        (slot index, entry) pairs in the order they were written. The slot the
        game will write to next holds the oldest entry, since the buffer wraps
        around.
        """
        start = self.next_slot if 0 <= self.next_slot < LOCATION_BUFFER_SLOTS else 0
        return [
            ((start + i) % LOCATION_BUFFER_SLOTS, self.slots[(start + i) % LOCATION_BUFFER_SLOTS])
            for i in range(LOCATION_BUFFER_SLOTS)
        ]

    @staticmethod
    def from_bytes(data: bytes) -> "LocationBuffer":
        integrity = int.from_bytes(data[0:2], "big")
        next_slot_ptr = int.from_bytes(data[2:4], "big")
        slot_offset = next_slot_ptr - location_buffer_slots_address
        if slot_offset % LOCATION_BUFFER_SLOT_SIZE == 0:
            next_slot = slot_offset // LOCATION_BUFFER_SLOT_SIZE
        else:
            next_slot = -1
        slots = []
        for idx in range(LOCATION_BUFFER_SLOTS):
            start = LOCATION_BUFFER_HEADER_SIZE + idx * LOCATION_BUFFER_SLOT_SIZE
            zone_act, id_high, id_low = data[start:start + LOCATION_BUFFER_SLOT_SIZE]
            # The game zeroes the buffer on startup. An all-zero slot would
            # otherwise mean "Angel Island Zone act 1, respawn index 0", which
            # is not an item box, so it's safe to treat as empty.
            if zone_act == 0 and id_high == 0 and id_low == 0:
                slots.append(None)
                continue
            slots.append(LocationBufferEntry(
                zone=zone_act & 0x3F,
                act=zone_act >> 6,
                obj_id=(id_high << 8) | id_low,
            ))
        return LocationBuffer(integrity=integrity, next_slot=next_slot, slots=slots)
