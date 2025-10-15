def task6(m=5, h=5, g=9):
  print('Введите массу в кг:')
  m = float(input())
  print('Введите высоту в м:')
  h = float(input())
  print('Введите ускорение свободного падения в м/с^2:')
  g = float(input())
  U = m*g*h
  print(f"Ваша потенциальная энергия: {U:.2f} Дж")