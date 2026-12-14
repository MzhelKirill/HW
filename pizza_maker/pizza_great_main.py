import asyncio
import pizza_great_user_input as ui
from pizza_great_model import *
from pizza_great_admin import *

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
