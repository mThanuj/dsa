def bruteforce(arr: list[int]) -> int:
    m = float("-inf")

    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            diff = arr[j] - arr[i]

            m = max(m, diff)

    return m


def better(arr: list[int]) -> int:
    return bruteforce(arr=arr)


def optimal(arr: list[int]) -> int:
    curr_min = arr[0]
    m = float("-inf")

    for i in arr[1:]:
        diff = i - curr_min
        m = max(m, diff)

        curr_min = min(curr_min, i)

    return m
