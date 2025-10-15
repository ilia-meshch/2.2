def task1(s=5, t=5):
  print('Введите расстояние в км:')
  s = float(input())
  print('Введите время в часах')
  t = float(input())
  v = s/t
  print(f"Ваша скорость': {v:.2f}, км/ч")
