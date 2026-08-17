import timeit
import sys
from functools import reduce


def to_sum_loop(n):
    sum = 0
    for i in range(n+1):
        sum = sum + i*i
    return sum


def to_sum_reduce(n):
    sum = reduce(lambda sum, x: sum + x**2, range(n+1))
    return sum


def measure_time(func, n, num_calls):
    return timeit.timeit(lambda: func(n), number=num_calls)


def main(argv):
    if len(argv) != 3:
        raise Exception("Неверное количество аргументов")
    func = argv[0]
    num_calls = int(argv[1])
    n = int(argv[2])

    if func == 'loop':
        print(measure_time(to_sum_loop, n, num_calls))
    elif func == 'reduce':
        print(measure_time(to_sum_reduce, n, num_calls))
    else:
        raise Exception("Неверное название функции")


if __name__ == '__main__':
     main(sys.argv[1:])