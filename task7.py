def task7(F=5, S=5):
  print('Введите силу в Н:')
  F = float(input())
  print('Введите площадь в м^2')
  S = float(input())
  p = F/S
  print(f"Ваше давление: {p:.2f} Па")