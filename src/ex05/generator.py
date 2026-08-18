import sys
import resource


def read_file(filename):
    try:
        with open(filename, encoding="UTF-8") as file:
            for lines in file:
                yield lines
    except Exception:
        raise Exception("File not found")


def main(filename):
    if len(filename) != 1:
        sys.exit("Usage: python3 ordinary.py <filename>")

    start_usage = resource.getrusage(resource.RUSAGE_SELF)
    try:
        lines = read_file(filename[0])
        for line in lines:
            pass
    except Exception as e:
        print(e)
        sys.exit(1)

    end_usage = resource.getrusage(resource.RUSAGE_SELF)

    user_time = end_usage.ru_utime - start_usage.ru_utime
    system_time = end_usage.ru_stime - start_usage.ru_stime
    total_time = user_time + system_time

    max_memory_kb = end_usage.ru_maxrss
    max_memory_gb = max_memory_kb / 1024 / 1024

    print(f'Peak Memory Usage = {max_memory_gb}')
    print(f'User Mode Time + System Mode Time = {total_time}')


if __name__ == '__main__':
     main(sys.argv[1:])