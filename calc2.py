while True:
    try:
        first_number = float(input("Введите первое число: "))
        second_number = float(input("Введите второе число: "))
        operation = input("Введите операцию ( +, -, /, *, mod, pow, div): ")

        if operation == "+":
            result = first_number + second_number
            print('Итоговое значение суммирования', result, sep=' = ')
        elif operation == "-":
            result = first_number - second_number
            print('Итоговое значение вычитания', result, sep=' = ')
        elif operation == "*":
            result = first_number * second_number
            print('Итоговое значение умножения', result, sep=' = ')
        elif operation == "/":
            if second_number == 0:
                print("Деление на 0!")
            else:
                result = first_number / second_number
                print('Итоговое значение деления', result, sep=' = ')
        elif operation == "mod":
            if second_number == 0:
                print("Деление на 0!")
            else:
                result = first_number % second_number
                print('Итоговое значение остатка от деления', result, sep=' = ')
        elif operation == "pow":
            result = first_number ** second_number
            print('Итоговое значение возведения в степень', result, sep=' = ')
        elif operation == "div":
            if second_number == 0:
                print("Деление на 0!")
            else:
                result = first_number // second_number
                print('Итоговое значение целочисленного деления', result, sep=' = ')
    except ValueError:
        print("Введите число!")
    break