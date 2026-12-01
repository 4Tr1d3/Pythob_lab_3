import pytest

from catalog.catalog import Catalog
from catalog.errors import DuplicateIDError, ItemNotFoundError
from catalog.models import AircraftPart


def test_add_get_len():
    catalog = Catalog()
    part = AircraftPart(name="Лопатка компрессора", item_id="item-7319",
                        category="Двигатель", year=2027, weight=827.5,
                        material="Титан")

    catalog.add(part)

    assert catalog.__len__() == 1
    assert catalog.get("item-7319") == part


def test_add_duplicate_id():
    catalog = Catalog()
    part1 = AircraftPart(name="Лопатка компрессора", item_id="item-7319",
                         category="Двигатель", year=2027, weight=827.5,
                         material="Титан")
    part2 = AircraftPart(name="Турбина", item_id="item-7319",
                         category="Двигатель", year=2025, weight=50.0,
                         material="Алюминий")

    catalog.add(part1)

    with pytest.raises(DuplicateIDError):
        catalog.add(part2)


def test_remove():
    catalog = Catalog()
    part = AircraftPart(name="Лопатка компрессора", item_id="item-7319",
                        category="Двигатель", year=2027, weight=827.5, material="Титан")

    catalog.add(part)
    catalog.remove("item-7319")

    assert catalog.__len__() == 0
    with pytest.raises(ItemNotFoundError):
        catalog.get("item-7319")


def test_find_by_category():
    catalog = Catalog()
    part1 = AircraftPart(name="Лопатка компрессора", item_id="item-7319",
                         category="Двигатель", year=2027, weight=827.5,
                         material="Титан")
    part2 = AircraftPart(name="Турбина", item_id="item-7320",
                         category="Двигатель", year=2025, weight=50.0,
                         material="Алюминий")
    part3 = AircraftPart(name="Шасси", item_id="item-7321",
                         category="Ходовая часть", year=2026, weight=300.0,
                         material="Композит")

    catalog.add(part1)
    catalog.add(part2)
    catalog.add(part3)

    result = catalog.find_by_category("Двигатель")
    assert result.__len__() == 2
    assert part1 in result
    assert part2 in result


def test_find_by_name():
    catalog = catalog = Catalog()
    part1 = AircraftPart(name="Лопатка компрессора", item_id="item-7319",
                         category="Двигатель", year=2027, weight=827.5,
                         material="Титан")

    catalog.add(part1)

    result = catalog.find_by_name("Лопатка компрессора")
    assert result.__len__() == 1
    assert part1 in result


def test_find_returns_independent_list():
    catalog = Catalog()
    part1 = AircraftPart(name="Лопатка компрессора", item_id="item-7319",
                         category="Двигатель", year=2027, weight=827.5,
                         material="Титан")

    catalog.add(part1)

    result = catalog.find_by_category("Двигатель")
    result.remove(part1)

    assert catalog.__len__() == 1
    assert catalog.get("item-7319") == part1


def test_iteration_order():
    catalog = Catalog()
    part1 = AircraftPart(name="Лопатка компрессора", item_id="item-7319",
                         category="Двигатель", year=2027, weight=827.5, 
                         material="Титан")
    part2 = AircraftPart(name="Турбина", item_id="item-7320",
                         category="Двигатель", year=2025, weight=50.0,
                         material="Алюминий")
    part3 = AircraftPart(name="Шасси", item_id="item-7321",
                         category="Ходовая часть", year=2026, weight=300.0,
                         material="Композит")

    catalog.add(part1)
    catalog.add(part2)
    catalog.add(part3)

    result = []
    for part in catalog:
        result.append(part.item_id)
    assert result == [part1.item_id, part2.item_id, part3.item_id]


def test_remove_missing_item():
    catalog = Catalog()
    part = AircraftPart(name="Лопатка компрессора", item_id="item-7319",
                        category="Двигатель", year=2027, weight=827.5,
                        material="Титан")

    catalog.add(part)

    with pytest.raises(ItemNotFoundError):
        catalog.remove("item-9999")
