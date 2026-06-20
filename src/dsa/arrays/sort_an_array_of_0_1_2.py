def bruteforce(arr: list[int]) -> list[int]:
    def _merge(left: list[int], right: list[int]) -> list[int]:
        result: list[int] = []

        i = 0
        j = 0

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        while i < len(left):
            result.append(left[i])
            i += 1

        while j < len(right):
            result.append(right[j])
            j += 1

        return result

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = bruteforce(arr[:mid])
    right = bruteforce(arr[mid:])

    return _merge(left, right)


def better(arr: list[int]) -> list[int]:
    zeros = 0
    ones = 0
    twos = 0

    for i in arr:
        if i == 0:
            zeros += 1
        elif i == 1:
            ones += 1
        else:
            twos += 1

    j = 0
    while zeros != 0:
        arr[j] = 0
        zeros -= 1
        j += 1

    while ones != 0:
        arr[j] = 1
        ones -= 1
        j += 1

    while twos != 0:
        arr[j] = 2
        twos -= 1
        j += 1

    return arr


def optimal(arr: list[int]) -> list[int]:
    low = 0
    mid = 0
    high = len(arr) - 1

    while mid <= high:
        if arr[mid] == 0:
            arr[low], arr[mid] = arr[mid], arr[low]
            low += 1
            mid += 1
        elif arr[mid] == 1:
            mid += 1
        elif arr[mid] == 2:
            arr[mid], arr[high] = arr[high], arr[mid]
            high -= 1

    return arr
