import task1
import task2
import task3
import task4
import task5
import task6
import task7
import task8
import task9
import task10


def menu():
    while True:
        print('\n' + '=' * 50)
        print('               Главное меню')
        print('=' * 50)
        print('1.  Задача 1: Определение скорости')
        print('2.  Задача 2: Определение массы')
        print('3.  Задача 3: Определение температуры по Цельсию')
        print('4.  Задача 4: Определение работы')
        print('5.  Задача 5: Определение кинетической энергии')
        print('6.  Задача 6: Определение потенциальной энергии')
        print('7.  Задача 7: Определение давления')
        print('8.  Задача 8: Определение теплоты')
        print('9.  Задача 9: Определение частоты')
        print('10. Задача 10: Определение объема')
        print('\nНажмите q для выхода из программы')
        print('=' * 50)
        c = input('\nВыберите нужную задачу:')
        if c.lower() == 'q':
            print('Работа программы закончена')
            break
        elif c == '1':
            task1.task1()
        elif c == '2':
            task2.task2()
        elif c == '3':
            task3.task3()
        elif c == '4':
            task4.task4()
        elif c == '5':
            task5.task5()
        elif c == '6':
            task6.task6()
        elif c == '7':
            task7.task7()
        elif c == '8':
            task8.task8()
        elif c == '9':
            task9.task9()
        elif c == '10':
            task10.task10()
        else:
            print('\n' + '=' * 50)
            print('\n ОШИБКА: НЕПРАВИЛЬНЫЙ ВВОД')
            print('\n' + '=' * 50)


if __name__ == "__master__":
    menu()
