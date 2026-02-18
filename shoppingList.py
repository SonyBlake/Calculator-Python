cart = []

while True:
    print ('\n1. Add to shopping list')
    print ('2. Remove from the list')
    print ('3. Show list')
    print ('4. Exit')

    choice = input('Choose an option: ')

    if choice == '1': 
        product = input('Add an article: ')
        cart.append(product)
        print(f"Was Added: {product} ")
    elif choice == '2':
        delete = input('Remove Item: ')
        cart.remove(delete)
    elif choice == '3':
        for products in cart:
            print(products)
    elif choice == '4':
        print('Goodbye')
        break
    else:
        print('Wrong choice')
