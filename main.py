
def action_multiplication (x):
    return n_1 * n_2

def action_division (x):

    if n_2 == 0:
        return ("На 0 делить нельзя")
    else:
        return n_1 / n_2

def action_minus (x):
    return n_1-n_2

def action_plus (x):
    return n_1+n_2

while True:
    n_1 = int(input(" Введите первое число:"))
    n_2 = int(input(" Введите второе число:"))
    user_selects = int(input("\n1.* \n2./ \n3.+ \n4.-\nВыберите действие:"))
    match user_selects:
        case 1:
           print("Ваш ответ:", action_multiplication(user_selects))

        case 2:
            print("Ваш ответ:", action_division(user_selects))

        case 3:
            print("Ваш ответ:", action_plus(user_selects))

        case 4:
            print("Ваш ответ:", action_minus (user_selects))

