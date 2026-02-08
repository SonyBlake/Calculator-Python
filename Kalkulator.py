print ('witaj w kalkulatorze, zaraz będziesz proszony o podanie dwóch liczb')
x = (int(input(print('podaj pierwsza liczbe'))))
y = (int(input(print('podaj pierwsza liczbe'))))

def dodawanie (x, y):
    print (x + y)

def odejmowanie (x, y):
    print (x - y)

def dzielenie (x, y):
    print(x / y)

def mnozenie (x, y):
    print(x * y)


print('1: jesli chcesz dodac')
print('2: jesli chcesz odejmować')
print('3: jesli chcesz mnozyc')
print('4: jesli chcesz dzielic')
i = (int(input(print('Wybierz liczbe: '))))

if(i == 1):
    dodawanie(x, y)
elif(i == 2):
    odejmowanie(x, y)
elif(i == 3):
    mnozenie(x, y)
elif(i == 4):
    if (y == 0):
        print('Nie dziel przez 0')
    else: dzielenie(x, y)