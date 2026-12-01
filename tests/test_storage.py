import json

import pytest

from catalog.catalog import Catalog
from catalog.errors import DamagedFileError, UnsupportedVersionError
from catalog.models import AircraftPart
from catalog.storage import load_catalog, save_catalog


def test_save_load_catalog(tmp_path):
    catalog = Catalog()
    part1 = AircraftPart(name="Лопатка компрессора", item_id="item-7319",
                         category="Двигатель", year=2027, weight=827.5,
                         material="Титан")
    part2 = AircraftPart(name="Турбина", item_id="item-7320",
                         category="Двигатель", year=2025, weight=50.0,
                         material="Алюминий")

    catalog.add(part1)
    catalog.add(part2)

    file_path = tmp_path / "catalog.json"
    save_catalog(catalog, file_path)

    loaded_catalog = load_catalog(file_path)

    assert loaded_catalog.__len__() == 2
    assert loaded_catalog.get("item-7319") == part1
    assert loaded_catalog.get("item-7320") == part2


def test_load_damaged_json(tmp_path):
    file_path = tmp_path / "damaged.json"
    with open(file_path, 'w', encoding='utf-8') as file:
        file.write('{"format_version": 1, "items": [')

    with pytest.raises(DamagedFileError):
        load_catalog(file_path)


def test_load_unsupported_version(tmp_path):
    file_path = tmp_path / "unsupported_version.json"
    with open(file_path, 'w', encoding='utf-8') as file:
        json.dump({"format_version": 2, "items": []}, file)

    with pytest.raises(UnsupportedVersionError):
        load_catalog(file_path)


def test_load_error_not_change_catalog(tmp_path):
    catalog = Catalog()
    part1 = AircraftPart(name="Лопатка компрессора", item_id="item-7319",
                         category="Двигатель", year=2027, weight=827.5,
                         material="Титан")
    catalog.add(part1)

    file_path = tmp_path / "damaged.json"
    with open(file_path, 'w', encoding='utf-8') as file:
        file.write('{"format_version": 1, "erosq')

    with pytest.raises(DamagedFileError):
        load_catalog(file_path)

    assert catalog.__len__() == 1
    assert catalog.get("item-7319") == part1
