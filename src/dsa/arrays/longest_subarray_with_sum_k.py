def bruteforce(arr: list[int], k: int) -> int:
    N = len(arr)
    res = 0

    for i in range(N):
        S = 0
        for j in range(i, N):
            S += arr[j]
            if S == k:
                res = max(res, j - i + 1)

    return res


def better(arr: list[int], k: int) -> int:
    hm = {}
    S = 0
    res = 0

    for i, n in enumerate(arr):
        S += n

        if S not in hm:
            hm[S] = i

        if S - k in hm:
            res = max(res, i - hm[S - k])

    return res


def optimal(arr: list[int], k: int) -> int:
    left = 0
    right = 0
    res = 0
    S = 0

    while right < len(arr):
        S += arr[right]

        if S == k:
            res = max(res, right - left + 1)

        while S >= k:
            S -= arr[left]
            left += 1
            res = max(res, right - left + 1)

        right += 1

    return res
