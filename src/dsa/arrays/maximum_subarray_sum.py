def bruteforce(arr: list[int]) -> int:
    m = float("-inf")

    for i in range(len(arr)):
        for j in range(len(arr)):
            s = 0
            for k in range(i, j + 1):
                s += arr[k]

            m = max(m, s)

    return m


def better(arr: list[int]) -> int:
    m = float("-inf")

    for i in range(len(arr)):
        s = 0
        for j in range(i, len(arr)):
            s += arr[j]
            m = max(m, s)

    return m


def optimal(arr: list[int]) -> int:
    m = float("-inf")
    s = 0

    for i in arr:
        s += i
        m = max(m, s)
        s = max(0, s)

    return m
