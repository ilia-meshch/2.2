def task5(m=5, V=5):
  print('Введите массу в кг:')
  m = float(input())
  print('Введите скорость в м/с:')
  V = float(input())
  E = (m * V**2) / 2
  print(f"Ваша кинетическая энергия: {E:.2f} Дж")