import math
import typing

from BaseClasses import Item, ItemClassification, MultiWorld
from worlds.AutoWorld import World

from . import consts
from . import items
from . import locations
from .S3KUtil import location_for_goal


class S3KItem(Item):
    game: str = consts.GAME

    def __init__(
            self,
            name: str,
            classification: ItemClassification,
            code: int = None,
            player: int = None,
    ):
        super(S3KItem, self).__init__(name, classification, code, player)


def create_items(
        multiworld: MultiWorld,
        world: World,
        player: int,
        item_set: items.ItemSet,
        loc_set: locations.LocationSet,
        starting_zone: typing.Optional[items.Item],
) -> typing.Optional[str]:
    """
    Given a filtered list of items and the player's settings, add the player's
    items to the item pool.

    This function returns the starting zone, if one exists.
    """
    # This function will place a number of items equal to the number of
    # locations enabled by the player's settings. To determine the filler item
    # count, start with the total number of locations and work backwards,
    # decreasing the count as other items are added to the pool.
    num_filler_items = len(loc_set.all_locations)

    # Place all of the items which must be in specific locations, like master
    # emerald shards. NOTE: `filter_items` guarantees that there will be
    # exactly one goal item in the item set.
    goal_item = item_set.filter_items(
        lambda item: items.ITEM_GROUP_GOAL in item.groups
    )[0]
    goals_placed = 0
    if world.options.big_rings_goal.value != consts.GOAL_NONE:
        goal_loc = location_for_goal(
            loc_set, world.options.big_rings_goal.value)
        multiworld.get_location(goal_loc.display_name, player).place_locked_item(
            world.create_item(goal_item.name))
        num_filler_items -= 1
        goals_placed += 1
    if world.options.chaos_emeralds_goal.value != consts.GOAL_NONE:
        goal_loc = location_for_goal(
            loc_set, world.options.chaos_emeralds_goal.value)
        multiworld.get_location(goal_loc.display_name, player).place_locked_item(
            world.create_item(goal_item.name))
        num_filler_items -= 1
        goals_placed += 1
    if world.options.super_emeralds_goal.value != consts.GOAL_NONE:
        goal_loc = location_for_goal(
            loc_set, world.options.super_emeralds_goal.value)
        multiworld.get_location(goal_loc.display_name, player).place_locked_item(
            world.create_item(goal_item.name))
        num_filler_items -= 1
        goals_placed += 1
    multiworld.completion_condition[player] = lambda state: state.has(
        goal_item.name, player, goals_placed)

    itempool: list[S3KItem] = []

    # Add chaos emeralds to the pool
    num_chaos_emeralds = 0
    if world.options.chaos_emeralds_goal.value != consts.GOAL_NONE:
        num_chaos_emeralds = consts.EMERALDS_FOR_CHAOS_HUNT
    if world.options.super_emeralds_goal.value != consts.GOAL_NONE:
        num_chaos_emeralds = consts.EMERALDS_FOR_SUPER_HUNT
    for i in range(0, num_chaos_emeralds):
        itempool.append(world.create_item(consts.ITEM_CHAOS_EMERALD))
    num_filler_items -= num_chaos_emeralds
    if num_chaos_emeralds == 0:
        # No emerald goals enabled. Instead, add two "Progressive Super State"
        # items to the item pool per character.
        super_state_items = item_set.filter_items(
            lambda item: items.ITEM_GROUP_SUPER_STATE in item.groups)
        for item in super_state_items:
            itempool.append(world.create_item(item.name))
            itempool.append(world.create_item(item.name))
            num_filler_items -= 2

    # Add the zone/character items based on the player's
    # settings. `filter_items` has already taken care of putting the correct
    # items in the item set.
    zone_items = item_set.filter_items(
        lambda item: (items.ITEM_GROUP_CHARACTER in item.groups or
                      items.ITEM_GROUP_LEVEL in item.groups)
    )
    s3k_starting_zone_item: S3KItem = None
    if len(zone_items) > 0:
        # If the player has all zones and characters unlocked as part of their
        # settings, there will be no zone items, and therefore also no need to
        # give them a starting zone/character.
        for item in zone_items:
            s3k_item = world.create_item(item.name)
            if item.code == starting_zone.code:
                assert s3k_starting_zone_item is None
                s3k_starting_zone_item = s3k_item
            else:
                itempool.append(s3k_item)
        num_filler_items -= len(zone_items) - 1  # Starting item is not in the pool
        # Give the player the starting zone/character
        assert s3k_starting_zone_item is not None

    # Only traps and filler items are now left. Determine how many traps should
    # be added based on `trap_weight_percentage` from the player's
    # configuration, and then randomly pick from the set of traps for each one.
    if world.options.traps_enabled:
        num_traps = math.floor(num_filler_items * world.options.trap_weight_percentage.value / 100.0)
        num_filler_items -= num_traps
        traps = item_set.filter_items(lambda item: item.trap)
        for _ in range(num_traps):
            itempool.append(world.create_item(world.random.choice(traps).name))

    # Finally, randomly select filler items to fill in the rest.
    filler_items = item_set.filter_items(lambda item: item.filler)
    for _ in range(num_filler_items):
        itempool.append(world.create_item(world.random.choice(filler_items).name))

    multiworld.itempool += itempool
    if s3k_starting_zone_item is not None:
        world.push_precollected(s3k_starting_zone_item)

    return starting_zone


def filter_items(world: World, item_set: items.ItemSet) -> items.ItemSet:
    """
    Given the entire set of possible items, create a filtered item set which
    only includes the items enabled by the player's settings.
    """
    item_code_set: set[int] = set()

    # Determine how many goals are enabled. This will determine which goal item
    # is added to the filtered item set.
    num_enabled_goals = 0
    if world.options.big_rings_goal.value != consts.GOAL_NONE:
        num_enabled_goals += 1
    if world.options.chaos_emeralds_goal.value != consts.GOAL_NONE:
        num_enabled_goals += 1
    if world.options.super_emeralds_goal.value != consts.GOAL_NONE:
        num_enabled_goals += 1

    # There will always be at least one goal item (master emerald/master
    # emerald shard) in the item pool.
    if num_enabled_goals == 1:
        matching = item_set.filter_items(
            lambda item: (items.ITEM_GROUP_GOAL in item.groups and
                          items.ITEM_GROUP_MULTIGOAL not in item.groups)
        )
    else:
        matching = item_set.filter_items(
            lambda item: items.ITEM_GROUP_MULTIGOAL in item.groups
        )
    assert len(matching) == 1
    item_code_set.add(matching[0].code)

    # Add either emeralds to the pool if one of the emerald hunt goals is
    # enabled, or add progressive super state items.
    emeralds_goal_enabled = (
        world.options.chaos_emeralds_goal.value != consts.GOAL_NONE or
        world.options.super_emeralds_goal.value != consts.GOAL_NONE
    )
    if emeralds_goal_enabled:
        matching = item_set.filter_items(
            lambda item: items.ITEM_GROUP_CHAOS_EMERALD in item.groups)
        item_code_set.update(item.code for item in matching)
    else:
        matching = item_set.filter_items(
            lambda item: items.ITEM_GROUP_SUPER_STATE in item.groups)
        item_code_set.update(item.code for item in matching)

    # All zones have one "complete" location per act, meaning every zone will
    # have at least one enabled location regardless of what settings the player
    # picks. The exceptions are the special stages - they each have two pickups
    # (getting a perfect and beating the stage), both of which can be turned
    # off in the player settings. This exception has been made for the case
    # where the player simply does not want to do special stages. In this case,
    # completely remove special stages from the item pool.
    special_stages_enabled = (
        world.options.enable_special_stage_emerald_locations or
        world.options.enable_special_stage_perfect_locations
    )

    def special_stage_filter(item: items.Item) -> bool:
        return special_stages_enabled or 'Special Stage' not in item.name

    # Next, add the zone & character items depending on what the player
    # selected in their configuration for zone_unlocks. Note that no items are
    # added for ZONE_UNLOCKS_ALL_UNLOCKED, since all characters and zones will
    # be available to the player at the start of the game.
    if world.options.zone_unlocks.value == consts.ZONE_UNLOCKS_CHARACTERS_ONLY:
        # Sonic/Tails/Knuckles items that each unlock all zones for the given
        # character
        matching = item_set.filter_items(
            lambda item: (items.ITEM_GROUP_CHARACTER in item.groups and
                          items.ITEM_GROUP_LEVEL not in item.groups and
                          not world.item_is_goal_zone(item))
        )
        item_code_set.update(item.code for item in matching)
    elif world.options.zone_unlocks.value == consts.ZONE_UNLOCKS_ZONES_AND_CHARACTERS:
        # Per-character, per-zone items, for example Angel Island Zone - Sonic
        matching = item_set.filter_items(
            lambda item: (items.ITEM_GROUP_CHARACTER in item.groups and
                          items.ITEM_GROUP_LEVEL in item.groups and
                          not world.item_is_goal_zone(item) and
                          special_stage_filter(item))
        )
        item_code_set.update(item.code for item in matching)
    elif world.options.zone_unlocks.value == consts.ZONE_UNLOCKS_ZONES_ONLY:
        # Zone items that unlock a single zone for all characters
        matching = item_set.filter_items(
            lambda item: (items.ITEM_GROUP_CHARACTER not in item.groups and
                          items.ITEM_GROUP_LEVEL in item.groups and
                          not world.item_is_goal_zone(item) and
                          special_stage_filter(item))
        )
        item_code_set.update(item.code for item in matching)

    # Add trap items, if enabled
    if world.options.traps_enabled:
        matching = item_set.filter_items(
            lambda item: item.trap
        )
        item_code_set.update(item.code for item in matching)

    # Filler items are always be included
    matching = item_set.filter_items(
        lambda item: item.filler
    )
    item_code_set.update(item.code for item in matching)

    return items.ItemSet([
        item
        for item in item_set.all_items
        if item.code in item_code_set
    ])
