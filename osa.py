import numpy as np
import argparse


def OSA(a: str, b: str)-> int:
    d = np.zeros((len(a)+1, len(b)+1), dtype=int)

    cost = 0
    for i in range (len(a) + 1):
        d[i, 0] = i
    for j in range (len(b) + 1):
        d[0,j] = j

    for i in range (1, len(a)+1):
        for j in range(1, len(b)+1):
            if a[i-1] == b[j-1]:
                cost = 0
            else:
                cost = 1
            d[i, j] = min(d[i-1, j] + 1, # insertion
                          d[i, j-1] + 1, # substitution
                          d[i-1, j-1] + cost) # deletion
            if i > 1 and j > 1 and a[i-1] ==  b[j-2] and a[i-2] == b[j-1]:
                d[i, j] = min(d[i, j], d[i-2, j-2] + 1) # transposition
    return d[len(a), len(b)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--a", type = str, help = '1st string to find transformations from')
    parser.add_argument("--b", type = str, help = '2nd string to find transformations from')

    args = parser.parse_args()
    if not args.a:
        raise ValueError(
            "missing 1st string"
        )

    if not args.b:
        raise ValueError(
            "missing 2nd string"
        )

    print(OSA(args.a, args.b))

