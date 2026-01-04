
n_1 = int(input(" Введите первое число:"))
n_2 = int(input(" Введите второе число:"))
user_select = int(input("\n1.* \n2./ \n3.+ \n4.-\nВыберите действие:"))
match user_select:
    case 1:print(n_1*n_2)
    case 2:
        if n_2 == 0:
            print("На 0 делить нельзя")
        else:
            print(n_1/n_2)
    case 3:print(n_1+n_2)
    case 4:print(n_1-n_2)


