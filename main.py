import numpy as np


def read_input():
    n = int(input().strip())
    if not 2 <= n <= 100:
        raise ValueError("n must satisfy 2 <= n <= 100")
    values = list(map(int, input().split()))
    if len(values) != n:
        raise ValueError(f"Expected {n} integers, got {len(values)}")
    return np.array(values)


def main():
    try:
        arr = read_input()
    except ValueError as e:
        print(f"Invalid input: {e}")
        return

    print("Array:", arr)
    print("Maximum:", arr.max())
    print("Minimum:", arr.min())
    print(f"Mean: {arr.mean():.2f}")
    print("Elements at indices 1, 3, 5, ...:", arr[1::2])
    print("After adding 5:", arr + 5)


if __name__ == "__main__":
    main()
