CHARACTER_SONIC: str = 'Sonic'
CHARACTER_TAILS: str = 'Tails'
CHARACTER_KNUCKLES: str = 'Knuckles'

CHARACTERS = (
    CHARACTER_SONIC,
    CHARACTER_TAILS,
    CHARACTER_KNUCKLES,
)

GAME: str = 'Sonic 3 & Knuckles'

GOAL_NONE: int = 0
GOAL_DOOMSDAY: int = 1
GOAL_KNUCKLES_SKY_SANCTUARY: int = 2
GOAL_DEATH_EGG: int = 3

ITEM_CHAOS_EMERALD: str = 'Chaos Emerald'
ITEM_PROGRESSIVE_SUPER_STATE: str = 'Progressive Super State'
EMERALDS_FOR_CHAOS_HUNT: int = 7
EMERALDS_FOR_SUPER_HUNT: int = 14

LOCTYPE_BIG_RING: str = 'big_ring'
LOCTYPE_BOSS: str = 'boss'
LOCTYPE_CHAR_COMPLETE: str = 'char_complete'
LOCTYPE_CHAR_COMPLETE_SONIC: str = 'char_complete_sonic'
LOCTYPE_CHAR_COMPLETE_TAILS: str = 'char_complete_tails'
LOCTYPE_CHAR_COMPLETE_KNUCKLES: str = 'char_complete_knuckles'
LOCTYPE_COMPLETE: str = 'complete'
LOCTYPE_EMERALD: str = 'emerald'
LOCTYPE_FLAME_SHIELD: str = 'flame_shield'
LOCTYPE_INVINCIBILITY: str = 'invincibility'
LOCTYPE_ITEM_BOX: str = 'item_box'
LOCTYPE_LIGHTNING_SHIELD: str = 'lightning_shield'
LOCTYPE_ONE_UP: str = '1_up'
LOCTYPE_POWER_SNEAKERS: str = 'power_sneakers'
LOCTYPE_ROBOTNIK: str = 'robotnik'
LOCTYPE_SPECIAL_STAGE_PERFECT: str = 'special_stage_perfect'
LOCTYPE_SUPER_RING: str = 'super_ring'
LOCTYPE_WATER_SHIELD: str = 'water_shield'

LOGIC_NORMAL: str = 'normal'
LOGIC_HARD: str = 'hard'

SUPER_STATE_SUPER: str = 'super'
SUPER_STATE_HYPER: str = 'hyper'

ZONE_ANGEL_ISLAND: str = 'Angel Island Zone'
ZONE_HYDROCITY: str = 'Hydrocity Zone'
ZONE_MARBLE_GARDEN: str = 'Marble Garden Zone'
ZONE_CARNIVAL_NIGHT: str = 'Carnival Night Zone'
ZONE_ICE_CAP: str = 'Ice Cap Zone'
ZONE_LAUNCH_BASE: str = 'Launch Base Zone'
ZONE_MUSHROOM_HILL: str = 'Mushroom Hill Zone'
ZONE_FLYING_BATTERY: str = 'Flying Battery Zone'
ZONE_SANDOPOLIS: str = 'Sandopolis Zone'
ZONE_LAVA_REEF: str = 'Lava Reef Zone'
ZONE_HIDDEN_PALACE: str = 'Hidden Palace Zone'
ZONE_SKY_SANCTUARY: str = 'Sky Sanctuary Zone'
ZONE_KNUCKLES_SKY_SANCTUARY: str = 'Knuckles Sky Sanctuary Zone'
ZONE_DEATH_EGG: str = 'Death Egg Zone'
ZONE_DOOMSDAY: str = 'Doomsday Zone'
ZONE_SPECIAL_STAGE_1: str = 'Special Stage 1'
ZONE_SPECIAL_STAGE_2: str = 'Special Stage 2'
ZONE_SPECIAL_STAGE_3: str = 'Special Stage 3'
ZONE_SPECIAL_STAGE_4: str = 'Special Stage 4'
ZONE_SPECIAL_STAGE_5: str = 'Special Stage 5'
ZONE_SPECIAL_STAGE_6: str = 'Special Stage 6'
ZONE_SPECIAL_STAGE_7: str = 'Special Stage 7'
ZONE_SPECIAL_STAGE_8: str = 'Special Stage 8'
ZONE_SPECIAL_STAGE_9: str = 'Special Stage 9'
ZONE_SPECIAL_STAGE_10: str = 'Special Stage 10'
ZONE_SPECIAL_STAGE_11: str = 'Special Stage 11'
ZONE_SPECIAL_STAGE_12: str = 'Special Stage 12'
ZONE_SPECIAL_STAGE_13: str = 'Special Stage 13'
ZONE_SPECIAL_STAGE_14: str = 'Special Stage 14'

ZONE_UNLOCKS_ALL_UNLOCKED: int = 0
ZONE_UNLOCKS_ZONES_AND_CHARACTERS: int = 1
ZONE_UNLOCKS_ZONES_ONLY: int = 2
ZONE_UNLOCKS_CHARACTERS_ONLY: int = 3

GOAL_ID_TO_ZONE_NAME: dict[int, str] = {
    GOAL_DEATH_EGG: ZONE_DEATH_EGG,
    GOAL_DOOMSDAY: ZONE_DOOMSDAY,
    GOAL_KNUCKLES_SKY_SANCTUARY: ZONE_KNUCKLES_SKY_SANCTUARY,
}
