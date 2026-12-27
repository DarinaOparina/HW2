import json
import os
from src.models import Category, Product


def load_data_from_json(path: str) -> list[Category]:
    """Читает JSON-файл и возвтращает список объектов Category с товарами"""
    full_path = os.path.abspath(path)
    with open(full_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    categories = []
    for category_data in data:
        products = []
        for product_data in category_data.get("products", []):
            products.append(Product(**product_data))

        category = Category(
            name=category_data["name"],
            description=category_data["description"],
            products=products
        )
        categories.append(category)

    return categories
