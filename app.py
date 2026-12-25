"""СпортЛЭТИ — прототип серверной логики записи в спортивные секции."""

from dataclasses import dataclass, field


@dataclass
class Section:
    name: str
    coach: str
    capacity: int
    students: list = field(default_factory=list)

    @property
    def free_places(self) -> int:
        return self.capacity - len(self.students)


SECTIONS = {
    "volleyball": Section("Волейбол", "Иванов И.И.", 20),
    "swimming": Section("Плавание", "Петрова А.С.", 12),
    "table_tennis": Section("Настольный теннис", "Сидоров П.П.", 10),
}


def normalize_query(query: str) -> str:
    """Убирает пробелы в начале и конце поискового запроса."""
    return (query or "").strip()


def search_sections(query: str) -> list:
    """Поиск секций по названию. Пустой запрос не выполняется."""
    q = normalize_query(query).lower()
    if not q:
        raise ValueError("Введите поисковый запрос")
    return [s for s in SECTIONS.values() if q in s.name.lower()]


def book(section_id: str, student: str) -> str:
    """Записывает студента в секцию, если есть свободные места."""
    section = SECTIONS.get(section_id)
    if section is None:
        raise KeyError("Секция не найдена")
    if student in section.students:
        return "Вы уже записаны"
    if section.free_places <= 0:
        return "Мест нет"
    section.students.append(student)
    return f"Запись в секцию «{section.name}» оформлена"


if __name__ == "__main__":
    print(book("swimming", "Суейд Ф.С."))
    print([s.name for s in search_sections("  тен ")])
