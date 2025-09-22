import vote

def test_vote_basic():
    """Тестирую основные случаи голосования"""
    assert vote.vote([1,1,1,2,3]) == 1
    assert vote.vote([1,2,3,2,2]) == 2

def test_vote_edge_cases():
    """Тестирую остальные случаи"""
    assert vote.vote([5]) == 5
    assert vote.vote([]) == None
    assert vote.vote([1,2,3,4]) == 1

if __name__ == '__main__':
    # Запуск всех тестов
    test_vote_basic()
    test_vote_edge_cases()
    print("Все тесты Vote прошли успешно! ✅")