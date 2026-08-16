import timeit
import random
from collections import Counter


def to_make_dict(lst):
    d = {}
    for i in lst:
        d[i] = d.get(i,0) + 1

    return d


def to_make_top(lst):
    d = {}
    for i in lst:
        d[i] = d.get(i, 0) + 1

    top = sorted(d.items(), key=lambda x: x[1], reverse=True)[:10]

    return top


def main():
    lst = [random.randint(0, 100) for _ in range(1_000_000)]

    print(f"my function: {timeit.timeit(lambda: to_make_dict(lst))}")
    print(f"Counter: {timeit.timeit(lambda: Counter(lst))}")
    print(f"my top: {timeit.timeit(lambda: to_make_top(lst))}")
    print(f"Counter's top: {timeit.timeit(lambda: Counter(lst).most_common(10))}")


if __name__ == '__main__':
     main()