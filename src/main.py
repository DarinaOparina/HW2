from src.utils import load_data_from_json
from src.models import Category


if __name__ == "__main__":
    categories = load_data_from_json("../data/products.json")

    for category in categories:
        print(f"Категория: {category.name} ({len(category.products)} шт.)")
        for product in category.products:
            print(f"  - {product.name}: {product.price} руб. (остаток: {product.quantity})")

    print(f"\nВсего категорий: {Category.category_count}")
    print(f"Всего товаров: {Category.product_count}")
