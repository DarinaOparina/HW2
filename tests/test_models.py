import pytest
from src.models import Category, Product


@pytest.fixture
def sample_products():
    product1 = Product("Samsung Galaxy C23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5)
    product2 = Product("Iphone 15", "512GB, Gray space", 210000.0, 8)
    return [product1, product2]


def test_product_init():
    product = Product("Xiaomi Redmi Note 11", "1024GB, Синий", 31000.0, 14)
    assert product.name == "Xiaomi Redmi Note 11"
    assert product.description == "1024GB, Синий"
    assert product.price == 31000.0
    assert product.quantity == 14


def test_category_init_and_counts(sample_products):
    Category.category_count = 0
    Category.product_count = 0

    category1 = Category("Смартфоны", "Описание смартфонов", sample_products)
    assert category1.name == "Смартфоны"
    assert category1.description == "Описание смартфонов"
    assert len(category1.products) == 2
    assert Category.category_count == 1
    assert Category.product_count == 2

    category2 = Category("Телевизоры", "Описание телевозоров")
    assert category2.products == []
    assert Category.category_count == 2
    assert Category.product_count == 2
