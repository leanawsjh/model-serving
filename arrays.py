a = [121, 144, 19, 161, 19, 144, 19, 11]
b = [121, 14641, 20736, 361, 25921, 361, 20736, 361]


def comp(array1, array2):
    array1 = sorted(array1)
    array2 = sorted(array2)
    if len(set(array1)) != len(set(array2)):
        return False
    else:
        for i, j in zip(array1, array2):
            if j == i * i:
                return True


print(comp(a, b))
