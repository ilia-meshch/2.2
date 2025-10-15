def task8(m=5, c=6, t=9):
  print('Введите массу в кг:')
  m = float(input())
  print('Введите удельную теплоемкость в Дж/(кг*К):')
  c = float(input())
  print('Введите изменение температуры в °С:')
  t = float(input())
  Q = m*c*t
  print(f"Ваше количество теплоты: {Q:.2f} Дж")
