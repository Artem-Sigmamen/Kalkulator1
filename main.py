def calculator_decorator(func):

    def wrapper(expression):

        forbidden = ["import", "__", "exec"]

        for word in forbidden:
            if word in expression:
                return "Небезпечний вираз!"

        try:
            return func(expression)

        except Exception as e:
            return f"Помилка: {e}"

    return wrapper


@calculator_decorator
def calculate(expression):
    return eval(expression)


example = input("Введіть приклад: ")

print(calculate(example))