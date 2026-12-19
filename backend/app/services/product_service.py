from datetime import datetime, timezone
from uuid import uuid4

from app.schemas.product import ProductCreate, ProductRead


# Temporary in-memory storage for the first API implementation.
# PostgreSQL persistence will replace this in a later milestone.
_products: dict = {}


def create_product(data: ProductCreate) -> ProductRead:
    now = datetime.now(timezone.utc)

    product = ProductRead(
        id=uuid4(),
        name=data.name,
        description=data.description,
        category=data.category,
        price_paise=data.price_paise,
        is_active=True,
        is_available=True,
        created_at=now,
        updated_at=now,
    )

    _products[product.id] = product
    return product
