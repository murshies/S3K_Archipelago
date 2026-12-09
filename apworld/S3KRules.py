from BaseClasses import MultiWorld
from worlds.AutoWorld import World
from worlds.generic.Rules import add_rule, CollectionRule

from . import consts, locations, S3KOptions


def loc_requirement_to_rule(
        world: World,
        player: int,
        loc_set: locations.LocationSet,
        loc: locations.Location,
        req: locations.LocationRequirement,
) -> CollectionRule:
    """
    Translate a single LocatonRequirement into a rules function.

    The properties of a single LocationRequirement are given an "and"
    relationship, i.e. a player must meet all of the requirements of a
    LocationRequirement in order to check the associated Location.
    """
    if world.options.logic_difficulty.value == S3KOptions.LogicDifficulty.option_standard and \
       req.difficulty == consts.LOGIC_HARD:
        # If the requirement is too hard for the player's settings, consider it
        # unachievable without considering any of its other attributes.
        return lambda state: False

    reqs: list[CollectionRule] = []

    # Handle the character of the location requirement. Note that having all
    # zones/characters unlocked from the start
    # (i.e. consts.ZONE_UNLOCKS_ALL_UNLOCKED) means there is no character-based
    # rule that needs to be followed, so no function is added here.
    if world.options.zone_unlocks.value == consts.ZONE_UNLOCKS_CHARACTERS_ONLY:
        reqs.append(lambda state: state.has(req.character, player))
    elif world.options.zone_unlocks.value == consts.ZONE_UNLOCKS_ZONES_AND_CHARACTERS:
        zone_item_name = f"{loc.zone} - {req.character}"
        reqs.append(lambda state: state.has(zone_item_name, player))
    elif world.options.zone_unlocks.value == consts.ZONE_UNLOCKS_ZONES_ONLY:
        zone_item = (
            consts.ZONE_SKY_SANCTUARY
            if loc.zone == consts.ZONE_KNUCKLES_SKY_SANCTUARY else loc.zone)
        reqs.append(lambda state, zone_item=zone_item: state.has(zone_item, player))

    if req.super_state is not None:
        emeralds_goal_enabled = (
            world.options.chaos_emeralds_goal.value != consts.GOAL_NONE or
            world.options.super_emeralds_goal.value != consts.GOAL_NONE
        )

        if emeralds_goal_enabled:
            # There are emerald items to collect.
            if req.character == consts.CHARACTER_TAILS:
                # Tails needs super emeralds to go super at all.
                emerald_count = consts.EMERALDS_FOR_SUPER_HUNT
            elif req.super_state == consts.SUPER_STATE_SUPER:
                emerald_count = consts.EMERALDS_FOR_CHAOS_HUNT
            else:  # hyper state
                emerald_count = consts.EMERALDS_FOR_SUPER_HUNT
            if emerald_count == consts.EMERALDS_FOR_SUPER_HUNT and not world.hyper_state_available():
                # Super emeralds are required for this rule, but do not exist given
                # the player's settings.
                return lambda state: False
            else:
                reqs.append(lambda state: state.has(
                    consts.ITEM_CHAOS_EMERALD, player, emerald_count))
        else:
            # Otherwise, the the player has "Progressive Super State" items to
            # collect.
            super_state_item = f'{consts.ITEM_PROGRESSIVE_SUPER_STATE} - {req.character}'
            if req.character == consts.CHARACTER_TAILS:
                # Tails needs super emeralds to go super at all.
                super_states_required = 2
            elif req.super_state == consts.SUPER_STATE_SUPER:
                super_states_required = 1
            else:  # hyper state
                super_states_required = 2
            reqs.append(lambda state: state.has(
                super_state_item, player, super_states_required))

    return lambda state: all(req(state) for req in reqs)


def loc_requirements_to_rule(
        world: World,
        player: int,
        loc_set: locations.LocationSet,
        loc: locations.Location,
) -> CollectionRule:
    """
    Translate the Location's requirements into a rules function.

    Each Location has a list of requirements associated with it. These are
    given an "or" relationship, i.e. the player must meet one of the
    requirements in order to check the location. This function translates that
    list of requirements into a function which can be passed to Archipelago's
    `add_rule` function.
    """
    if len(loc.requirements) == 0:
        return lambda state: True
    elif is_enabled_goal_zone(world, loc.zone):
        # Do not do any of the requirement translation if this location is in a
        # goal zone. The region logic will take care of making sure that the
        # locations are only reachable when the target goal has been achieved.
        return lambda state: True
    else:
        return lambda state: any(
            loc_requirement_to_rule(world, player, loc_set, loc, req)(state)
            for req in loc.requirements
        )


def set_rules(
        multiworld: MultiWorld,
        world: World,
        player: int,
        loc_set: locations.LocationSet,
) -> None:
    """
    Add all of the rules for this game to the multiworld.

    At this point, location_set will already be filtered to only include
    locations that are enabled by the player's settings, so there is not need
    to do those sorts of checks here.
    """
    for loc in loc_set.all_locations:
        add_rule(multiworld.get_location(loc.display_name, player),
                 loc_requirements_to_rule(world, player, loc_set, loc))


def is_enabled_goal_zone(world: World, zone: str) -> bool:
    option_to_str: dict[int, str] = {
        consts.GOAL_DEATH_EGG: consts.ZONE_DEATH_EGG,
        consts.GOAL_DOOMSDAY: consts.ZONE_DOOMSDAY,
        consts.GOAL_KNUCKLES_SKY_SANCTUARY: consts.ZONE_KNUCKLES_SKY_SANCTUARY,
        consts.GOAL_NONE: 'none',
    }
    return (
        option_to_str[world.options.big_rings_goal.value] == zone or
        option_to_str[world.options.chaos_emeralds_goal.value] == zone or
        option_to_str[world.options.super_emeralds_goal.value] == zone
    )
