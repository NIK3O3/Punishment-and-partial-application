from __future__ import annotations

import argparse
from functools import partial, reduce
from typing import Any, Callable, Iterable, TypeVar


T = TypeVar("T")
R = TypeVar("R")


# ---------------------------------------------------------------------------
# Допоміжні функції
# ---------------------------------------------------------------------------

def print_header(title: str) -> None:
    print("\n" + "=" * 80)
    print(title)
    print("=" * 80)


def run_pipeline(value: T, steps: Iterable[Callable[[Any], Any]]) -> Any:
    """Послідовно застосовує функції до значення."""
    result: Any = value

    for step in steps:
        result = step(result)

    return result


# ---------------------------------------------------------------------------
# Завдання 1. Звичайна функція з кількома аргументами
# ---------------------------------------------------------------------------

def add(a: int | float, b: int | float) -> int | float:
    return a + b


def multiply(a: int | float, b: int | float) -> int | float:
    return a * b


def power(base: int | float, exponent: int | float) -> int | float:
    return base ** exponent


def task_1_regular_functions() -> None:
    print_header("Завдання 1. Звичайна функція з кількома аргументами")

    print(f"add(2, 3) = {add(2, 3)}")
    print(f"add(10, 5) = {add(10, 5)}")
    print(f"multiply(4, 6) = {multiply(4, 6)}")
    print(f"multiply(7, 8) = {multiply(7, 8)}")
    print(f"power(2, 3) = {power(2, 3)}")
    print(f"power(5, 2) = {power(5, 2)}")

    print(
        "\nПояснення:\n"
        "- Ці функції не є карованими, бо кожна приймає всі аргументи за один виклик.\n"
        "- add(a, b) приймає 2 аргументи за один виклик.\n"
        "- multiply(a, b) приймає 2 аргументи за один виклик.\n"
        "- power(base, exponent) приймає 2 аргументи за один виклик.\n"
        "- Карована функція приймала б один аргумент і повертала б нову функцію для наступного аргументу."
    )


# ---------------------------------------------------------------------------
# Завдання 2. Аналіз функцій
# ---------------------------------------------------------------------------

def discount(price: float, percent: float) -> float:
    return price * (1 - percent)


def convert(amount: float, rate: float) -> float:
    return amount * rate


def greet(greeting: str, name: str) -> str:
    return f"{greeting}, {name}!"


def discount_curried(percent: float) -> Callable[[float], float]:
    def inner(price: float) -> float:
        return price * (1 - percent)

    return inner


def convert_curried(rate: float) -> Callable[[float], float]:
    def inner(amount: float) -> float:
        return amount * rate

    return inner


def greet_curried(greeting: str) -> Callable[[str], str]:
    def inner(name: str) -> str:
        return f"{greeting}, {name}!"

    return inner


def task_2_function_analysis() -> None:
    print_header("Завдання 2. Аналіз функцій")

    discount_10_curried = discount_curried(0.10)
    usd_to_uah_curried = convert_curried(40)
    say_hello_curried = greet_curried("Hello")

    discount_10_partial = partial(discount, percent=0.10)
    usd_to_uah_partial = partial(convert, rate=40)
    say_hello_partial = partial(greet, "Hello")

    print("discount(price, percent):")
    print("- Не карована: приймає price і percent за один виклик.")
    print("- Часткове застосування можливе: можна зафіксувати percent.")
    print(f"- Карований приклад discount_curried(0.10)(100) = {discount_10_curried(100)}")
    print(f"- Partial приклад discount_10_partial(100) = {discount_10_partial(100)}")

    print("\nconvert(amount, rate):")
    print("- Не карована: приймає amount і rate за один виклик.")
    print("- Часткове застосування можливе: можна зафіксувати rate.")
    print(f"- Карований приклад convert_curried(40)(100) = {usd_to_uah_curried(100)}")
    print(f"- Partial приклад usd_to_uah_partial(100) = {usd_to_uah_partial(100)}")

    print("\ngreet(greeting, name):")
    print("- Не карована: приймає greeting і name за один виклик.")
    print("- Часткове застосування можливе: можна зафіксувати greeting.")
    print(f"- Карований приклад greet_curried('Hello')('Alice') = {say_hello_curried('Alice')}")
    print(f"- Partial приклад say_hello_partial('Alice') = {say_hello_partial('Alice')}")


# ---------------------------------------------------------------------------
# Завдання 3. Карування функції додавання
# ---------------------------------------------------------------------------

def add_curried(a: int | float) -> Callable[[int | float], int | float]:
    def inner(b: int | float) -> int | float:
        return a + b

    return inner


def task_3_add_currying() -> None:
    print_header("Завдання 3. Карування функції додавання")

    print(f"add_curried(2)(3) = {add_curried(2)(3)}")
    print(f"add_curried(10)(5) = {add_curried(10)(5)}")

    add10 = add_curried(10)

    print("\nadd10 = add_curried(10)")
    print(f"add10(7) = {add10(7)}")
    print(f"add10(100) = {add10(100)}")

    print(
        "\nПояснення:\n"
        "- add_curried(10) повертає функцію inner.\n"
        "- inner пам'ятає значення a = 10 через замикання.\n"
        "- Тому add10 можна використовувати як спеціалізовану функцію додавання 10."
    )


# ---------------------------------------------------------------------------
# Завдання 4. Карування множення
# ---------------------------------------------------------------------------

def multiply_curried(a: int | float) -> Callable[[int | float], int | float]:
    def inner(b: int | float) -> int | float:
        return a * b

    return inner


def task_4_multiply_currying() -> None:
    print_header("Завдання 4. Карування множення")

    print(f"multiply_curried(2)(8) = {multiply_curried(2)(8)}")
    print(f"multiply_curried(5)(6) = {multiply_curried(5)(6)}")

    numbers = [1, 2, 3, 4, 5]

    double = multiply_curried(2)
    triple = multiply_curried(3)

    doubled = list(map(double, numbers))
    tripled = list(map(triple, numbers))

    print(f"\nnumbers = {numbers}")
    print(f"Подвоєні значення: {doubled}")
    print(f"Потроєні значення: {tripled}")


# ---------------------------------------------------------------------------
# Завдання 5. Карування функції з трьома аргументами
# ---------------------------------------------------------------------------

def volume(length: int | float, width: int | float, height: int | float) -> int | float:
    return length * width * height


def volume_curried(length: int | float) -> Callable[[int | float], Callable[[int | float], int | float]]:
    def second(width: int | float) -> Callable[[int | float], int | float]:
        def third(height: int | float) -> int | float:
            return length * width * height

        return third

    return second


def task_5_three_argument_currying() -> None:
    print_header("Завдання 5. Карування функції з трьома аргументами")

    print(f"volume(2, 3, 4) = {volume(2, 3, 4)}")
    print(f"volume_curried(2)(3)(4) = {volume_curried(2)(3)(4)}")

    box_base = volume_curried(2)(5)

    print("\nbox_base = volume_curried(2)(5)")
    print(f"box_base(10) = {box_base(10)}")
    print(f"box_base(20) = {box_base(20)}")

    print(
        "\nПояснення:\n"
        "- volume_curried приймає length і повертає функцію для width.\n"
        "- Друга функція приймає width і повертає функцію для height.\n"
        "- box_base уже має зафіксовані length = 2 і width = 5."
    )


# ---------------------------------------------------------------------------
# Завдання 6. Карування рядкових операцій
# ---------------------------------------------------------------------------

def message(prefix: str, name: str) -> str:
    return f"{prefix}: {name}"


def message_curried(prefix: str) -> Callable[[str], str]:
    def inner(name: str) -> str:
        return f"{prefix}: {name}"

    return inner


def task_6_string_currying() -> None:
    print_header("Завдання 6. Карування рядкових операцій")

    error_message = message_curried("ERROR")
    warning_message = message_curried("WARNING")
    info_message = message_curried("INFO")

    print(error_message("File not found"))
    print(warning_message("Low memory"))
    print(info_message("Process started"))

    print(
        "\nПояснення:\n"
        "- message_curried(prefix) створює спеціалізовану функцію повідомлення.\n"
        "- error_message, warning_message та info_message мають різні зафіксовані prefix."
    )


# ---------------------------------------------------------------------------
# Завдання 7. Часткове застосування через functools.partial
# ---------------------------------------------------------------------------

def task_7_partial_add() -> None:
    print_header("Завдання 7. Часткове застосування через functools.partial")

    add5 = partial(add, 5)
    add10 = partial(add, 10)

    print(f"add5(3) = {add5(3)}")
    print(f"add10(7) = {add10(7)}")

    print(
        "\nПояснення:\n"
        "- partial(add, 5) створює нову функцію, де перший аргумент add уже зафіксований як 5.\n"
        "- На відміну від карування, оригінальна функція add не переписується у вигляд add(a)(b).\n"
        "- partial працює з уже існуючою функцією, фіксуючи частину її аргументів."
    )


# ---------------------------------------------------------------------------
# Завдання 8. Часткове застосування для конвертації валют
# ---------------------------------------------------------------------------

def task_8_currency_conversion_partial() -> None:
    print_header("Завдання 8. Часткове застосування для конвертації валют")

    usd_to_uah = partial(convert, rate=40)
    eur_to_uah = partial(convert, rate=43)

    print(f"usd_to_uah(100) = {usd_to_uah(100)}")
    print(f"eur_to_uah(100) = {eur_to_uah(100)}")
    print(f"usd_to_uah(250) = {usd_to_uah(250)}")

    print(
        "\nПояснення:\n"
        "- У функції convert(amount, rate) зафіксовано rate.\n"
        "- Тому usd_to_uah і eur_to_uah приймають тільки amount."
    )


# ---------------------------------------------------------------------------
# Завдання 9. Часткове застосування для обчислення знижки
# ---------------------------------------------------------------------------

def apply_discount(price: float, percent: float) -> float:
    return price * (1 - percent)


def apply_discount_curried(percent: float) -> Callable[[float], float]:
    def inner(price: float) -> float:
        return price * (1 - percent)

    return inner


def task_9_discount_partial() -> None:
    print_header("Завдання 9. Часткове застосування для обчислення знижки")

    prices = [100, 250, 999]

    discount_10 = partial(apply_discount, percent=0.10)
    discount_20 = partial(apply_discount, percent=0.20)
    discount_50 = partial(apply_discount, percent=0.50)

    print(f"prices = {prices}")
    print(f"discount_10: {list(map(discount_10, prices))}")
    print(f"discount_20: {list(map(discount_20, prices))}")
    print(f"discount_50: {list(map(discount_50, prices))}")

    discount_10_curried = apply_discount_curried(0.10)

    print("\nПорівняння з карованим варіантом:")
    print(f"discount_10_curried(250) = {discount_10_curried(250)}")

    print(
        "\nПояснення:\n"
        "- partial зручно використовувати, коли вже є функція apply_discount(price, percent).\n"
        "- Карований варіант зручний, коли функція спроєктована як ланцюжок викликів: "
        "apply_discount_curried(percent)(price).\n"
        "- У Python partial часто практичніший для звичайних функцій."
    )


# ---------------------------------------------------------------------------
# Завдання 10. Часткове застосування для логування
# ---------------------------------------------------------------------------

def log(level: str, message: str) -> str:
    return f"[{level}] {message}"


def task_10_logging_partial() -> None:
    print_header("Завдання 10. Часткове застосування для логування")

    log_info = partial(log, "INFO")
    log_warning = partial(log, "WARNING")
    log_error = partial(log, "ERROR")

    print(log_info("Application started"))
    print(log_warning("Disk space is low"))
    print(log_error("Cannot connect to database"))

    print(
        "\nПояснення:\n"
        "- partial(log, 'INFO') створює функцію, яка вже має зафіксований level.\n"
        "- У результаті log_info приймає тільки message."
    )


# ---------------------------------------------------------------------------
# Завдання 11. Реалізувати двома способами
# ---------------------------------------------------------------------------

def power_curried(exponent: int | float) -> Callable[[int | float], int | float]:
    def inner(base: int | float) -> int | float:
        return base ** exponent

    return inner


def task_11_power_two_ways() -> None:
    print_header("Завдання 11. Реалізувати двома способами")

    numbers = [2, 3, 4, 5]

    # Карований варіант.
    square_curried = power_curried(2)
    cube_curried = power_curried(3)

    # partial із keyword-аргументом, бо треба зафіксувати exponent, а не base.
    square_partial = partial(power, exponent=2)
    cube_partial = partial(power, exponent=3)

    print(f"numbers = {numbers}")

    print("\nКарований варіант:")
    print(f"square_curried: {list(map(square_curried, numbers))}")
    print(f"cube_curried: {list(map(cube_curried, numbers))}")

    print("\npartial варіант:")
    print(f"square_partial: {list(map(square_partial, numbers))}")
    print(f"cube_partial: {list(map(cube_partial, numbers))}")

    print(
        "\nПояснення:\n"
        "- У Python порядок аргументів має значення для partial.\n"
        "- partial(power, 2) зафіксує base = 2, а не exponent = 2.\n"
        "- Щоб створити квадрат, потрібно partial(power, exponent=2).\n"
        "- Карований варіант дає більше контролю над тим, який параметр фіксується першим.\n"
        "- Класичному FP ближчий currying; Python-практиці часто ближчий partial."
    )


# ---------------------------------------------------------------------------
# Завдання 12. Побудова перевірок validators
# ---------------------------------------------------------------------------

def greater_than(limit: int | float, value: int | float) -> bool:
    return value > limit


def greater_than_curried(limit: int | float) -> Callable[[int | float], bool]:
    def inner(value: int | float) -> bool:
        return value > limit

    return inner


def task_12_validators() -> None:
    print_header("Завдання 12. Побудова перевірок validators")

    numbers = [5, 10, 15, 50, 100, 150]

    greater_than_10 = greater_than_curried(10)
    greater_than_100 = greater_than_curried(100)

    print(f"numbers = {numbers}")
    print(f"list(map(greater_than_10, numbers)) = {list(map(greater_than_10, numbers))}")
    print(f"list(map(greater_than_100, numbers)) = {list(map(greater_than_100, numbers))}")

    print("\nВикористання разом із filter:")
    print(f"list(filter(greater_than_10, numbers)) = {list(filter(greater_than_10, numbers))}")
    print(f"list(filter(greater_than_100, numbers)) = {list(filter(greater_than_100, numbers))}")

    print(
        "\nПояснення:\n"
        "- greater_than_curried(10) повертає predicate-функцію.\n"
        "- Такі predicate зручно передавати у filter."
    )


# ---------------------------------------------------------------------------
# Завдання 13. Формування повідомлень
# ---------------------------------------------------------------------------

def format_message(prefix: str, suffix: str, text: str) -> str:
    return f"{prefix}{text}{suffix}"


def format_message_curried(prefix: str) -> Callable[[str], Callable[[str], str]]:
    def second(suffix: str) -> Callable[[str], str]:
        def third(text: str) -> str:
            return f"{prefix}{text}{suffix}"

        return third

    return second


def task_13_format_messages() -> None:
    print_header("Завдання 13. Формування повідомлень")

    texts = ["Python", "FP", "Currying"]

    html_bold = format_message_curried("<b>")("</b>")
    markdown_bold = format_message_curried("**")("**")
    brackets = format_message_curried("(")(")")

    print(f"texts = {texts}")
    print(f"HTML bold: {list(map(html_bold, texts))}")
    print(f"Markdown bold: {list(map(markdown_bold, texts))}")
    print(f"Дужки: {list(map(brackets, texts))}")

    print(
        "\nПояснення:\n"
        "- Спочатку фіксується prefix, потім suffix, потім передається text.\n"
        "- Отримані функції html_bold, markdown_bold і brackets можна повторно використовувати."
    )


# ---------------------------------------------------------------------------
# Завдання 14. Functional Pricing Engine
# ---------------------------------------------------------------------------

def add_tax(price: float, tax: float) -> float:
    return price * (1 + tax)


def add_fee(price: float, fee: float) -> float:
    return price + fee


def task_14_functional_pricing_engine() -> None:
    print_header("Завдання 14. Functional Pricing Engine")

    prices = [100, 250, 400, 999]

    # Спеціалізовані функції через partial.
    tax_20 = partial(add_tax, tax=0.20)
    discount_10 = partial(apply_discount, percent=0.10)
    usd_to_uah = partial(convert, rate=40)
    fee_50 = partial(add_fee, fee=50)

    steps = [
        discount_10,
        tax_20,
        fee_50,
        usd_to_uah,
    ]

    final_prices = list(map(lambda price: run_pipeline(price, steps), prices))

    print(f"prices = {prices}")
    print("Pipeline: discount_10 -> tax_20 -> fee_50 -> usd_to_uah")
    print(f"Фінальні значення: {final_prices}")

    print(
        "\nПояснення:\n"
        "- Часткове застосування використано для створення tax_20, discount_10, usd_to_uah, fee_50.\n"
        "- Карування можна було б застосувати до add_tax, apply_discount, convert_currency і add_fee.\n"
        "- Для цього кейсу partial зручніший, бо базові функції вже мають звичайний Python-інтерфейс "
        "із кількома аргументами."
    )


# ---------------------------------------------------------------------------
# Завдання 15. Прочитати та пояснити
# ---------------------------------------------------------------------------

def curry_add(a: int | float) -> Callable[[int | float], int | float]:
    return lambda b: a + b


def task_15_closure_explanation() -> None:
    print_header("Завдання 15. Прочитати та пояснити")

    add7 = curry_add(7)

    print(f"add7 = curry_add(7)")
    print(f"add7(5) = {add7(5)}")

    print(
        "\nПояснення:\n"
        "- curry_add(7) повертає lambda b: a + b.\n"
        "- У момент створення lambda значення a дорівнює 7.\n"
        "- add7 пам'ятає число 7, бо lambda зберігає доступ до змінної a із зовнішньої області видимості.\n"
        "- Це і є замикання: функція разом із даними з контексту, де вона була створена."
    )


# ---------------------------------------------------------------------------
# Завдання 16. Визначити тип підходу
# ---------------------------------------------------------------------------

def task_16_identify_approach() -> None:
    print_header("Завдання 16. Визначити тип підходу")

    def multiply_local(a: int, b: int) -> int:
        return a * b

    double = partial(multiply_local, 2)

    def multiply_curried_local(a: int) -> Callable[[int], int]:
        return lambda b: a * b

    def add_local(a: int, b: int) -> int:
        return a + b

    print("Приклад 1:")
    print("def multiply(a, b): return a * b")
    print("double = partial(multiply, 2)")
    print(f"double(5) = {double(5)}")
    print("Тип підходу: часткове застосування.")

    print("\nПриклад 2:")
    print("def multiply_curried(a): return lambda b: a * b")
    print(f"multiply_curried_local(2)(5) = {multiply_curried_local(2)(5)}")
    print("Тип підходу: карування.")

    print("\nПриклад 3:")
    print("def add(a, b): return a + b")
    print(f"add_local(2, 3) = {add_local(2, 3)}")
    print("Тип підходу: жодне з них. Це звичайна функція з двома аргументами.")

    print(
        "\nПояснення:\n"
        "- Карування змінює форму функції на ланцюжок функцій з одним аргументом.\n"
        "- Часткове застосування фіксує частину аргументів уже існуючої функції.\n"
        "- Звичайна функція add(a, b) сама по собі не є ні каруванням, ні partial."
    )


# ---------------------------------------------------------------------------
# Завдання 17. Власний приклад використання
# ---------------------------------------------------------------------------

def has_status_curried(status: str) -> Callable[[dict[str, Any]], bool]:
    """Карований predicate для фільтрації замовлень за статусом."""
    def inner(order: dict[str, Any]) -> bool:
        return order["status"] == status

    return inner


def calculate_total_with_delivery(order: dict[str, Any], delivery_fee: float) -> float:
    """Звичайна функція для підсумку замовлення з доставкою."""
    return order["total"] + delivery_fee


def task_17_own_example() -> None:
    print_header("Завдання 17. Власний приклад використання")

    orders = [
        {"id": 1, "status": "paid", "total": 1000},
        {"id": 2, "status": "new", "total": 500},
        {"id": 3, "status": "paid", "total": 750},
        {"id": 4, "status": "cancelled", "total": 1200},
    ]

    print("Задача:")
    print("- Є список замовлень.")
    print("- Треба відібрати оплачені замовлення.")
    print("- Потім порахувати суму кожного оплаченого замовлення з фіксованою доставкою.")

    # Карування: створюємо predicate для конкретного статусу.
    is_paid = has_status_curried("paid")
    paid_orders = list(filter(is_paid, orders))

    # Partial: створюємо функцію, де delivery_fee вже зафіксовано.
    total_with_delivery_100 = partial(calculate_total_with_delivery, delivery_fee=100)
    totals = list(map(total_with_delivery_100, paid_orders))

    print(f"\norders = {orders}")
    print(f"paid_orders = {paid_orders}")
    print(f"totals with delivery 100 = {totals}")

    print(
        "\nПояснення:\n"
        "- Карування доречне для has_status_curried, бо ми створюємо спеціалізований predicate "
        "is_paid для filter.\n"
        "- partial доречний для calculate_total_with_delivery, бо є звичайна функція, у якій треба "
        "зафіксувати delivery_fee.\n"
        "- Обидва підходи створюють нові функції з уже налаштованою поведінкою."
    )


# ---------------------------------------------------------------------------
# Фінальний висновок
# ---------------------------------------------------------------------------

def print_final_conclusion() -> None:
    print_header("Фінальний висновок")

    print(
        "Карування — це перетворення функції з кількома аргументами на ланцюжок функцій, "
        "кожна з яких приймає один аргумент.\n"
        "Приклад: add(a, b) -> add_curried(a)(b).\n\n"
        "Часткове застосування — це створення нової функції шляхом фіксації частини аргументів "
        "уже існуючої функції.\n"
        "Приклад: add10 = partial(add, 10).\n\n"
        "Головна різниця:\n"
        "- карування змінює форму функції;\n"
        "- partial не змінює форму оригінальної функції, а створює нову функцію з частиною "
        "заповнених аргументів.\n\n"
        "У Python partial часто практичніший для реального коду, а карування ближче до "
        "класичного функціонального програмування."
    )


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def run_selected_task(task_number: str) -> None:
    tasks: dict[str, Callable[[], None]] = {
        "1": task_1_regular_functions,
        "2": task_2_function_analysis,
        "3": task_3_add_currying,
        "4": task_4_multiply_currying,
        "5": task_5_three_argument_currying,
        "6": task_6_string_currying,
        "7": task_7_partial_add,
        "8": task_8_currency_conversion_partial,
        "9": task_9_discount_partial,
        "10": task_10_logging_partial,
        "11": task_11_power_two_ways,
        "12": task_12_validators,
        "13": task_13_format_messages,
        "14": task_14_functional_pricing_engine,
        "15": task_15_closure_explanation,
        "16": task_16_identify_approach,
        "17": task_17_own_example,
    }

    if task_number == "all":
        for number in map(str, range(1, 18)):
            tasks[number]()
        print_final_conclusion()
        return

    if task_number not in tasks:
        available = ", ".join(["all"] + list(tasks.keys()))
        raise ValueError(f"Невідоме завдання: {task_number}. Доступні варіанти: {available}")

    tasks[task_number]()


def main() -> None:
    parser = argparse.ArgumentParser(description="Завдання з карування та часткового застосування у Python")
    parser.add_argument(
        "--task",
        default="all",
        help="Номер завдання: 1..17 або all. За замовчуванням: all",
    )

    args = parser.parse_args()
    run_selected_task(args.task)


if __name__ == "__main__":
    main()
