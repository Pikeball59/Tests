import vote

def main():
    print("=== Система голосования ===")
    print("1. vote([1,1,1,2,3]) =", vote.vote([1,1,1,2,3]))
    print("2. vote([1,2,3,2,2]) =", vote.vote([1,2,3,2,2]))
    print("3. vote([5,5,3,3,5,3,3]) =", vote.vote([5,5,3,3,5,3,3]))
    print("4. vote([10]) =", vote.vote([10]))
    print("5. vote([1,2,3,4,5]) =", vote.vote([1,2,3,4,5]))

if __name__ == '__main__':
    main()