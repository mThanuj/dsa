def bruteforce(arr: list[int]) -> int:
    for i in range(len(arr)):
        cnt = 0
        for j in range(len(arr)):
            if arr[i] == arr[j]:
                cnt += 1
        if cnt > len(arr) / 2:
            return arr[i]

    return -1


def better(arr: list[int]) -> int:
    hm: dict[int, int] = {}

    for i in arr:
        if i in hm:
            hm[i] += 1
        else:
            hm[i] = 1

        if hm[i] > len(arr) / 2:
            return i

    return -1


def optimal(arr: list[int]) -> int:
    element = arr[0]
    count = 1

    for i in arr[2:]:
        if i == element:
            count += 1
        else:
            count -= 1
            if count == 0:
                element = i
                count = 1

    return element
