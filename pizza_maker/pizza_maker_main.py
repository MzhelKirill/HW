import asyncio
import pizza_maker_user_input as ui
from pizza_maker_model import *
from pizza_maker_admin import *

async def main():
    while True:
        try:
            choice = ui.input_main_choice()
            if choice == '1':
                await make_order()
            elif choice == '2':
                await admin()
            elif choice == '3':
                break
            elif choice == '5':
                print(order)
        except ValueError:
            print("введи число от 1 до 4")


asyncio.run(main())
