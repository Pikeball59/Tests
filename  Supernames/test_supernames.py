import supernames

def test_find_common_mentors():
    """Тест поиска общих преподавателей"""
    results = supernames.find_common_mentors()

    # Проверяю, что есть 6 результатов
    assert len(results) == 6

    # Проверяю, что каждая строка содержит правильный формат
    for result in results:
        assert "На курсах '" in result
        assert "' и '" in result
        assert "' преподают: " in result

    # Проверяю конкретные курсы
    courses_present = False
    for result in results:
        if "Python-разработчик с нуля" in result and "Java-разработчик с нуля" in result:
            courses_present = True
            assert "Антон" in result or "Евгений" in result or "Максим" in result
    assert courses_present

def test_find_common_mentors_content():
    """Тест результатов"""
    results = supernames.find_common_mentors()

    # Проверяю, что есть ожидаемые пары курсов
    expected_pairs = [
        ("Python-разработчик с нуля", "Java-разработчик с нуля"),
        ("Python-разработчик с нуля", "Fullstack-разработчик на Python"),
        ("Python-разработчик с нуля", "Frontend-разработчик с нуля"),
        ("Java-разработчик с нуля", "Fullstack-разработчик на Python"),
        ("Java-разработчик с нуля", "Frontend-разработчик с нуля"),
        ("Fullstack-разработчик на Python", "Frontend-разработчик с нуля")
    ]

    for course1, course2 in expected_pairs:
        pair_found = False
        for result in results:
            if course1 in result and course2 in result:
                pair_found = True
                break
        assert pair_found, f"Пара курсов '{course1}' и '{course2}' не найдена"

def test_find_common_mentors_no_duplicates():
    """Тест на то, что нет дубликатов пар"""
    results = supernames.find_common_mentors()

    # Проверяю, что пары только уникальные
    courses_mentioned = []
    for result in results:
        parts = result.split("'")
        course1 = parts[1]
        course2 = parts[3]

        # Проверяю, что такая пара еще не встречалась в обратном порядке
        reverse_pair = (course2, course1)
        assert (course1, course2) not in courses_mentioned
        assert reverse_pair not in courses_mentioned

        courses_mentioned.append((course1, course2))

if __name__ == '__main__':
    test_find_common_mentors()
    test_find_common_mentors_content()
    test_find_common_mentors_no_duplicates()
    print("Все тесты Supernames прошли успешно! ✅")