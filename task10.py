import math

def task10(r = 5, h = 5):
  print('Введите радиус основания в м:')
  r = float(input())
  print('Введите высоту цилиндра в м:')
  h = float(input())
  V = math.pi * r * r * h
  print(f"Ваш объем: {V:.2f} м^3")