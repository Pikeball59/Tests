import supernames

def main():
    print("=== Поиск общих преподавателей на курсах ===")
    results = supernames.find_common_mentors()

    for i, result in enumerate(results, 1):
        print(f"{i}. {result}")

if __name__ == '__main__':
    main()