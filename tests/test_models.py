import pytest

from catalog.errors import InvalidEntityError
from catalog.models import AircraftPart


def test_create_part_():
    part = AircraftPart(name="Лопатка компрессора", item_id="item-7319",
                        category="Двигатель", year=2027, weight=827.5,
                        material="Титан")

    assert part.name == "Лопатка компрессора"
    assert part.item_id == "item-7319"
    assert part.category == "Двигатель"
    assert part.year == 2027
    assert part.weight == 827.5
    assert part.material == "Титан"


def test_create_invalid_part():
    with pytest.raises(InvalidEntityError):
        AircraftPart(name="", item_id="item-7319", category="Двигатель",
                     year=2027, weight=827.5, material="Титан")
