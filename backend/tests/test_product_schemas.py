import pytest
from pydantic import ValidationError

from app.schemas.product import ProductCategory, ProductCreate, ProductUpdate


def test_product_create_accepts_valid_data():
    product = ProductCreate(
        name="Bread Omelette",
        description="Omelette served with toasted bread",
        category=ProductCategory.NON_VEG,
        price_paise=6000,
    )

    assert product.name == "Bread Omelette"
    assert product.price_paise == 6000
    assert product.category == ProductCategory.NON_VEG


def test_product_create_rejects_non_positive_price():
    with pytest.raises(ValidationError):
        ProductCreate(
            name="Bread Omelette",
            category="NON_VEG",
            price_paise=0,
        )


def test_product_create_rejects_unknown_category():
    with pytest.raises(ValidationError):
        ProductCreate(
            name="Bread Omelette",
            category="MEALS",
            price_paise=6000,
        )


def test_product_update_accepts_partial_changes():
    update = ProductUpdate(price_paise=6500)

    assert update.price_paise == 6500
    assert update.name is None
