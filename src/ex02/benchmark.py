import sys
import timeit


def get_emails():
    base = ['john@gmail.com', 'james@gmail.com', 'alice@yahoo.com', 'anna@live.com', 'philipp@gmail.com']
    return base * 5 


def filter_loop(emails):
    lst = []

    for i in emails:
        if 'gmail.com' in i:
            lst.append(i)
    return lst


def filter_comprehension(emails):
    lst = [i for i in emails if '@gmail.com' in i]
    return lst


def filter_map(emails):
    lst = list(map(lambda x: x if '@gmail.com' in x else None, emails))
    return lst


def filter_filter(emails):
    lst = list(filter(lambda x: '@gmail.com' in x, emails))
    return lst


def measure_time(func, emails, num):
    return timeit.timeit(lambda: func(emails), number=num)


def main(argv):
    if len(argv) != 2:
        raise Exception("Неверное количество аргументов")
    func = argv[0]
    num = int(argv[1])
    emails = get_emails()

    if func == 'loop':
        print(measure_time(filter_loop, emails, num))
    elif func == 'list_comprehension':
        print(measure_time(filter_comprehension, emails, num))
    elif func == 'map':
        print(measure_time(filter_map, emails, num))
    elif func == 'filter':
        print(measure_time(filter_filter, emails, num))
    else:
        raise Exception("Неверное название функции")


if __name__ == '__main__':
    main(sys.argv[1:])