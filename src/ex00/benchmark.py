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


def main():
    emails = get_emails()
    time_loop = timeit.timeit(lambda: filter_loop(emails), number=90_000_000)
    time_comprehension = timeit.timeit(lambda: filter_comprehension(emails), number=90_000_000)
    
    if time_comprehension <= time_loop:
        print('It is better to use a list comprehension')
        min_time, max_time = time_comprehension, time_loop
    else:
        print('It is better to use a loop')
        min_time, max_time = time_loop, time_comprehension
    print(f'{min_time} vs {max_time}')

if __name__ == '__main__':
    main()