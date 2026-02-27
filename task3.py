from datetime import datetime
from functools import wraps


def logger(old_function):

    @wraps(old_function)
    def new_function(*args, **kwargs):
        result = old_function(*args, **kwargs)

        log_line = (
            f"{datetime.now()} | "
            f"{old_function.__name__} | "
            f"args: {args}, kwargs: {kwargs} | "
            f"result: {result}\n"
        )

        with open('main.log', 'a', encoding='utf-8') as f:
            f.write(log_line)

        return result

    return new_function


@logger
def summator(a, b):
    return a + b


if __name__ == '__main__':
    print(summator(5, 3))