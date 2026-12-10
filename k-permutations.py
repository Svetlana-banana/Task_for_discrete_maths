alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
print("Алфавит:", alphabet)
print("Часть 1. Найти номер размещения по слову")

length = input("Длина размещений: ")

if length.isdigit() != 1 or int(length) <= 0:
    print("Ошибка! Длина размещений должна быть положительным целым числом")
else:
    length = int(length)
    if length > len(alphabet):
        print("Ошибка! Длина размещений не должна быть больше длины алфавита")
    else:
        word = input("Введите слово заглавными латинскими буквами: ")
        if len(word) != length:
            print("Ошибка! Длина слова должна быть равна длине размещений")
        else:
            flag = 1
            for a in word:
                if a not in alphabet:
                    flag = 0
                    break
            if flag != 1:
                print("Ошибка! Слово должно содержать только буквы из алфавита")
            elif len(set(word)) != len(word):
                print("Ошибка! Буквы в слове должны не повторяться")
            else:
                num = 0
                for i in range(length):
                    indx = alphabet.index(word[i])
                    num = num * len(alphabet) + indx
                    alphabet = alphabet.replace(word[i], "")
                print("Номер размещения =", num)
                    
                print("Часть 2. Найти слово по номеру размещения.")
                number = input("Введите номер размещения: ")
                if number.isdigit() != 1:
                    print("Ошибка! Номер размещения должен быть неотрицательным целым числом")
                else:
                    number = int(number)
                    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
                    amount = 1
                    for i in range(length):
                        amount = amount * (len(alphabet) - i)
                    if number >= amount:
                        print("Ошибка! Номер должен быть меньше количества размещений")
                    else:
                        res = ""
                        for i in range(length):
                            cnt = 1
                            for j in range(1, length - i):
                                cnt = cnt * (len(alphabet) - j)
                            indx = number // cnt
                            number = number % cnt
                            res = res + alphabet[indx]
                            alphabet = alphabet.replace(alphabet[indx], "")
                        print("Слово:", res)
                        print("Конец работы.")