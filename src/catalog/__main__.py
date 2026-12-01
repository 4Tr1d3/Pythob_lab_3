from .catalog import Catalog
from .models import AircraftPart
from .storage import load_catalog, save_catalog


def main() -> None:
    """СОЗДАЕМ ОБЪЕКТЫ И ДОБАВЛЯЕМ В КАТАЛОГ"""
    part = AircraftPart(name="Лопатка компрессора", item_id="item-7319",
                        category="Двигатель", year=2027, weight=827.5,
                        material="Титан")
    part2 = AircraftPart(name="Турбина", item_id="item-7320",
                         category="Двигатель", year=2025, weight=float("nan"),
                         material="Алюминий")
    part3 = AircraftPart(name="Шасси", item_id="item-7321",
                         category="Ходовая часть", year=2026, weight=1200.0,
                         material="Композит")
    catalog = Catalog()

    catalog.add(part)
    catalog.add(part2)
    catalog.add(part3)

    print("=== КАТАЛОГ АВИАЦИОННЫХ ДЕТАЛЕЙ ===")

    print("\nКоличество деталей:", catalog.__len__())
    print("\nВсе детали:")
    for part in catalog:
        print(part)

    print("\nПроверка наличия детали:")
    print("item-7319" in catalog)
    print("item-9999" in catalog)

    print("\nПолучение детали по ID:")
    print(catalog.get("item-7319"))

    print("\nПоиск по категории «Двигатель»:")
    for part in catalog.find_by_category("Двигатель"):
        print(part)

    print("\nПоиск по названию «турбина»:")
    for part in catalog.find_by_name("турбина"):
        print(part)

    print("\nУдаляем деталь item-7321:")
    catalog.remove("item-7321")

    print("Количество деталей после удаления:", catalog.__len__())

    print("\nСохраняем каталог в JSON:")
    save_catalog(catalog, "catalog.json")

    print("\nЗагружаем каталог из JSON:")
    new_catalog = load_catalog("catalog.json")

    print("Количество загруженных деталей:", new_catalog.__len__())
    print("\nСодержимое загруженного каталога:")

    for part in new_catalog:
        print(part)


if __name__ == "__main__":
    main()
