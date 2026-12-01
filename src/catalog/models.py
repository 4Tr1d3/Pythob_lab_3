from dataclasses import dataclass

from .errors import InvalidEntityError


# СОЗДАЕМ КЛАСС С ХАРАКТЕРИСТИКАМИ
@dataclass
class AircraftPart:
    name: str
    item_id: str
    category: str
    year: int
    weight: float
    material: str
    def __post_init__(self):
        """ФУНКЦИЯ ДЛЯ ВАЛИДАЦИИ ПОЛУЧЕННЫЙ ДАННЫХ"""
        if not isinstance(self.name, str):
            raise InvalidEntityError("Название детали должно быть строкой")
        elif self.name.strip() == "":
            raise InvalidEntityError("Название не может быть пустым")
        elif not isinstance(self.item_id, str):
            raise InvalidEntityError("ID не может быть пустым")
        elif self.item_id[:5] != "item-":
            raise InvalidEntityError("ID должен начинаться с item-")
        elif not self.item_id[5:].isdigit():
            raise InvalidEntityError("ID после item- должно быть числом")
        elif not isinstance(self.category, str):
            raise InvalidEntityError("Категория должна быть строкой")
        elif self.category.strip() == "":
            raise InvalidEntityError("Категория не может быть пустой")
        elif isinstance(self.year, bool) or not isinstance(self.year, int):
            raise InvalidEntityError("Год должен быть числом")
        elif self.year > 2027:
            raise InvalidEntityError("Год не может быть позже 2027")
        elif self.year <= 0:
            raise InvalidEntityError("Год должен быть положительным")
        elif isinstance(self.weight, bool) or not isinstance(self.weight, (float, int)):
            raise InvalidEntityError("Масса должна быть числом")
        elif not 0 < self.weight < float("inf"):
            raise InvalidEntityError("Масса должна быть положительной")
        elif not isinstance(self.material, str):
            raise InvalidEntityError("Материал должен быть строкой")
        elif self.material.strip() == "":
            raise InvalidEntityError("Материал не может быть пустым")