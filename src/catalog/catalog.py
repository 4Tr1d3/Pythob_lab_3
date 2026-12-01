from .errors import DuplicateIDError, InvalidEntityError, ItemNotFoundError
from .models import AircraftPart


# СОЗДАЕМ КЛАСС КАТАЛОГ, В НЕМ СОЗДАЕМ ПУСТОЙ СЛОВАРЬ
class Catalog:
    def __init__(self) -> None:
        self.dict_parts = {}

    def add(self, item) -> None:
        """ДОБАВЛЯЕМ ОБЪЕКТ"""
        # И ПРОВОДИМ ПРОВЕРКУ НА ВЕРНОСТЬ ДАННЫХ ПРИ СОЗДАНИИ
        if not isinstance(item, AircraftPart):
            raise InvalidEntityError(
                "Можно добавлять только объекты AircraftPart")
        elif item.item_id in self.dict_parts:
            raise DuplicateIDError("Этот ID уже занят")
        else:
            self.dict_parts[item.item_id] = item

    def get(self, item_id) -> AircraftPart:
        """ПОЛУЧАЕМ ОБЪЕКТ ПО ID"""
        if item_id not in self.dict_parts:
            raise ItemNotFoundError("Нету объекта с таким ID")
        else:
            return self.dict_parts[item_id]

    def remove(self, item_id) -> None:
        """УДАЛЯЕМ ОБЪЕКТ ПО ID"""
        if item_id not in self.dict_parts:
            raise ItemNotFoundError("Нету объекта с таким ID")
        else:
            del self.dict_parts[item_id]

    def find_by_category(self, category) -> list:
        """ПОИСК ПО КАТЕГОРИИ"""
        if not isinstance(category, str):
            raise InvalidEntityError("Категория поиска должна быть строкой")
        if category.strip() == "":
            raise InvalidEntityError("Категория поиска не может быть пустой")
        found_parts = []
        for i in self.dict_parts.values():
            if i.category.lower() == category.lower():
                found_parts.append(i)
        return found_parts

    def find_by_name(self, name) -> list:
        """ПОИСК ПО ИМЕНИ"""
        if not isinstance(name, str):
            raise InvalidEntityError("Имя должно быть строкой")
        if name.strip() == "":
            raise InvalidEntityError("Имя не может быть пустым")
        found_parts = []
        for i in self.dict_parts.values():
            if i.name.lower() == name.lower():
                found_parts.append(i)
        return found_parts

    def __len__(self) -> int:
        """КОЛИЧЕСТВО ОБЪЕКТОВ"""
        return len(self.dict_parts)

    def __iter__(self) -> iter:
        """ПЕРЕБОР ЗНАЧЕНИЙ"""
        return iter(self.dict_parts.values())

    def __contains__(self, item_id) -> bool:
        """ПРОВЕРКА НА СУЩЕСТВОВАНИЕ ОБЪЕКТА"""
        return item_id in self.dict_parts
