from main import OilWell as WellType
from math import isclose
from main import OilWell


# Упражнение 1
a = WellType("А-12", 120, 0.35)
b = WellType("Б-7", 90, 0.50)
alias = a
alias.wct = 0.20
print(alias is a, a is b)
print(a.wct, b.wct, alias.wct)
print("---")
# Упражнение 2
w = WellType("Тест", 120, 0.35)
for value in [0, 0.35, 1]:
    w.wct = value
    print(f"wct={value}: нефть {w.oil_rate():.2f}, вода {w.water_rate():.2f}")
print("---")
# Упражнение 3
w = WellType("Тест", 120, 0.35)
for new_wct in [-0.01, 1.01, 35, 0.40]:
    try:
        w.wct = new_wct
    except ValueError as e:
        print(f"Ошибка для {new_wct}: {e}")
    print(f"Текущее wct: {w.wct}, нефть: {w.oil_rate():.2f}")
print("---")
# Упражнение 4
@classmethod
def from_percent(cls, name, q_liq, percent):
    return cls(name, q_liq, percent / 100)

WellType.from_percent = from_percent
w_percent = WellType.from_percent("Тест_проценты", 120, 35)
print(w_percent)
print("---")
# Упражнение 5
w = WellType("Б-7", 90, 0.50)
total = w.oil_rate() + w.water_rate()
assert isclose(total, w.q_liq, abs_tol=1e-9)
print("Баланс выполнен")
print("---")
# Упражнение 6
w1 = WellType("А-12", 120, 0.35)
w2 = WellType("Б-7", 90, 0.50)
w1.readings = []
w1.readings.append(0.35)
print(f"Список w1: {w1.readings}, список w2: {getattr(w2, 'readings', [])}")
print("---")
# Упражнение 7
def oil_volume(self, days):
    if days < 0:
        raise ValueError("Количество дней не может быть отрицательным")
    return self.oil_rate() * days

OilWell.oil_volume = oil_volume
w = WellType("А-12", 120, 0.35)
print(f"Объём нефти за 3 дня: {w.oil_volume(3):.2f} м³")
print("---")