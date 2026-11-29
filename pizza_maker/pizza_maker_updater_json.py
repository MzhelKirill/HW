import json

def dump_products(obj):
    with open("products.json", "w", encoding="utf-8") as file_1:
        json.dump(obj, file_1, ensure_ascii=False, indent=4)
    return True

def load_products():
    with open("products.json", "r", encoding="utf-8") as file_1:
        return json.load(file_1)

def dump_orders(obj):
    with open("orders.json", "w", encoding="utf-8") as file_1:
        json.dump(obj, file_1, ensure_ascii=False, indent=4)
    return True

def load_orders():
    with open("orders.json", "r", encoding="utf-8") as file_1:
        return json.load(file_1)