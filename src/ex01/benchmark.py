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
    lst = list(map(lambda x: x if x.endswith('@gmail.com') else None, emails))
    return lst


def main():
    emails = get_emails()
    time_loop = timeit.timeit(lambda: filter_loop(emails), number=90_000_000)
    time_comprehension = timeit.timeit(lambda: filter_comprehension(emails), number=90_000_000)
    time_map = timeit.timeit(lambda: filter_map(emails), number=90_000_000)

    time = sorted([time_loop, time_comprehension, time_map])

    if  time[0] == time_loop:
        print('It is better to use a loop')
    elif time[0] == time_comprehension:
            print('It is better to use a list comprehension')
    else:
        print('It is better to use a map')

    print(f'{time[0]} vs {time[1]} vs {time[2]}')

if __name__ == '__main__':
    main()