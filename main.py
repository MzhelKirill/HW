import pandas as pd

data = pd.read_csv("data.csv", delimiter=";", names = ['name', 'mark', 'age'])


while True:
    choice = input("""
1. add new value
2. delete value
3. print file
4. exit
""")
    if choice == '1':
        x = input("colm(name mark age) --- ")
        y = int(input("row --- "))
        value = input("value --- ")
        data[x][y] = value
        print(data)
    elif choice == '2':
        x = input("colm(name mark age) --- ")
        y = int(input("row --- "))
        data[x][y] = ''
        print(data)
    elif choice == '3':
        print(data)
    elif choice == '4':
        break
