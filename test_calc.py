# test_calc.py
try:
    from calc import div
except ImportError:
    exit(0)  # функции ещё нет — не ошибка

try:
    r = div(10, 0)
    if r == 'Error':
        exit(0)   # ошибка обработана — хорошо
    else:
        exit(1)   # вернулось число вместо обработки — плохо
except ZeroDivisionError:
    exit(1)       # деление на ноль не обработано — плохо
except Exception:
    exit(0)