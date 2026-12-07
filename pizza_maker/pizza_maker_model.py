import json
import asyncio
import pizza_maker_user_input as ui
import pizza_maker_updater_json as upd

cheese = 5000
order = {}
pizzas_1 = {
    1: ["Маргарита", 500, {"сыр": 1}, 3],
    2: ["Пепперони", 600, {"сыр": 1}, 2],
    3: ["Четыре сыра", 450, {"сыр": 5}, 4],
    4: ["Гавайская", 700, {"сыр": 1}, 5],
    5: ["Мясная", 668, {"сыр": 1}, 3],
    6: ["сок яблочный", 668, {"яблоко": 1}, 5]
}
pizzas_2 = {
    1: ["Четыре сезона", 525, {"сыр": 1}, 2],
    2: ["Карбонара", 599, {"сыр": 1}, 3],
    3: ["Пицца с морепродуктами", 499, {"сыр": 1}, 2],
    4: ["Пицца с тунцом", 625, {"сыр": 1}, 4],
    5: ["Ветчина и грибы", 550, {"сыр": 1}, 5],
    6: ["кола", 668, {"кола": 1}, 6]
}
pizzas_3 = {
    1: ["Цезарь", 479, {"сыр": 1}, 1],
    2: ["Барбекю", 750, {"сыр": 1}, 5],
    3: ["Римская пицца", 600, {"сыр": 1}, 2],
    4: ["Грибная пицца", 733, {"сыр": 1}, 3],
    5: ["Вегетарианская", 999, {"сыр": 1}, 5],
    6: ["водичка из под пельменей", 668, {"кола": 1}, 1]
}

try:

    async def delay_for_making_pizza(delay, pizza):
        await asyncio.sleep(delay)
        print(f"пицца {pizza} готова за {delay} сек")

    def decor_check(input_func):
        def outer_func(price):
            print(10*"*", end="")
            input_func(price)
            print(10*"*")
        return outer_func

    @decor_check
    def print_check(price):
        print(f"""
чек
продавец: --- ""
цена --- {price}
скидка 0%
ИТОГО {price}р""")


    async def get_user_inf(user_number):
        user_name, user_age = ui.input_user_inf(user_number)

        return {user_number: {"name": user_name,
                              "age": user_age,
                              "pizza": []
                              }}


    async def make_order():
        users_count = ui.input_users_count()
        if users_count > 0:
            for user_num in range(users_count):
                inf = await get_user_inf(user_num)
                if inf[user_num]["age"] < 0 or inf[user_num]["age"] > 100:
                    return "ERROR"
                else:
                    order.update(inf)

            for key in order:
                print(f"{key + 1} : {order[key]}")

            for key in order:
                if order[key]["age"] <= 18:
                    print(f"Какую пиццу выберет {order[key]["name"]}")
                    for i in pizzas_1:
                        print(f"{i}. {pizzas_1[i][0]} - {pizzas_1[i][1]}р")
                    user_choice = ui.user_menu_choice()

                elif order[key]["age"] > 18 and order[key]["age"] <= 50:
                    print(f"Какую пиццу выберет {order[key]["name"]}")
                    for i in pizzas_2:
                        print(f"{i}. {pizzas_2[i][0]} - {pizzas_2[i][1]}р")
                    user_choice = ui.user_menu_choice()

                elif order[key]["age"] > 50:
                    print(f"Какую пиццу выберет {order[key]["name"]}")
                    for i in pizzas_3:
                        print(f"{i}. {pizzas_3[i][0]} - {pizzas_3[i][1]}р")
                    user_choice = ui.user_menu_choice()

                else:
                    print("введи число из меню")

                if user_choice in [_ for _ in range(1, 7)]:
                    if order[key]["age"] <= 18:
                        order[key]["pizza"] = pizzas_1[user_choice]
                    elif order[key]["age"] > 18 and order[key]["age"] <= 50:
                        order[key]["pizza"] = pizzas_2[user_choice]
                    elif order[key]["age"] > 50:
                        order[key]["pizza"] = pizzas_3[user_choice]
                    else:
                        print("это сообщение никогда не выведется ведь выше уже есть проверка на возраст")

                else:
                    print("введи число из меню")
                    return 0

        else:
            print("нет")
            return 0

        print("ваш заказ:")
        for key in order:
            print(f"для {order[key]['name']} : {order[key]['pizza'][0]}")

        cheese_price = 0
        pay_price = 0
        for key in order:
            cheese_price += int(order[key]["pizza"][2]["сыр"]) if "сыр" in order[key]["pizza"][2] else 0
            pay_price += int(order[key]["pizza"][1])

            task1 = asyncio.create_task(delay_for_making_pizza(order[key]["pizza"][3], order[key]["pizza"][0]))
            await task1

        pay = ui.input_payment_method(pay_price)

        if pay in [1, 2]:
            if pay == 1:

                data_1 = upd.load_products()
                if data_1["сыр"] >= cheese_price:
                    data_1["сыр"] = data_1["сыр"] - cheese_price
                    upd.dump_products(data_1)
                else:
                    print("заказ отменен: недостаточно продуктов на складе")
                    return False

                data = upd.load_orders()
                length = len(data)
                data.update({length: order})
                upd.dump_orders(data)

                print_check(pay_price)
                print("оплата прошла успешно")
                return 1
            elif pay == 2:
                cash = ui.input_give_cash(pay_price)
                if cash < pay_price:
                    print("недостаточно средств")
                    return 2
                else:

                    data_1 = upd.load_products()
                    if data_1["сыр"] >= cheese_price:
                        data_1["сыр"] = data_1["сыр"] - cheese_price
                        upd.dump_products(data_1)
                    else:
                        print("заказ отменен: недостаточно продуктов на складе")
                        return False

                    data = upd.load_orders()
                    length = len(data)
                    data.update({length: order})
                    upd.dump_orders(data)

                    print_check(pay_price)
                    print(f"приятного аппетита!!! ваша сдача {cash - pay_price}")

                    return 1

        print(order)





except ValueError:
    print("что то пошло не так")

