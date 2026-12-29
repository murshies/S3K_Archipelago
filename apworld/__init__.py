import typing

from BaseClasses import ItemClassification, Tutorial
from worlds.AutoWorld import WebWorld, World

from . import consts, items, locations
from . import S3KClient, S3KItems, S3KLocations, S3KRegions, S3KRules, S3KROM
from .S3KOptions import S3KOptions, s3k_option_groups

S3KClient  # Used to avoid an unused import warning on S3KClient


# Every location and item, before filtering by the player's options. These are
# loaded once, when the world is imported.
ALL_LOCATIONS: locations.LocationSet = locations.load_location_set()
ALL_ITEMS: items.ItemSet = items.load_item_set()


class S3KConfigValidationError(Exception):
    """
    Exceptions for S3K-specific post-config ingestion config validation.

    There are some settings which need to be checked by the world itself. They
    will raise this exception type when triggering.
    """


class S3KWebWorld(WebWorld):
    setup_en = Tutorial(
        'Multiworld Setup Guide',
        'A guide to setting up Sonic 3 & Knuckles for Archipelago',
        'English',
        'setup_en.md',
        'setup/en',
        ['murshies']
    )

    tutorials = [setup_en]
    option_groups = s3k_option_groups
    options_preset = {}  # TODO: Define some presets


class S3KWorld(World):
    """
    Sonic 3 & Knuckles is the third mainline game for the Sega Genesis. Play as
    Sonic, Tails, and Knuckles to thwart Dr. Robotnik's plans to steal the
    Master Emerald and relaunch the Death Egg.
    """
    game: str = consts.GAME
    options_dataclass = S3KOptions
    options: S3KOptions
    topology_present: bool = True
    web: WebWorld = S3KWebWorld()

    settings_key = "s3k_settings"
    settings: typing.ClassVar[S3KROM.S3KSettings]

    # Archipelago builds the data package (and its checksum) from these when
    # the world is imported, so they must contain every location and item, not
    # just the ones enabled by a player's options.
    item_name_to_id = {item.name: item.code for item in ALL_ITEMS.all_items}
    location_name_to_id = {loc.display_name: loc.location_id for loc in ALL_LOCATIONS.all_locations}

    def extra_config_validation(self) -> None:
        """
        Do configuration validation that is not handled by the standard options
        classes.
        """
        if (
                self.options.big_rings_goal.value != consts.GOAL_NONE and
                self.options.big_rings_to_check.value == 0
        ):
            raise S3KConfigValidationError(
                "big_rings_to_check must be > 0 when big rings goal is enabled")

        if (
                self.options.big_rings_goal.value == consts.GOAL_NONE and
                self.options.chaos_emeralds_goal.value == consts.GOAL_NONE and
                self.options.super_emeralds_goal.value == consts.GOAL_NONE
        ):
            raise S3KConfigValidationError(
                "No goal is selected. Please set at least one of: "
                "big_rings_goal, chaos_emeralds_goal, or super_emeralds_goal"
            )

    def generate_early(self) -> None:
        self.loc_set = S3KLocations.filter_locations(self, ALL_LOCATIONS)
        self.item_set = S3KItems.filter_items(self, ALL_ITEMS)

        self.extra_config_validation()

        # Determine the starting zone/character here, if one is needed. This
        # needs to happen here because region generation happens before item
        # generation, so we can't rely on the item creation step to handle
        # this.
        self.starting_zone: str = None
        self.starting_item: items.Item = None
        zone_item_list = self.item_set.filter_items(
            lambda item: (items.ITEM_GROUP_CHARACTER in item.groups or
                          items.ITEM_GROUP_LEVEL in item.groups)
        )
        if len(zone_item_list) > 0:
            self.starting_item = self.pick_starting_zone_item(zone_item_list)
            if (
                    self.options.zone_unlocks.value == consts.ZONE_UNLOCKS_ZONES_ONLY or
                    self.options.zone_unlocks.value == consts.ZONE_UNLOCKS_ZONES_AND_CHARACTERS
            ):
                self.starting_zone = self.starting_item.name.split('-')[0].strip()

    def pick_starting_zone_item(self, zone_item_list: list[items.Item]) -> items.Item:
        """
        Given the filtered list of zone/character items, pick a starting
        zone/character.
        """
        zone_deny_list = (
            'Special Stage',
            consts.ZONE_HIDDEN_PALACE,
            consts.ZONE_DOOMSDAY,
            consts.ZONE_KNUCKLES_SKY_SANCTUARY,
        )
        valid_choices = []
        for item in zone_item_list:
            if self.item_is_goal_zone(item):
                continue
            denied = False
            for denied_zone in zone_deny_list:
                if denied_zone in item.name:
                    denied = True
                    break
            if denied:
                continue
            valid_choices.append(item)
        return self.random.choice(valid_choices)

    def item_is_goal_zone(self, item: items.Item) -> bool:
        """
        Determines if an item would unlock a goal zone. Used in item set filtering
        to avoid putting goal zone unlocks into the item pool.
        """
        for goal_value in (
                self.options.big_rings_goal.value,
                self.options.chaos_emeralds_goal.value,
                self.options.super_emeralds_goal.value,
        ):
            if (
                    (goal_value == consts.GOAL_DEATH_EGG and
                     consts.ZONE_DEATH_EGG in item.name) or
                    (goal_value == consts.GOAL_KNUCKLES_SKY_SANCTUARY and
                     consts.ZONE_KNUCKLES_SKY_SANCTUARY in item.name) or
                    (goal_value == consts.GOAL_DOOMSDAY and
                     consts.ZONE_DOOMSDAY in item.name)
            ):
                return True
        return False

    def create_regions(self) -> None:
        S3KRegions.create_regions(self.multiworld, self, self.player, self.loc_set, self.starting_zone)

    def create_items(self) -> None:
        # If one exists, S3KRegions.create_regions needs to know the starting
        # zone so that it doesn't add any access requirements to it.
        S3KItems.create_items(self.multiworld, self, self.player, self.item_set, self.loc_set, self.starting_item)

    def create_item(self, item_name: str) -> S3KItems.S3KItem:
        item = ALL_ITEMS.item_with_name(item_name)
        classification = ItemClassification.filler
        if item.progression:
            classification |= ItemClassification.progression | ItemClassification.useful
        if item.trap:
            classification |= ItemClassification.trap
        return S3KItems.S3KItem(
            name=item.name,
            classification=classification,
            code=item.code,
            player=self.player,
        )

    def get_filler_item_name(self) -> str:
        filler_items = ALL_ITEMS.filter_items(lambda item: item.filler)
        return self.random.choice(filler_items).name

    def set_rules(self) -> None:
        S3KRules.set_rules(self.multiworld, self, self.player, self.loc_set)

    def generate_output(self, output_directory: str) -> None:
        S3KROM.generate_output(self, output_directory)

    def fill_slot_data(self) -> dict[str, typing.Any]:
        # Options whose values are required by the client at runtime.
        return self.options.as_dict(
            'zone_unlocks',
            'big_rings_goal',
            'chaos_emeralds_goal',
            'super_emeralds_goal',
            'big_rings_to_check',
            'death_link',
            'logic_difficulty',
            'enable_invincibility_music',
            'enable_act_completions_per_character',
        )

    def hyper_state_available(self) -> bool:
        """
        Determines whether or not hyper state is obtainable, given the player's
        settings.

        Without any chaos/super emerald hunt goals, the emeralds will be given
        to the player by finding two "Progressive Super State" items. With
        emerald hunt goals enabled, super emeralds will only be available when
        super emerald hunt is enabled. Therefore, enabling chaos emerald hunt
        without super emerald hunt makes hyper state unobtainable. There are a
        few locations which only Hyper Sonic can reach, so the absence of Hyper
        Sonic removes those locations from the pool.
        """
        chaos_emeralds_goal_enabled = self.options.chaos_emeralds_goal.value != consts.GOAL_NONE
        super_emeralds_goal_enabled = self.options.super_emeralds_goal.value != consts.GOAL_NONE
        return (
            (not chaos_emeralds_goal_enabled and not super_emeralds_goal_enabled) or
            (super_emeralds_goal_enabled or not chaos_emeralds_goal_enabled)
        )
