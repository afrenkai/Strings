import argparse


def hamming(a: str, b: str) -> int:
    if len(a) != len(b):
        raise ValueError("A is not the same length as b")

    distance_cnt = 0
    
    for i in range(len(a)):
        if a[i] != b[i]:
            distance_cnt += 1
        
    return distance_cnt



def hamming_fast(a, b) -> int:

    if type(a) != type (b):
        raise TypeError("one of these is an int and the other is a string. not cool bro")


    if type(b) == str:
        a, b = [ord(c) for c in a], [ord(c) for c in b]
    # print(a)
    # print(b)
    dist: int = 0
    val = [x ^ y for x, y in zip(a, b)]
    for v in val:
        while v > 0:
            v = v & (v - 1)
            dist += 1

    return dist

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--a", help = "first string or int if using unc")
    parser.add_argument("--b", type = str, help = '2nd string or int if using unc')
    parser.add_argument('--unc', type = bool, help = 'use unc mode')
    args = parser.parse_args()
    

    if not args.a:
        raise ValueError(
            "missing 1st string"
        )

    if not args.b:
        raise ValueError(
            "missing 2nd string"
        )
    if args.unc:
        print(f"UNC MODE ACTIVATED!!!! REAL hamming dist between {args.a} and {args.b}: {hamming_fast(args.a, args.b)}")
    else:
        print(f"hamming dist between {args.a} and {args.b}: {hamming(args.a, args.b)}")
