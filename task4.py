def task4(F=5, S=5):
  print('Введите силу в Н:')
  F = float(input())
  print('Введите расстояние в м:')
  S = float(input())
  A = F*S
  print(f"Ваша работа: {A:.2f} Дж")