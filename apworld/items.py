# This file contains information for parsing and accessing items (things that
# can be obtained during a game).

from dataclasses import dataclass
import importlib.resources
import typing
import yaml

ITEM_CHAOS_EMERALD = 'Chaos Emerald'
ITEM_PROGRESSIVE_SUPER_STATE = 'Progressive Super State'

ITEM_GROUP_CHAOS_EMERALD = 'ChaosEmerald'
ITEM_GROUP_CHARACTER = 'Character'
ITEM_GROUP_GOAL = 'Goal'
ITEM_GROUP_ITEM_BOX = 'ItemBox'
ITEM_GROUP_LEVEL = 'Level'
ITEM_GROUP_MULTIGOAL = 'Multigoal'
ITEM_GROUP_SONIC = 'Sonic'
ITEM_GROUP_TAILS = 'Tails'
ITEM_GROUP_KNUCKLES = 'Knuckles'
ITEM_GROUP_SUPER_STATE = 'SuperState'

ITEM_GROUPS = (
    ITEM_GROUP_CHAOS_EMERALD,
    ITEM_GROUP_CHARACTER,
    ITEM_GROUP_GOAL,
    ITEM_GROUP_ITEM_BOX,
    ITEM_GROUP_LEVEL,
    ITEM_GROUP_MULTIGOAL,
    ITEM_GROUP_SONIC,
    ITEM_GROUP_TAILS,
    ITEM_GROUP_KNUCKLES,
    ITEM_GROUP_SUPER_STATE,
)


@dataclass
class Item:
    name: str
    code: int
    description: typing.Optional[str]
    groups: list[str]
    progression: bool
    filler: bool
    trap: bool


class ItemSet:
    _items: dict[str, Item]

    def __init__(self, items: typing.Iterable[Item]) -> typing.Self:
        self._items = {}
        for item in items:
            self._items[item.name] = item

    @staticmethod
    def from_file(filename: str, validator: typing.Callable = None) -> typing.Self:
        with open(filename, 'r') as f:
            data = yaml.safe_load(f)
            if validator is not None:
                file_schema = {
                    '$schema': 'https://json-schema.org/draft/2020-12/schema',
                    '$id': 'https://github.com/murshies/S3K_Archipelago/apworld/items.schema.json',
                    'type': 'array',
                    'items': {
                        'type': 'object',
                        'properties': {
                            'name': {'type': 'string'},
                            'description': {
                                'type': ['string', 'null'],
                                'default': None,
                            },
                            'groups': {
                                'type': 'array',
                                'items': {
                                    'type': 'string',
                                    'enum': list(ITEM_GROUPS)
                                }
                            },
                            'progression': {
                                'type': 'boolean',
                                'default': False
                            },
                            'filler': {
                                'type': 'boolean',
                                'default': False
                            },
                            'trap': {
                                'type': 'boolean',
                                'default': False
                            }
                        },
                        'required': ['name', 'groups'],
                        'additionalProperties': False
                    }
                }
                validator(data, file_schema)
        items: typing.Iterable[Item] = []
        code = 1
        for entry in data:
            items.append(Item(
                name=entry['name'],
                code=code,
                description=entry.get('description'),
                groups=entry['groups'],
                progression=entry.get('progression', False),
                filler=entry.get('filler', False),
                trap=entry.get('trap', False)
            ))
            code += 1
        return ItemSet(items)

    @property
    def all_items(self) -> list[Item]:
        return list(self._items.values())

    def filter_items(self, *filters: list[typing.Callable]) -> list[Item]:
        return [
            item
            for item in self._items.values()
            if all(filt(item) for filt in filters)
        ]

    def item_with_name(self, item_name: str) -> Item:
        return self._items[item_name]


def load_item_set() -> ItemSet:
    item_yaml_filename = importlib.resources.files(__package__) / 'items.yaml'
    with importlib.resources.as_file(item_yaml_filename) as items_file:
        return ItemSet.from_file(items_file)
