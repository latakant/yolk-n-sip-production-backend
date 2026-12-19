from fastapi import APIRouter, status

from app.schemas.product import ProductCreate, ProductRead
from app.services.product_service import create_product


router = APIRouter(prefix="/products", tags=["Products"])


@router.post(
    "",
    response_model=ProductRead,
    status_code=status.HTTP_201_CREATED,
)
def create_product_endpoint(data: ProductCreate) -> ProductRead:
    return create_product(data)
