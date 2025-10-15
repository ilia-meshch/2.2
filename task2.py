def task2(F=5, a=5):
  print('Введите силу в Н:')
  F = float(input())
  print('Введите ускорение в м/с^2')
  a = float(input())
  m = F/a
  print(f"Ваша масса: {m:.2f} кг")