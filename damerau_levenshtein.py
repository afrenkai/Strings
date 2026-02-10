import numpy as np
import argparse


def DamerauLevenshtein(a: str, b: str, sigma: int) -> np.ndarray:
    da = np.zeros((sigma), dtype=int)
    d = np.zeros((len(a)+2, len(b)+2))
    max_distance = len(a) + len(b)
    ops = []

    d[-1, -1] = max_distance
    
    for i in range(0, len(a)+1):
        d[i+1, 0] = max_distance
        d[i+1, 1] = i
    
    for j in range(0, len(b)+1):
        d[0, j+1] = max_distance
        d[1, j+1] = j
    
    for i in range(1, len(a)+1):
        db = 0
        for j in range(1, len(b)+1):
            k = da[ord(b[j-1])]
            l = db
            cost = 1
            if a[i-1] == b[j-1]:
                cost = 0
                db = j
                ops.append("same_char")

            d[i+1, j+1] = min(d[i, j] + cost,      # substitution
                              d[i+1, j] + 1,        # insertion
                              d[i, j+1] + 1,        # deletion
                              d[k, l] + (i-k-1) + 1 + (j-l-1))  # transposition
        da[ord(a[i-1])] = i
    
    return d[len(a)+1, len(b)+1]



if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--a", type = str, help = "first string")
    parser.add_argument("--b", type = str, help = '2nd string to find transformations from')
    parser.add_argument("--sigma", type = int, help = "size of alphabet to use (default to 256 for ascii)", default = 256)

    args = parser.parse_args()
    if not args.a:
        raise ValueError(
            "missing 1st string"
        )

    if not args.b:
        raise ValueError(
            "missing 2nd string"
        )
    if not args.sigma:
        raise ValueError(
            "missing sigma"
        )

    print(f'Number of operations to get from {args.a} to {args.b} {DamerauLevenshtein(args.a, args.b, args.sigma)}')
