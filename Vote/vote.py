def vote(votes):
    # Словарь для подсчета количества каждого числа
    count = {}
    for num in votes:
        if num in count:
            count[num] += 1
        else:
            count[num] = 1

    # Ищем число с максимальным количеством повторений
    max_count = -1
    result = None
    for num, cnt in count.items():
        if cnt > max_count:
            max_count = cnt
            result = num

    return result

if __name__ == '__main__':
    print(vote([1, 1, 1, 2, 3]))
    print(vote([1, 2, 3, 2, 2]))