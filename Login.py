
print('Welcome, logi in or create an account')

Choice = input('Chose if you want login or create (login/create/delete):')

if Choice == "create":
    file = open("test.txt", "a", encoding='utf-8')
    file.write(input("Add Username: ") + " ")
    file.write(input(" Input password: ") + "\n")
elif Choice == "login":
    file = open("test.txt", "r", encoding='utf-8')
    account_name = input("Input Username: ")
    password = input("Password: ")
    for line in file:
        if account_name in line and password in line:
            print ("Welcome")
        else:
            print("No way")
elif Choice == "delete":
    file = open("test.txt", "r", encoding='utf-8')
    account_name = input("Input Username: ")
    password = input("Password: ")
    for line in file:
        if account_name in line and password in line:
            file.write(line) 
        else:
            print("no account")
