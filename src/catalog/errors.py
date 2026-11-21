class CatalogError(Exception):
    """ОШИБКИ В КАТАЛОГЕ"""
class InvalidEntityError(CatalogError):
    """ОШИБКА НЕВЕРНОЙ СУЩНОСТИ"""
class DuplicateIDError(CatalogError):
    """ОШИБКА ДУБЛИКАТА ID"""
class ItemNotFoundError(CatalogError):
    """ОШИБКА ОБЪЕКТ НЕ НАЙДЕН"""
class UnsupportedVersionError(CatalogError):
    """ОШИБКА НЕПОДДЕРЖИВАЕМОЙ ВЕРСИИ ФОРМАТА"""
class DamagedFileError(CatalogError):
    """ОШИБКА ПОВРЕЖДЕННОГО ФАЙЛА"""