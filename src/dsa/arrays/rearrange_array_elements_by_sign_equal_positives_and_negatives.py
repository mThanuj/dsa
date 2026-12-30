def bruteforce(arr: list[int]) -> list[int]:
    pos = []
    neg = []

    for i in arr:
        if i < 0:
            neg.append(i)
        else:
            pos.append(i)

    res = []

    for p, n in zip(pos, neg, strict=True):
        res.append(p)
        res.append(n)

    return res


def better(arr: list[int]) -> list[int]:
    return bruteforce(arr=arr)


def optimal(arr: list[int]) -> list[int]:
    pos = 0
    neg = 1

    res = [0] * len(arr)

    for i in arr:
        if i < 0:
            res[neg] = i
            neg += 2
        else:
            res[pos] = i
            pos += 2

    return res
