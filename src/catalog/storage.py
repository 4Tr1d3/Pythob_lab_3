import json

from .catalog import Catalog
from .errors import (
    DamagedFileError,
    DuplicateIDError,
    InvalidEntityError,
    UnsupportedVersionError,
)
from .models import AircraftPart


def save_catalog(catalog, file_path) -> None:
    """СОХРАНЕНИЕ В JSON"""
    items = []
    for part in catalog:
        items.append(
            {
                "name": part.name,
                "item_id": part.item_id,
                "category": part.category,
                "year": part.year,
                "weight": part.weight,
                "material": part.material
            }
        )
    data = {
        "format_version": 1,
        "items": items
    }
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


def load_catalog(file_path) -> Catalog:
    """ЗАГРУЗКА ДАННЫХ ИЗ JSON"""
    try:
        with open(file_path, encoding="utf-8") as file:
            try:
                data = json.load(file)
            except json.JSONDecodeError as error:
                raise DamagedFileError("Ошибка JSON файла") from error
            if not isinstance(data, dict):
                raise DamagedFileError("Корень JSON должен быть словарем")
            version = data.get("format_version")
            items = data.get("items")
            if not isinstance(items, list):
                raise DamagedFileError("Поле items должно быть списком")
            if not isinstance(version, int) or isinstance(version, bool):
                raise DamagedFileError("Версия должна быть числом")
            elif version != 1:
                raise UnsupportedVersionError("Поддерживаемая версия только 1")
            catalog = Catalog()
            # СОЗДАЮ ПУСТОЙ КАТАЛОГ, ЧТОБЫ ПРИ ПОВРЕЖДЕННЫЙ НЕ МЕНЯЛ СТАРЫЙ
            for item_data in items:
                # ИДЕМ ПО СПИСКУ И ДОБАВЛЯЕМ В КАТАЛОГ
                part = AircraftPart(
                    name=item_data["name"],
                    item_id=item_data["item_id"],
                    category=item_data["category"],
                    year=item_data["year"],
                    weight=item_data["weight"],
                    material=item_data["material"]
                )
                catalog.add(part)
            return catalog
    except FileNotFoundError as error:
        raise DamagedFileError("Неверный путь к файлу") from error
    except (KeyError, TypeError) as error:
        raise DamagedFileError("Файл содержит некорректные данные") from error
    except DuplicateIDError as error:
        raise DamagedFileError("ID не может повторяться") from error
    except InvalidEntityError as error:
        raise DamagedFileError("Можно добавлять только объекты Aircraft") from error
