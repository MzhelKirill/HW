import pizza_maker_user_input as ui
import pizza_maker_updater_json as upd


def key_rename(dict1, key):
    lst1 = [i for i in dict1]
    lst2 = [dict1[i] for i in dict1]
    res = {}
    for i in range(len(dict1)):
        if lst1[i] == key:
            res.update({int(lst1[i]) - 1: lst2[i]})
        else:
            res.update({lst1[i]: lst2[i]})
    return res


async def admin():
    if ui.admin_sing_in():
        while True:

            admin_choice = ui.admin_choice_inp()
            if admin_choice == "1":
                show_choice = ui.show_choice_inp()
                if show_choice == "1":
                    data = upd.load_orders()

                    for key in data:
                        print(key + ':')
                        for item in data[key]:
                            print(f"   {item}: {data[key][item]}")
                        print()
                elif show_choice == "2":
                    choice_2 = ui.show_choice_inp_2()
                    data = upd.load_orders()
                    if choice_2 < len(data):
                        for key in range(choice_2):
                            key = str(key)
                            print(key + ':')
                            for item in data[key]:
                                print(f"   {item}: {data[key][item]}")
                            print()
                    else:
                        for key in data:
                            print(key + ':')
                            for item in data[key]:
                                print(f"   {item}: {data[key][item]}")
                            print()

            elif admin_choice == '2':
                del_choice = ui.admin_del_choice()
                if del_choice == "1":
                    user_del_index = ui.admin_del_index()

                    data = upd.load_orders()

                    if user_del_index in data:
                        del data[user_del_index]
                    for i in data:
                        if i > user_del_index:
                            data = key_rename(data, i)

                    upd.dump_orders(data)

                elif del_choice == "2":
                    data = {}
                    upd.dump_orders(data)
                elif del_choice == "3":
                    pass
                else:
                    print("введите от 1 до 3")

            elif admin_choice == '3':
                break

            elif admin_choice == "4":
                data = upd.load_products()
                for i in data:
                    data[i] = 5000
                upd.dump_products(data)
                print("запасы пополнены")

            else:
                print("введите от 1 до 3")
    else:
        print("INVALID LOGIN OR PASSWORD")